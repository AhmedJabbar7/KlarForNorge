/**
 * Proves webhook entitlement path: unpaid → grant → paid → revoke.
 * Creates a temporary Auth user (not admin). No Stripe keys required.
 *
 * Usage: npm run test:entitlement
 */

import { config as loadEnv } from "dotenv";
import { resolve } from "node:path";
import { createClient } from "@supabase/supabase-js";
import { computeAccessUntil } from "../src/lib/plans";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv();

function requireEnv(name: string): string {
  const v = process.env[name]?.trim();
  if (!v) throw new Error(`Missing ${name}`);
  return v;
}

async function main() {
  const url = requireEnv("NEXT_PUBLIC_SUPABASE_URL");
  const serviceKey = requireEnv("SUPABASE_SERVICE_ROLE_KEY");
  const admin = createClient(url, serviceKey, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  const email = `paywall-test-${Date.now()}@example.com`;
  const password = `TestPass_${Date.now()}!`;

  const { data: created, error: createErr } = await admin.auth.admin.createUser({
    email,
    password,
    email_confirm: true,
    user_metadata: { display_name: "Paywall Test" },
  });
  if (createErr || !created.user) {
    throw new Error(`createUser failed: ${createErr?.message}`);
  }
  const userId = created.user.id;
  console.log(`user: ${userId}`);

  // Profile trigger may be async; wait briefly
  for (let i = 0; i < 10; i++) {
    const { data: profile } = await admin
      .from("profiles")
      .select("id, role")
      .eq("id", userId)
      .maybeSingle();
    if (profile) {
      if (profile.role === "admin") {
        throw new Error("Test user unexpectedly admin");
      }
      break;
    }
    await new Promise((r) => setTimeout(r, 200));
  }

  const { data: unpaid, error: unpaidErr } = await admin.rpc("is_paid", {
    uid: userId,
  });
  if (unpaidErr) throw new Error(unpaidErr.message);
  if (unpaid) throw new Error("Expected unpaid before entitlement");
  console.log("is_paid before grant: false");

  const sessionId = `cs_test_entitlement_${Date.now()}`;
  const accessUntil = computeAccessUntil("days_10");

  const { error: insertErr } = await admin.from("entitlements").insert({
    user_id: userId,
    plan: "days_10",
    stripe_customer_id: "cus_test_verify",
    stripe_checkout_session_id: sessionId,
    starts_at: new Date().toISOString(),
    access_until: accessUntil.toISOString(),
  });
  if (insertErr) throw new Error(`grant insert failed: ${insertErr.message}`);
  console.log("entitlement granted (webhook-equivalent)");

  const { data: paid, error: paidErr } = await admin.rpc("is_paid", {
    uid: userId,
  });
  if (paidErr) throw new Error(paidErr.message);
  if (!paid) throw new Error("Expected paid after entitlement");
  console.log("is_paid after grant: true");

  // Idempotent re-insert should fail uniquely or be skipped
  const { error: dupErr } = await admin.from("entitlements").insert({
    user_id: userId,
    plan: "days_10",
    stripe_checkout_session_id: sessionId,
    starts_at: new Date().toISOString(),
    access_until: accessUntil.toISOString(),
  });
  if (!dupErr) {
    console.log(
      "note: duplicate checkout session allowed (run 0004_entitlements_checkout_unique.sql)",
    );
  } else {
    console.log("duplicate checkout session blocked: OK");
  }

  await admin.from("entitlements").delete().eq("user_id", userId);
  const { data: afterRevoke } = await admin.rpc("is_paid", { uid: userId });
  if (afterRevoke) throw new Error("Expected unpaid after revoke");
  console.log("is_paid after revoke: false");

  const { error: delErr } = await admin.auth.admin.deleteUser(userId);
  if (delErr) throw new Error(`cleanup failed: ${delErr.message}`);
  console.log("cleanup: user deleted");

  console.log("\ntest:entitlement OK — unpaid blocked / paid unlocked via entitlements");
}

main().catch(async (err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});

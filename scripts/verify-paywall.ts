/**
 * Verifies paywall plumbing without printing secrets.
 * Usage: npm run verify:paywall
 *
 * Exit 0 = code + Supabase checks OK (Stripe keys may still be missing).
 * Exit 1 = hard failure.
 * Exit 2 = code OK but Stripe env incomplete (goal not fully shippable yet).
 */

import { config as loadEnv } from "dotenv";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { createClient } from "@supabase/supabase-js";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv();

const ROOT = process.cwd();

function hasEnv(name: string): boolean {
  const v = process.env[name]?.trim();
  if (!v) return false;
  if (/PASTE_|your_|sk_test_\.\.\.|whsec_\.\.\./i.test(v)) return false;
  return v.length >= 8;
}

function mustExist(rel: string) {
  const path = resolve(ROOT, rel);
  if (!existsSync(path)) {
    throw new Error(`Missing file: ${rel}`);
  }
}

async function main() {
  const requiredFiles = [
    "src/app/api/stripe/checkout/route.ts",
    "src/app/api/stripe/webhook/route.ts",
    "src/app/api/stripe/portal/route.ts",
    "src/app/[locale]/classroom/layout.tsx",
    "src/app/[locale]/forgot-password/page.tsx",
    "src/app/[locale]/reset-password/page.tsx",
    "src/app/auth/callback/route.ts",
    "src/components/Pricing.tsx",
    "src/lib/entitlements.ts",
    "src/lib/plans.ts",
    "src/lib/access.ts",
    "docs/STRIPE_PAYWALL.md",
    "supabase/migrations/0004_entitlements_checkout_unique.sql",
  ];

  for (const f of requiredFiles) mustExist(f);
  console.log("files: OK");

  const supabaseReady =
    hasEnv("NEXT_PUBLIC_SUPABASE_URL") &&
    hasEnv("NEXT_PUBLIC_SUPABASE_ANON_KEY") &&
    hasEnv("SUPABASE_SERVICE_ROLE_KEY");

  if (!supabaseReady) {
    throw new Error("Supabase env vars incomplete");
  }
  console.log("supabase env: OK");

  const appUrlOk = hasEnv("NEXT_PUBLIC_APP_URL");
  console.log(`NEXT_PUBLIC_APP_URL: ${appUrlOk ? "OK" : "MISSING"}`);

  const stripeSecretOk = hasEnv("STRIPE_SECRET_KEY");
  const stripeWebhookOk = hasEnv("STRIPE_WEBHOOK_SECRET");
  const stripeOk = stripeSecretOk && stripeWebhookOk;
  console.log(
    `STRIPE_SECRET_KEY: ${stripeSecretOk ? "OK" : "MISSING (required for Checkout)"}`,
  );
  console.log(
    `STRIPE_WEBHOOK_SECRET: ${stripeWebhookOk ? "OK" : "MISSING (use stripe listen or local test secret)"}`,
  );

  const admin = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_ROLE_KEY!,
    { auth: { persistSession: false, autoRefreshToken: false } },
  );

  const { data: admins, error: adminErr } = await admin
    .from("profiles")
    .select("id, role")
    .eq("role", "admin")
    .limit(1);

  if (adminErr) throw new Error(`profiles query failed: ${adminErr.message}`);
  if (!admins?.length) {
    throw new Error("No admin profile found — promote a user to role=admin");
  }

  const adminId = admins[0].id;
  const { data: paidAdmin, error: paidErr } = await admin.rpc("is_paid", {
    uid: adminId,
  });
  if (paidErr) throw new Error(`is_paid failed: ${paidErr.message}`);
  if (!paidAdmin) {
    throw new Error("Admin should be is_paid=true");
  }
  console.log("is_paid(admin): true");

  const fakeId = "00000000-0000-4000-8000-000000000000";
  const { data: paidFake } = await admin.rpc("is_paid", { uid: fakeId });
  if (paidFake) {
    throw new Error("Unknown user should not be paid");
  }
  console.log("is_paid(unknown): false");

  // Prove entitlement path used by webhook (comp grant + revoke)
  const until = new Date();
  until.setDate(until.getDate() + 1);
  const sessionId = `verify_comp_${Date.now()}`;

  const { error: insertErr } = await admin.from("entitlements").insert({
    user_id: adminId,
    plan: "comp",
    stripe_checkout_session_id: sessionId,
    starts_at: new Date().toISOString(),
    access_until: until.toISOString(),
  });
  if (insertErr) {
    throw new Error(`entitlement insert failed: ${insertErr.message}`);
  }
  console.log("entitlement insert (webhook path): OK");

  // Prove unique checkout session index (migration 0004)
  const { error: dupErr } = await admin.from("entitlements").insert({
    user_id: adminId,
    plan: "comp",
    stripe_checkout_session_id: sessionId,
    starts_at: new Date().toISOString(),
    access_until: until.toISOString(),
  });
  if (!dupErr) {
    await admin
      .from("entitlements")
      .delete()
      .eq("stripe_checkout_session_id", sessionId);
    throw new Error(
      "Migration 0004 missing: duplicate stripe_checkout_session_id allowed. Run supabase/migrations/0004_entitlements_checkout_unique.sql in the SQL Editor.",
    );
  }
  console.log("unique checkout session index (0004): OK");

  await admin
    .from("entitlements")
    .delete()
    .eq("stripe_checkout_session_id", sessionId);
  console.log("entitlement cleanup: OK");

  // Pricing CTAs reference checkout
  const pricing = readFileSync(resolve(ROOT, "src/components/Pricing.tsx"), "utf8");
  if (!pricing.includes("/api/stripe/checkout")) {
    throw new Error("Pricing.tsx missing checkout API call");
  }
  console.log("Pricing → checkout: OK");

  const layout = readFileSync(
    resolve(ROOT, "src/app/[locale]/classroom/layout.tsx"),
    "utf8",
  );
  if (!layout.includes("getClassroomAccess")) {
    throw new Error("classroom layout missing server access check");
  }
  console.log("server classroom gate: OK");

  if (!stripeOk || !appUrlOk) {
    console.log("");
    console.log(
      "CODE + SUPABASE VERIFIED. Add Stripe keys to finish the monetizable beta goal:",
    );
    console.log("  1. STRIPE_SECRET_KEY + STRIPE_WEBHOOK_SECRET in .env.local");
    console.log("  2. stripe listen --forward-to localhost:3000/api/stripe/webhook");
    console.log("  3. Run checklist in docs/STRIPE_PAYWALL.md");
    process.exit(2);
  }

  console.log("");
  console.log("verify:paywall ALL GREEN (including Stripe env)");
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});

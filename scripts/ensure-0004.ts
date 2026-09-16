/**
 * Attempts to apply 0004 via duplicate-insert probe, then prints SQL if missing.
 * DDL cannot be run through the Supabase JS client — open SQL Editor if needed.
 *
 * Usage: npx tsx scripts/ensure-0004.ts
 */

import { config as loadEnv } from "dotenv";
import { resolve } from "node:path";
import { readFileSync } from "node:fs";
import { createClient } from "@supabase/supabase-js";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv();

async function main() {
  const url = process.env.NEXT_PUBLIC_SUPABASE_URL?.trim();
  const key = process.env.SUPABASE_SERVICE_ROLE_KEY?.trim();
  if (!url || !key) throw new Error("Missing Supabase env");

  const admin = createClient(url, key, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  const { data: admins, error } = await admin
    .from("profiles")
    .select("id")
    .eq("role", "admin")
    .limit(1);
  if (error || !admins?.length) throw new Error("No admin profile for probe");

  const userId = admins[0].id;
  const sessionId = `ensure_0004_${Date.now()}`;
  const until = new Date(Date.now() + 86400000).toISOString();

  await admin.from("entitlements").insert({
    user_id: userId,
    plan: "comp",
    stripe_checkout_session_id: sessionId,
    starts_at: new Date().toISOString(),
    access_until: until,
  });

  const { error: dupErr } = await admin.from("entitlements").insert({
    user_id: userId,
    plan: "comp",
    stripe_checkout_session_id: sessionId,
    starts_at: new Date().toISOString(),
    access_until: until,
  });

  await admin
    .from("entitlements")
    .delete()
    .eq("stripe_checkout_session_id", sessionId);

  if (dupErr) {
    console.log("0004 already applied (unique index present)");
    process.exit(0);
  }

  const sql = readFileSync(
    resolve(
      process.cwd(),
      "supabase/migrations/0004_entitlements_checkout_unique.sql",
    ),
    "utf8",
  );
  console.log("0004 NOT applied. Paste this in Supabase → SQL Editor → Run:\n");
  console.log(sql);
  process.exit(2);
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});

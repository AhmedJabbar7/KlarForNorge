/**
 * Proves signed checkout.session.completed → entitlement for all three paid plans.
 * Uses Stripe.webhooks.generateTestHeaderString (no Stripe Dashboard keys required).
 *
 * Usage: npm run test:webhook
 */

import { config as loadEnv } from "dotenv";
import { resolve } from "node:path";
import { appendFileSync, readFileSync, existsSync } from "node:fs";
import Module from "node:module";
import Stripe from "stripe";
import { createClient } from "@supabase/supabase-js";
import { computeAccessUntil, type PaidPlanId } from "../src/lib/plans";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv();

// Next's server-only package throws outside the App Router bundler — stub for scripts.
const moduleWithLoad = Module as typeof Module & {
  _load: (request: string, parent: NodeModule | null, isMain: boolean) => unknown;
};
const originalLoad = moduleWithLoad._load;
moduleWithLoad._load = function (
  request: string,
  parent: NodeModule | null,
  isMain: boolean,
) {
  if (request === "server-only") return {};
  return originalLoad(request, parent, isMain);
};

const LOCAL_WHSEC = "whsec_klarfornorge_local_test_secret";

function requireEnv(name: string): string {
  const v = process.env[name]?.trim();
  if (!v) throw new Error(`Missing ${name}`);
  return v;
}

function ensureLocalWebhookSecret(): string {
  const existing = process.env.STRIPE_WEBHOOK_SECRET?.trim();
  if (existing && !/whsec_\.\.\.|PASTE_/i.test(existing)) {
    return existing;
  }

  const envPath = resolve(process.cwd(), ".env.local");
  if (existsSync(envPath)) {
    const raw = readFileSync(envPath, "utf8");
    if (!/^STRIPE_WEBHOOK_SECRET=/m.test(raw)) {
      appendFileSync(
        envPath,
        `\n# Local signed-webhook tests (replace with stripe listen secret for live Checkout)\nSTRIPE_WEBHOOK_SECRET=${LOCAL_WHSEC}\n`,
      );
    }
  }
  process.env.STRIPE_WEBHOOK_SECRET = LOCAL_WHSEC;
  return LOCAL_WHSEC;
}

function examDateInDays(days: number): string {
  const d = new Date();
  d.setDate(d.getDate() + days);
  return d.toISOString().slice(0, 10);
}

function buildCheckoutEvent(
  userId: string,
  plan: PaidPlanId,
  sessionId: string,
  examDate?: string,
) {
  const session = {
    id: sessionId,
    object: "checkout.session",
    payment_status: "paid",
    status: "complete",
    client_reference_id: userId,
    customer: `cus_test_${plan}`,
    metadata: {
      supabase_user_id: userId,
      plan,
      exam_date: examDate ?? "",
      locale: "no",
    },
  };

  return {
    id: `evt_test_${plan}_${Date.now()}`,
    object: "event",
    type: "checkout.session.completed",
    data: { object: session },
  };
}

async function main() {
  const { grantEntitlementFromCheckout } = await import(
    "../src/lib/entitlements-grant"
  );

  const url = requireEnv("NEXT_PUBLIC_SUPABASE_URL");
  const serviceKey = requireEnv("SUPABASE_SERVICE_ROLE_KEY");
  const whsec = ensureLocalWebhookSecret();

  const admin = createClient(url, serviceKey, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  const email = `webhook-test-${Date.now()}@example.com`;
  const { data: created, error: createErr } = await admin.auth.admin.createUser({
    email,
    password: `TestPass_${Date.now()}!`,
    email_confirm: true,
  });
  if (createErr || !created.user) {
    throw new Error(`createUser failed: ${createErr?.message}`);
  }
  const userId = created.user.id;
  console.log(`user: ${userId}`);

  const plans: { plan: PaidPlanId; examDate?: string }[] = [
    { plan: "days_10" },
    { plan: "days_30" },
    { plan: "exam_package", examDate: examDateInDays(40) },
  ];

  for (const { plan, examDate } of plans) {
    const sessionId = `cs_test_${plan}_${Date.now()}`;
    const event = buildCheckoutEvent(userId, plan, sessionId, examDate);
    const payload = JSON.stringify(event);
    const signature = Stripe.webhooks.generateTestHeaderString({
      payload,
      secret: whsec,
    });

    const verified = Stripe.webhooks.constructEvent(payload, signature, whsec);
    if (verified.type !== "checkout.session.completed") {
      throw new Error(`unexpected event type for ${plan}`);
    }

    const session = verified.data.object as Stripe.Checkout.Session;
    const result = await grantEntitlementFromCheckout(session);
    if (!result.created) {
      throw new Error(`expected new entitlement for ${plan}`);
    }

    const replay = await grantEntitlementFromCheckout(session);
    if (replay.created) {
      throw new Error(`duplicate grant for ${plan} (app-level idempotency failed)`);
    }

    const expectedUntil = computeAccessUntil(plan, examDate);
    const { data: row, error } = await admin
      .from("entitlements")
      .select("plan, access_until, stripe_checkout_session_id")
      .eq("stripe_checkout_session_id", sessionId)
      .maybeSingle();
    if (error || !row) throw new Error(`missing entitlement row for ${plan}`);
    if (row.plan !== plan) throw new Error(`plan mismatch for ${plan}`);

    const untilMs = new Date(row.access_until).getTime();
    if (Math.abs(untilMs - expectedUntil.getTime()) > 2000) {
      throw new Error(`access_until mismatch for ${plan}`);
    }

    const { data: paid } = await admin.rpc("is_paid", { uid: userId });
    if (!paid) throw new Error(`is_paid false after ${plan}`);

    console.log(`webhook ${plan}: signature OK → entitlement + is_paid`);
  }

  const dupSession = `cs_test_dup_${Date.now()}`;
  await admin.from("entitlements").insert({
    user_id: userId,
    plan: "days_10",
    stripe_checkout_session_id: dupSession,
    starts_at: new Date().toISOString(),
    access_until: computeAccessUntil("days_10").toISOString(),
  });
  const { error: dupErr } = await admin.from("entitlements").insert({
    user_id: userId,
    plan: "days_10",
    stripe_checkout_session_id: dupSession,
    starts_at: new Date().toISOString(),
    access_until: computeAccessUntil("days_10").toISOString(),
  });
  if (!dupErr) {
    console.log(
      "WARN: unique index missing — run supabase/migrations/0004_entitlements_checkout_unique.sql",
    );
  } else {
    console.log("duplicate checkout session blocked: OK (0004)");
  }

  await admin.from("entitlements").delete().eq("user_id", userId);
  await admin.auth.admin.deleteUser(userId);
  console.log("cleanup: OK");
  console.log(
    "\ntest:webhook OK — all three plans grant via signed checkout.session.completed",
  );
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});

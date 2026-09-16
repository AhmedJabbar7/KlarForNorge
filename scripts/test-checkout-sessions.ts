/**
 * Proves STRIPE_SECRET_KEY can create Checkout sessions for all three plans.
 * Does not complete payment (no charge). Usage: npm run test:checkout
 */

import { config as loadEnv } from "dotenv";
import { resolve } from "node:path";
import Stripe from "stripe";
import {
  computeAccessUntil,
  planLabel,
  planPriceNok,
  type PaidPlanId,
} from "../src/lib/plans";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv();

function requireEnv(name: string): string {
  const v = process.env[name]?.trim();
  if (!v || /sk_test_\.\.\.|PASTE_/i.test(v)) {
    throw new Error(`Missing real ${name}`);
  }
  return v;
}

function examDateInDays(days: number): string {
  const d = new Date();
  d.setDate(d.getDate() + days);
  return d.toISOString().slice(0, 10);
}

async function main() {
  const key = requireEnv("STRIPE_SECRET_KEY");
  const appUrl = (
    process.env.NEXT_PUBLIC_APP_URL?.replace(/\/$/, "") ||
    "http://localhost:3000"
  );
  const stripe = new Stripe(key);

  const fakeUserId = "00000000-0000-4000-8000-000000000001";
  const plans: { plan: PaidPlanId; examDate?: string }[] = [
    { plan: "days_10" },
    { plan: "days_30" },
    { plan: "exam_package", examDate: examDateInDays(40) },
  ];

  for (const { plan, examDate } of plans) {
    computeAccessUntil(plan, examDate);
    const session = await stripe.checkout.sessions.create({
      mode: "payment",
      client_reference_id: fakeUserId,
      line_items: [
        {
          quantity: 1,
          price_data: {
            currency: "nok",
            unit_amount: planPriceNok(plan) * 100,
            product_data: { name: planLabel(plan, "en") },
          },
        },
      ],
      success_url: `${appUrl}/no/billing/success?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${appUrl}/no/#pricing`,
      metadata: {
        supabase_user_id: fakeUserId,
        plan,
        exam_date: examDate ?? "",
        locale: "no",
      },
    });

    if (!session.url || !session.id.startsWith("cs_")) {
      throw new Error(`No checkout URL for ${plan}`);
    }
    console.log(
      `${plan}: OK session=${session.id} amount=${planPriceNok(plan)} NOK`,
    );

    // Expire so we don't leave open sessions hanging
    await stripe.checkout.sessions.expire(session.id);
  }

  console.log("\ntest:checkout OK — Stripe test key creates sessions for all plans");
  console.log(
    "Next: stripe listen --forward-to localhost:3000/api/stripe/webhook",
  );
  console.log("Then npm run dev → Pricing → pay with 4242…");
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});

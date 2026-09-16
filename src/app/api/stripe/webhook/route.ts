import { NextResponse } from "next/server";
import Stripe from "stripe";
import type { Stripe as StripeTypes } from "stripe";
import { grantEntitlementFromCheckout } from "@/lib/entitlements-grant";

export const runtime = "nodejs";

export async function POST(request: Request) {
  const webhookSecret = process.env.STRIPE_WEBHOOK_SECRET?.trim();

  if (!webhookSecret) {
    return NextResponse.json(
      { error: "Missing STRIPE_WEBHOOK_SECRET" },
      { status: 500 },
    );
  }

  const signature = request.headers.get("stripe-signature");
  if (!signature) {
    return NextResponse.json({ error: "Missing signature" }, { status: 400 });
  }

  const rawBody = await request.text();

  let event: StripeTypes.Event;
  try {
    // Static constructEvent does not require STRIPE_SECRET_KEY
    event = Stripe.webhooks.constructEvent(rawBody, signature, webhookSecret);
  } catch (err) {
    console.error("webhook signature failed", err);
    return NextResponse.json({ error: "Invalid signature" }, { status: 400 });
  }

  try {
    if (event.type === "checkout.session.completed") {
      const session = event.data.object as StripeTypes.Checkout.Session;
      if (session.payment_status === "paid" || session.status === "complete") {
        await grantEntitlementFromCheckout(session);
      }
    }
  } catch (err) {
    console.error("webhook handler failed", err);
    return NextResponse.json({ error: "Handler failed" }, { status: 500 });
  }

  return NextResponse.json({ received: true });
}

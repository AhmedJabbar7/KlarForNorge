import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { getAppUrl, getStripe } from "@/lib/stripe";
import {
  computeAccessUntil,
  isPaidPlanId,
  planLabel,
  planPriceNok,
  type PaidPlanId,
} from "@/lib/plans";
import { isValidExamDate } from "@/lib/pricing";

export async function POST(request: Request) {
  try {
    if (!process.env.STRIPE_SECRET_KEY?.trim()) {
      return NextResponse.json(
        {
          error:
            "Payments are not configured yet. Add STRIPE_SECRET_KEY to .env.local (see docs/STRIPE_PAYWALL.md).",
        },
        { status: 503 },
      );
    }

    const body = (await request.json()) as {
      plan?: string;
      examDate?: string;
      locale?: string;
      immediateAccessConsent?: boolean;
    };

    const plan = body.plan;
    if (!plan || !isPaidPlanId(plan)) {
      return NextResponse.json({ error: "Invalid plan" }, { status: 400 });
    }

    if (body.immediateAccessConsent !== true) {
      return NextResponse.json(
        { error: "Immediate access consent is required" },
        { status: 400 },
      );
    }

    if (plan === "exam_package") {
      if (!body.examDate || !isValidExamDate(body.examDate)) {
        return NextResponse.json(
          { error: "Valid exam date required" },
          { status: 400 },
        );
      }
    }

    const supabase = await createClient();
    const {
      data: { user },
    } = await supabase.auth.getUser();

    if (!user || !user.email) {
      return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
    }

    // Validate access window can be computed before charging
    computeAccessUntil(plan as PaidPlanId, body.examDate);

    const stripe = getStripe();
    const locale = body.locale === "en" ? "en" : "no";
    const appUrl = getAppUrl();

    const customers = await stripe.customers.list({
      email: user.email,
      limit: 1,
    });
    const customer =
      customers.data[0] ??
      (await stripe.customers.create({
        email: user.email,
        metadata: { supabase_user_id: user.id },
      }));

    const session = await stripe.checkout.sessions.create({
      mode: "payment",
      customer: customer.id,
      client_reference_id: user.id,
      line_items: [
        {
          quantity: 1,
          price_data: {
            currency: "nok",
            unit_amount: planPriceNok(plan) * 100,
            product_data: {
              name: planLabel(plan, locale),
            },
          },
        },
      ],
      success_url: `${appUrl}/${locale}/billing/success?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${appUrl}/${locale}/#pricing`,
      metadata: {
        supabase_user_id: user.id,
        plan,
        exam_date: plan === "exam_package" ? (body.examDate ?? "") : "",
        locale,
        immediate_access_consent: "true",
      },
      payment_intent_data: {
        metadata: {
          supabase_user_id: user.id,
          plan,
        },
      },
    });

    if (!session.url) {
      return NextResponse.json(
        { error: "Could not create checkout session" },
        { status: 500 },
      );
    }

    return NextResponse.json({ url: session.url });
  } catch (err) {
    console.error("checkout error", err);
    const message = err instanceof Error ? err.message : "Checkout failed";
    return NextResponse.json({ error: message }, { status: 500 });
  }
}

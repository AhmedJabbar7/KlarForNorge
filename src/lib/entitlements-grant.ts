import type Stripe from "stripe";
import { createAdminClient } from "@/lib/supabase/admin";
import {
  computeAccessUntil,
  isPaidPlanId,
  type PaidPlanId,
} from "@/lib/plans";

export async function grantEntitlementFromCheckout(
  session: Pick<
    Stripe.Checkout.Session,
    "id" | "metadata" | "client_reference_id" | "customer"
  >,
) {
  const userId =
    session.metadata?.supabase_user_id || session.client_reference_id;
  const planRaw = session.metadata?.plan;
  const examDate = session.metadata?.exam_date || null;

  if (!userId || !planRaw || !isPaidPlanId(planRaw)) {
    throw new Error("Checkout session missing plan metadata");
  }

  const plan = planRaw as PaidPlanId;
  const accessUntil = computeAccessUntil(plan, examDate);
  const customerId =
    typeof session.customer === "string"
      ? session.customer
      : session.customer?.id ?? null;

  return grantEntitlementRow({
    userId,
    plan,
    accessUntil,
    stripeCustomerId: customerId,
    stripeCheckoutSessionId: session.id,
    examDate,
  });
}

export async function grantEntitlementRow(input: {
  userId: string;
  plan: PaidPlanId | "comp";
  accessUntil: Date;
  stripeCustomerId?: string | null;
  stripeCheckoutSessionId?: string | null;
  examDate?: string | null;
}) {
  const admin = createAdminClient();

  if (input.stripeCheckoutSessionId) {
    const { data: existing } = await admin
      .from("entitlements")
      .select("id")
      .eq("stripe_checkout_session_id", input.stripeCheckoutSessionId)
      .maybeSingle();
    if (existing) return { id: existing.id, created: false };
  }

  const { data, error } = await admin
    .from("entitlements")
    .insert({
      user_id: input.userId,
      plan: input.plan,
      stripe_customer_id: input.stripeCustomerId ?? null,
      stripe_checkout_session_id: input.stripeCheckoutSessionId ?? null,
      starts_at: new Date().toISOString(),
      access_until: input.accessUntil.toISOString(),
    })
    .select("id")
    .single();

  if (error) {
    if (error.code === "23505" || /duplicate|unique/i.test(error.message)) {
      return { id: null, created: false };
    }
    throw error;
  }

  if (input.plan === "exam_package" && input.examDate) {
    await admin
      .from("profiles")
      .update({ exam_date: input.examDate })
      .eq("id", input.userId);
  }

  return { id: data.id, created: true };
}

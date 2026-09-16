import {
  EXAM_PACKAGE_PRICE,
  PLAN_10_DAYS_PRICE,
  PLAN_30_DAYS_PRICE,
  addDays,
  daysUntilExam,
  isValidExamDate,
} from "@/lib/pricing";

export type PaidPlanId = "days_10" | "days_30" | "exam_package";

export const PAID_PLANS: PaidPlanId[] = ["days_10", "days_30", "exam_package"];

export function isPaidPlanId(value: string): value is PaidPlanId {
  return PAID_PLANS.includes(value as PaidPlanId);
}

export function planPriceNok(plan: PaidPlanId): number {
  switch (plan) {
    case "days_10":
      return PLAN_10_DAYS_PRICE;
    case "days_30":
      return PLAN_30_DAYS_PRICE;
    case "exam_package":
      return EXAM_PACKAGE_PRICE;
  }
}

export function planLabel(plan: PaidPlanId, locale: string): string {
  const no = locale === "no";
  switch (plan) {
    case "days_10":
      return no ? "KlarForNorge — 10 dager" : "KlarForNorge — 10 days";
    case "days_30":
      return no ? "KlarForNorge — 30 dager" : "KlarForNorge — 30 days";
    case "exam_package":
      return no
        ? "KlarForNorge — til eksamensdagen"
        : "KlarForNorge — until exam day";
  }
}

/** Inclusive access end (end of access day in local calendar, as UTC noon for stability). */
export function computeAccessUntil(
  plan: PaidPlanId,
  examDateIso?: string | null,
  from = new Date(),
): Date {
  if (plan === "exam_package") {
    if (!examDateIso || !isValidExamDate(examDateIso, from)) {
      throw new Error("exam_package requires a valid exam date");
    }
    const days = daysUntilExam(examDateIso, from);
    if (days === null) throw new Error("invalid exam date");
    // Access through exam day (inclusive day count already includes today→exam)
    const end = addDays(
      new Date(from.getFullYear(), from.getMonth(), from.getDate()),
      days - 1,
    );
    end.setHours(23, 59, 59, 999);
    return end;
  }

  const days = plan === "days_10" ? 10 : 30;
  const end = addDays(
    new Date(from.getFullYear(), from.getMonth(), from.getDate()),
    days,
  );
  end.setHours(23, 59, 59, 999);
  return end;
}

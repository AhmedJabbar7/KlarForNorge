"use client";

import { useMemo, useRef, useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import {
  EXAM_PACKAGE_PRICE,
  MAX_EXAM_DAYS,
  PLAN_10_DAYS_PRICE,
  PLAN_30_DAYS_PRICE,
  addDays,
  daysUntilExam,
  formatKr,
  isValidExamDate,
  toIsoDate,
} from "@/lib/pricing";
import type { PaidPlanId } from "@/lib/plans";

function BenefitList({ items, compact }: { items: string[]; compact?: boolean }) {
  return (
    <ul className={`text-left ${compact ? "mt-3 space-y-2" : "mt-5 space-y-3"}`}>
      {items.map((item) => (
        <li key={item} className="flex items-start gap-3 font-semibold text-[var(--ink)]">
          <span
            className="mt-1.5 inline-block h-2.5 w-2.5 shrink-0 rounded-full bg-[var(--red)]"
            aria-hidden
          />
          {item}
        </li>
      ))}
    </ul>
  );
}

export function Pricing() {
  const t = useTranslations("pricing");
  const locale = useLocale();
  const [examDate, setExamDate] = useState("");
  const [loadingPlan, setLoadingPlan] = useState<PaidPlanId | null>(null);
  const [error, setError] = useState("");
  const [consent, setConsent] = useState(false);
  const consentRef = useRef<HTMLInputElement>(null);

  const today = useMemo(() => new Date(), []);
  const minDate = toIsoDate(today);
  const maxDate = toIsoDate(addDays(today, MAX_EXAM_DAYS - 1));

  const examDays = examDate ? daysUntilExam(examDate, today) : null;
  const examValid = isValidExamDate(examDate, today);
  const showExamError = examDate !== "" && !examValid;

  const sharedBenefits = t.raw("sharedBenefits") as string[];
  const days10Extras = t.raw("days10.extraBenefits") as string[];
  const days30Extras = t.raw("days30.extraBenefits") as string[];

  const formattedExamDate =
    examValid && examDate
      ? new Date(`${examDate}T12:00:00`).toLocaleDateString(locale === "no" ? "nb-NO" : "en-GB", {
          day: "numeric",
          month: "long",
          year: "numeric",
        })
      : null;

  function loginWithPlan(plan: PaidPlanId) {
    const next = encodeURIComponent(`/#pricing`);
    const planQ = encodeURIComponent(plan);
    const examQ =
      plan === "exam_package" && examDate
        ? `&examDate=${encodeURIComponent(examDate)}`
        : "";
    window.location.href = `/${locale}/login?next=${next}&plan=${planQ}${examQ}&consent=1`;
  }

  async function startCheckout(plan: PaidPlanId) {
    setError("");
    if (!consent) {
      setError(t("consentError"));
      consentRef.current?.focus();
      consentRef.current?.scrollIntoView({ behavior: "smooth", block: "center" });
      return;
    }
    if (plan === "exam_package" && !examValid) {
      setError(t("exam.dateError"));
      return;
    }

    setLoadingPlan(plan);
    try {
      // Hit the API first — client getUser() can hang (esp. on LAN IP / blocked Supabase).
      const res = await fetch("/api/stripe/checkout", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          plan,
          examDate: plan === "exam_package" ? examDate : undefined,
          locale,
          immediateAccessConsent: true,
        }),
      });
      const data = (await res.json()) as { url?: string; error?: string };

      if (res.status === 401) {
        loginWithPlan(plan);
        return;
      }

      if (!res.ok || !data.url) {
        setError(data.error || t("checkoutError"));
        return;
      }
      window.location.href = data.url;
    } catch {
      setError(t("checkoutError"));
    } finally {
      setLoadingPlan(null);
    }
  }

  return (
    <section id="pricing" className="scroll-mt-24 px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-6xl text-center">
        <h2 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("subtitle")}</p>

        {error && (
          <p
            id="pricing-consent-error"
            className="mx-auto mt-6 max-w-2xl rounded-xl bg-[var(--red-soft)] px-3 py-2 text-sm font-bold text-[var(--red-dark)]"
            role="alert"
          >
            {error}
          </p>
        )}

        <label className="mx-auto mt-6 flex max-w-2xl items-start gap-3 text-left text-sm font-semibold text-[var(--ink)]">
          <input
            ref={consentRef}
            id="pricing-consent"
            type="checkbox"
            className="mt-1 h-4 w-4 shrink-0 accent-[var(--blue)]"
            checked={consent}
            aria-invalid={Boolean(error) && !consent}
            aria-describedby={error ? "pricing-consent-error" : undefined}
            onChange={(e) => {
              setConsent(e.target.checked);
              if (e.target.checked) setError("");
            }}
          />
          <span>
            {t.rich("consent", {
              terms: (chunks) => (
                <Link href="/terms" className="font-extrabold text-[var(--blue)] hover:underline">
                  {chunks}
                </Link>
              ),
              refunds: (chunks) => (
                <Link href="/refunds" className="font-extrabold text-[var(--blue)] hover:underline">
                  {chunks}
                </Link>
              ),
            })}
          </span>
        </label>

        <div className="mt-10 grid gap-5 lg:grid-cols-3 lg:items-stretch">
          <article className="card order-2 flex h-full flex-col border-b-4 border-[var(--blue)] text-left shadow-[0_6px_0_var(--border)] lg:order-1">
            <h3 className="text-2xl font-extrabold text-[var(--ink)]">{t("days10.title")}</h3>
            <p className="mt-1 font-semibold text-[var(--ink-muted)]">{t("days10.tagline")}</p>
            <p className="mt-5 text-4xl font-extrabold text-[var(--blue)]">
              {formatKr(PLAN_10_DAYS_PRICE)}
            </p>
            <p className="mt-1 text-sm font-bold text-[var(--ink-muted)]">{t("oneTime")}</p>
            <BenefitList items={[...sharedBenefits, ...days10Extras]} />
            <div className="mt-auto pt-6">
              <button
                type="button"
                className="btn-3d btn-ghost inline-flex w-full"
                disabled={loadingPlan !== null}
                onClick={() => void startCheckout("days_10")}
              >
                {loadingPlan === "days_10" ? t("checkoutLoading") : t("days10.cta")}
              </button>
            </div>
          </article>

          <article className="relative order-1 flex h-full flex-col rounded-[var(--radius-card)] border-2 border-[var(--blue)] bg-white p-5 pt-7 text-left shadow-[0_8px_0_var(--blue-dark)] lg:order-2 lg:z-10">
            <span className="absolute -top-3.5 left-1/2 -translate-x-1/2 whitespace-nowrap rounded-full bg-[var(--blue)] px-4 py-1 text-xs font-extrabold uppercase tracking-wide text-white shadow-[0_3px_0_var(--blue-dark)]">
              {t("exam.badge")}
            </span>
            <h3 className="text-2xl font-extrabold text-[var(--ink)]">{t("exam.title")}</h3>
            <p className="mt-0.5 font-semibold text-[var(--ink-muted)]">{t("exam.tagline")}</p>
            <p className="mt-3 text-4xl font-extrabold text-[var(--blue)]">
              {formatKr(EXAM_PACKAGE_PRICE)}
            </p>

            <BenefitList items={sharedBenefits} compact />

            <div className="mt-3">
              <div className="flex items-center gap-3">
                <label
                  htmlFor="pricing-exam-date"
                  className="shrink-0 text-sm font-extrabold text-[var(--ink)]"
                >
                  {t("exam.dateLabel")}
                </label>
                <input
                  id="pricing-exam-date"
                  type="date"
                  min={minDate}
                  max={maxDate}
                  value={examDate}
                  onChange={(e) => setExamDate(e.target.value)}
                  className="pricing-date pricing-date-compact min-w-0 flex-1"
                />
              </div>
              {showExamError ? (
                <p className="mt-1.5 text-xs font-bold text-[var(--red-dark)]" role="alert">
                  {t("exam.dateError")}
                </p>
              ) : examValid && examDays !== null && formattedExamDate ? (
                <p className="mt-1.5 text-xs font-bold text-[var(--green)]">
                  {t("exam.accessSummary", { days: examDays, date: formattedExamDate })}
                </p>
              ) : (
                <p className="mt-1.5 text-xs font-bold text-[var(--ink-muted)]">{t("exam.dateHint")}</p>
              )}
            </div>

            <div className="mt-auto pt-4">
              <button
                type="button"
                className="btn-3d btn-red inline-flex w-full"
                disabled={loadingPlan !== null}
                onClick={() => void startCheckout("exam_package")}
              >
                {loadingPlan === "exam_package" ? t("checkoutLoading") : t("exam.cta")}
              </button>
            </div>
          </article>

          <article className="card order-3 flex h-full flex-col border-b-4 border-[var(--blue)] text-left shadow-[0_6px_0_var(--border)]">
            <h3 className="text-2xl font-extrabold text-[var(--ink)]">{t("days30.title")}</h3>
            <p className="mt-1 font-semibold text-[var(--ink-muted)]">{t("days30.tagline")}</p>
            <p className="mt-5 text-4xl font-extrabold text-[var(--blue)]">
              {formatKr(PLAN_30_DAYS_PRICE)}
            </p>
            <p className="mt-1 text-sm font-bold text-[var(--ink-muted)]">{t("oneTime")}</p>
            <BenefitList items={[...sharedBenefits, ...days30Extras]} />
            <div className="mt-auto pt-6">
              <button
                type="button"
                className="btn-3d btn-ghost inline-flex w-full"
                disabled={loadingPlan !== null}
                onClick={() => void startCheckout("days_30")}
              >
                {loadingPlan === "days_30" ? t("checkoutLoading") : t("days30.cta")}
              </button>
            </div>
          </article>
        </div>

        <p className="mt-8 text-sm font-semibold text-[var(--ink-muted)]">
          {t("alreadyPaid")}{" "}
          <Link href="/classroom" className="font-extrabold text-[var(--blue)] hover:underline">
            {t("goClassroom")}
          </Link>
        </p>
      </div>
    </section>
  );
}

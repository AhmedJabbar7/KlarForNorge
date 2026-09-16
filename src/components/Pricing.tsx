"use client";

import { useMemo, useState } from "react";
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

function ShieldIcon() {
  return (
    <svg viewBox="0 0 24 24" className="mt-0.5 h-5 w-5 shrink-0" aria-hidden>
      <path
        d="M12 3 5 6.5v5.2c0 4.4 2.9 8.3 7 9.3 4.1-1 7-4.9 7-9.3V6.5L12 3Z"
        fill="hsl(145 60% 38%)"
      />
      <path
        d="M8.5 12.2 11 14.7l4.5-5"
        fill="none"
        stroke="white"
        strokeWidth="2.2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}

export function Pricing() {
  const t = useTranslations("pricing");
  const locale = useLocale();
  const [examDate, setExamDate] = useState("");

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

  return (
    <section id="pricing" className="scroll-mt-24 px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-6xl text-center">
        <h2 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("subtitle")}</p>

        <div className="mt-14 grid gap-5 lg:grid-cols-3 lg:items-stretch">
          {/* 10 days */}
          <article className="card order-2 flex h-full flex-col border-b-4 border-[var(--blue)] text-left shadow-[0_6px_0_var(--border)] lg:order-1">
            <h3 className="text-2xl font-extrabold text-[var(--ink)]">{t("days10.title")}</h3>
            <p className="mt-1 font-semibold text-[var(--ink-muted)]">{t("days10.tagline")}</p>
            <p className="mt-5 text-4xl font-extrabold text-[var(--blue)]">
              {formatKr(PLAN_10_DAYS_PRICE)}
            </p>
            <p className="mt-1 text-sm font-bold text-[var(--ink-muted)]">{t("oneTime")}</p>
            <BenefitList items={[...sharedBenefits, ...days10Extras]} />
            <div className="mt-auto pt-6">
              <Link href="/signup" className="btn-3d btn-ghost inline-flex w-full">
                {t("days10.cta")}
              </Link>
            </div>
          </article>

          {/* Until exam — most popular */}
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

            <div className="mt-3 rounded-xl bg-[var(--green-soft)] px-3 py-2.5">
              <div className="flex items-start gap-2">
                <ShieldIcon />
                <p className="text-sm font-semibold text-[var(--ink)]">
                  <span className="font-extrabold text-[var(--green)]">
                    {t("exam.guaranteeTitle")}:{" "}
                  </span>
                  {t("exam.guaranteeBody")}{" "}
                  <span className="font-bold text-[var(--ink-muted)]">{t("exam.guaranteeTerms")}</span>
                </p>
              </div>
            </div>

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
              <Link href="/signup" className="btn-3d btn-red inline-flex w-full">
                {t("exam.cta")}
              </Link>
            </div>
          </article>

          {/* 30 days */}
          <article className="card order-3 flex h-full flex-col border-b-4 border-[var(--blue)] text-left shadow-[0_6px_0_var(--border)]">
            <h3 className="text-2xl font-extrabold text-[var(--ink)]">{t("days30.title")}</h3>
            <p className="mt-1 font-semibold text-[var(--ink-muted)]">{t("days30.tagline")}</p>
            <p className="mt-5 text-4xl font-extrabold text-[var(--blue)]">
              {formatKr(PLAN_30_DAYS_PRICE)}
            </p>
            <p className="mt-1 text-sm font-bold text-[var(--ink-muted)]">{t("oneTime")}</p>
            <BenefitList items={[...sharedBenefits, ...days30Extras]} />
            <div className="mt-auto pt-6">
              <Link href="/signup" className="btn-3d btn-ghost inline-flex w-full">
                {t("days30.cta")}
              </Link>
            </div>
          </article>
        </div>
      </div>
    </section>
  );
}

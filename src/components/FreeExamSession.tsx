"use client";

import { useCallback, useMemo, useState } from "react";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { AuthForm } from "@/components/AuthForm";
import { ExamRunner } from "@/components/ExamRunner";
import type { ExamId, ResolvedQuestion } from "@/lib/content";

type Phase = "intro" | "running" | "gate" | "results";

type FreeExamSessionProps = {
  exam: ExamId;
  durationMinutes: number;
  passingScore: number;
  questions: ResolvedQuestion[];
};

export function FreeExamSession({
  exam,
  durationMinutes,
  passingScore,
  questions,
}: FreeExamSessionProps) {
  const t = useTranslations("try");
  const [phase, setPhase] = useState<Phase>("intro");
  const [answers, setAnswers] = useState<Record<string, string>>({});

  const score = useMemo(() => {
    return questions.reduce((sum, q) => {
      return sum + (answers[q.id] === q.correctOptionId ? 1 : 0);
    }, 0);
  }, [answers, questions]);

  const percent = questions.length
    ? Math.round((score / questions.length) * 100)
    : 0;
  const passed = percent >= passingScore;

  const finish = useCallback((finalAnswers: Record<string, string>) => {
    setAnswers(finalAnswers);
    setPhase("gate");
  }, []);

  if (phase === "intro") {
    return (
      <div className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-12 sm:px-6">
        <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
          <h1 className="text-2xl font-extrabold text-[var(--blue)] sm:text-3xl">
            {t("introTitle", { count: questions.length })}
          </h1>
          <p className="mt-3 font-semibold text-[var(--ink-muted)]">
            {t("introBody", {
              count: questions.length,
              minutes: durationMinutes,
            })}
          </p>
          <p className="mt-2 font-bold text-[var(--ink)]">
            {t("introPass", { pass: passingScore })}
          </p>
          {exam === "citizenship" && (
            <p className="mt-3 rounded-xl bg-[var(--blue-soft)] px-3 py-2 text-sm font-bold text-[var(--blue)]">
              {t("introLanguageNote")}
            </p>
          )}
          <div className="mt-8 flex flex-col gap-3 sm:flex-row">
            <Link href="/try" className="btn-3d btn-ghost flex-1">
              {t("cancel")}
            </Link>
            <button
              type="button"
              className="btn-3d btn-red flex-1"
              onClick={() => setPhase("running")}
            >
              {t("begin")}
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (phase === "running") {
    return (
      <ExamRunner
        questions={questions}
        durationMinutes={durationMinutes}
        labels={{
          questionOf: (current, total) => t("questionOf", { current, total }),
          timeLeft: (time) => t("timeLeft", { time }),
          next: t("next"),
          submit: t("submit"),
        }}
        onComplete={finish}
      />
    );
  }

  if (phase === "gate") {
    return (
      <div className="mx-auto flex w-full max-w-md flex-1 flex-col justify-center px-4 py-12 sm:px-6">
        <div className="card border-b-4 shadow-[0_8px_0_var(--border)]">
          <h1 className="text-center text-2xl font-extrabold text-[var(--blue)]">
            {t("gateTitle")}
          </h1>
          <p className="mt-2 text-center font-semibold text-[var(--ink-muted)]">
            {t("gateBody")}
          </p>
          <div className="mt-6">
            <AuthForm
              mode="signup"
              hideTitle
              compact
              onSuccess={() => setPhase("results")}
            />
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-12 sm:px-6">
      <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
        <h1 className="text-2xl font-extrabold text-[var(--blue)] sm:text-3xl">
          {t("resultTitle", { score, total: questions.length })}
        </h1>
        <p className="mt-2 text-lg font-extrabold text-[var(--ink)]">
          {t("resultPercent", { percent })}
        </p>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">
          {passed ? t("resultPass") : t("resultFail")}
        </p>

        <div className="mt-8 rounded-2xl bg-[var(--blue-soft)] p-4 text-left">
          <p className="font-extrabold text-[var(--blue)]">{t("upsellTitle")}</p>
          <p className="mt-1 text-sm font-semibold text-[var(--ink-muted)]">
            {t("upsellBody")}
          </p>
          <Link href="/#pricing" className="btn-3d btn-red mt-4 inline-flex w-full">
            {t("upsellCta")}
          </Link>
        </div>

        <div className="mt-6 flex flex-col gap-3 sm:flex-row">
          <Link href="/" className="btn-3d btn-ghost flex-1">
            {t("backHome")}
          </Link>
          <button
            type="button"
            className="btn-3d btn-blue flex-1"
            onClick={() => {
              setAnswers({});
              setPhase("intro");
            }}
          >
            {t("retry")}
          </button>
        </div>
      </div>
    </div>
  );
}

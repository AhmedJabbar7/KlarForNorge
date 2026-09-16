"use client";

import { useCallback, useMemo, useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { ClassroomGate } from "@/components/ClassroomGate";
import { ExamRunner } from "@/components/ExamRunner";
import {
  getMock,
  getMockQuestions,
  resolveQuestion,
  resolveMockTitle,
  type LocaleCode,
} from "@/lib/content";
import { recordExamAttempt, useClassroomExam } from "@/lib/progress";

type Phase = "intro" | "running" | "review";

type ClassroomExamSessionProps = {
  mockId: string;
};

export function ClassroomExamSession({ mockId }: ClassroomExamSessionProps) {
  const t = useTranslations("classroom");
  const locale = useLocale() as LocaleCode;
  const { exam } = useClassroomExam();
  const mock = getMock(mockId);
  const [phase, setPhase] = useState<Phase>("intro");
  const [answers, setAnswers] = useState<Record<string, string>>({});

  const questions = useMemo(() => {
    if (!mock) return [];
    return getMockQuestions(mock).map((q) => resolveQuestion(q, exam, locale));
  }, [mock, exam, locale]);

  const score = useMemo(() => {
    return questions.reduce(
      (sum, q) => sum + (answers[q.id] === q.correctOptionId ? 1 : 0),
      0,
    );
  }, [answers, questions]);

  const percent = questions.length
    ? Math.round((score / questions.length) * 100)
    : 0;
  const passed = mock ? percent >= mock.passingScore : false;

  const finish = useCallback(
    (finalAnswers: Record<string, string>) => {
      setAnswers(finalAnswers);
      const correctCount = questions.reduce(
        (sum, q) => sum + (finalAnswers[q.id] === q.correctOptionId ? 1 : 0),
        0,
      );
      const pct = questions.length
        ? Math.round((correctCount / questions.length) * 100)
        : 0;
      void recordExamAttempt({
        mockId,
        score: pct,
        correctCount,
        totalQuestions: questions.length,
        completedAt: new Date().toISOString(),
        answers: finalAnswers,
      });
      setPhase("review");
    },
    [mockId, questions],
  );

  if (!mock) {
    return (
      <ClassroomGate>
        <p className="p-10 text-center font-bold">Exam not found</p>
      </ClassroomGate>
    );
  }

  if (phase === "intro") {
    return (
      <ClassroomGate>
        <div className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-12 sm:px-6">
          <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
            <h1 className="text-2xl font-extrabold text-[var(--blue)]">
              {t("examIntroTitle")}
            </h1>
            <p className="mt-2 text-lg font-extrabold text-[var(--ink)]">
              {resolveMockTitle(mock, locale, exam)}
            </p>
            <p className="mt-3 font-semibold text-[var(--ink-muted)]">
              {t("examIntroBody", {
                count: questions.length,
                minutes: mock.durationMinutes,
                pass: mock.passingScore,
              })}
            </p>
            <div className="mt-8 flex flex-col gap-3 sm:flex-row">
              <Link href="/classroom/exams" className="btn-3d btn-ghost flex-1">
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
      </ClassroomGate>
    );
  }

  if (phase === "running") {
    return (
      <ClassroomGate>
        <ExamRunner
          questions={questions}
          durationMinutes={mock.durationMinutes}
          labels={{
            questionOf: (current, total) => t("questionOf", { current, total }),
            timeLeft: (time) => t("timeLeft", { time }),
            next: t("next"),
            submit: t("submit"),
          }}
          onComplete={finish}
        />
      </ClassroomGate>
    );
  }

  return (
    <ClassroomGate>
      <section className="mx-auto w-full max-w-3xl px-4 py-10 sm:px-6">
        <div className="card border-b-4 text-center">
          <h1 className="text-2xl font-extrabold text-[var(--blue)]">
            {t("reviewTitle")}
          </h1>
          <p className="mt-3 text-xl font-extrabold text-[var(--ink)]">
            {t("reviewScore", {
              score,
              total: questions.length,
              percent,
            })}
          </p>
          <p
            className={`mt-2 font-extrabold ${passed ? "text-[var(--green)]" : "text-[var(--red)]"}`}
          >
            {passed ? t("reviewPass") : t("reviewFail")}
          </p>
          <div className="mt-6 flex flex-col gap-3 sm:flex-row">
            <Link href="/classroom/exams" className="btn-3d btn-ghost flex-1">
              {t("reviewBack")}
            </Link>
            <button
              type="button"
              className="btn-3d btn-red flex-1"
              onClick={() => {
                setAnswers({});
                setPhase("intro");
              }}
            >
              {t("reviewRetry")}
            </button>
          </div>
        </div>

        <div className="mt-8 space-y-4">
          {questions.map((q, i) => {
            const userAnswer = answers[q.id];
            const correct = userAnswer === q.correctOptionId;
            const userText =
              q.options.find((o) => o.id === userAnswer)?.text ?? "—";
            const correctText =
              q.options.find((o) => o.id === q.correctOptionId)?.text ?? "";
            return (
              <article key={q.id} className="card border-b-4 text-left">
                <p className="text-sm font-extrabold text-[var(--ink-muted)]">
                  {i + 1}. {q.stem}
                </p>
                <p
                  className={`mt-2 text-sm font-bold ${correct ? "text-[var(--green)]" : "text-[var(--red)]"}`}
                >
                  {t("showAnswer")}: {userText}
                </p>
                {!correct && (
                  <p className="mt-1 text-sm font-bold text-[var(--green)]">
                    {t("correctAnswer")}: {correctText}
                  </p>
                )}
                <p className="mt-2 text-sm font-semibold text-[var(--ink-muted)]">
                  {q.explanation}
                </p>
              </article>
            );
          })}
        </div>
      </section>
    </ClassroomGate>
  );
}

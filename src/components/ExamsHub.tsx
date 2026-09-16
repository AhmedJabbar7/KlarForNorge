"use client";

import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { ClassroomGate } from "@/components/ClassroomGate";
import {
  getMocks,
  resolveMockTitle,
  type LocaleCode,
} from "@/lib/content";
import { useClassroomExam, useProgress } from "@/lib/progress";

export function ExamsHub() {
  const t = useTranslations("classroom");
  const locale = useLocale() as LocaleCode;
  const { exam } = useClassroomExam();
  const { attempts } = useProgress();

  const mocks = getMocks(exam).filter((m) => !m.isDemo);

  function bestFor(mockId: string) {
    const scores = attempts.filter((a) => a.mockId === mockId).map((a) => a.score);
    if (!scores.length) return null;
    return Math.max(...scores);
  }

  return (
    <ClassroomGate>
      <section className="mx-auto w-full max-w-4xl px-4 py-10 sm:px-6">
        <h1 className="text-3xl font-extrabold text-[var(--blue)]">{t("examsTitle")}</h1>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{t("examsSubtitle")}</p>

        <div className="mt-8 grid gap-4">
          {mocks.map((mock) => {
            const best = bestFor(mock.id);
            return (
              <article
                key={mock.id}
                className="card flex flex-col gap-4 border-b-4 sm:flex-row sm:items-center sm:justify-between"
              >
                <div>
                  <h2 className="text-xl font-extrabold text-[var(--ink)]">
                    {resolveMockTitle(mock, locale, exam)}
                  </h2>
                  <p className="mt-1 text-sm font-bold text-[var(--ink-muted)]">
                    {t("questionsCount", { count: mock.questionIds.length })} ·{" "}
                    {t("minutes", { count: mock.durationMinutes })}
                  </p>
                  <p className="mt-1 text-sm font-extrabold text-[var(--blue)]">
                    {best !== null
                      ? t("bestScore", { score: best })
                      : t("noAttempts")}
                  </p>
                </div>
                <Link
                  href={`/classroom/exams/${mock.id}`}
                  className="btn-3d btn-red shrink-0"
                >
                  {t("startExam")}
                </Link>
              </article>
            );
          })}
        </div>
      </section>
    </ClassroomGate>
  );
}

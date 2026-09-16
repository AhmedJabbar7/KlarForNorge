"use client";

import { useMemo, useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { useSearchParams } from "next/navigation";
import { ClassroomGate } from "@/components/ClassroomGate";
import {
  getQuestions,
  getTopics,
  resolveQuestion,
  resolveTopic,
  type LocaleCode,
} from "@/lib/content";
import {
  recordPracticeAnswer,
  useClassroomExam,
  useProgress,
} from "@/lib/progress";

export function PracticePlayer() {
  const t = useTranslations("classroom");
  const locale = useLocale() as LocaleCode;
  const searchParams = useSearchParams();
  const initialTopic = searchParams.get("topic") ?? "all";
  const { exam } = useClassroomExam();
  const { practice } = useProgress();

  const topics = getTopics().map((topic) => resolveTopic(topic, locale));
  const [topicFilter, setTopicFilter] = useState(initialTopic);
  const [index, setIndex] = useState(0);
  const [selected, setSelected] = useState<string | null>(null);
  const [checked, setChecked] = useState(false);
  const [done, setDone] = useState(false);

  const [sessionSeed, setSessionSeed] = useState(() => Math.random());
  const sessionSize = 20;

  const questions = useMemo(() => {
    const all = getQuestions()
      .filter((q) => topicFilter === "all" || q.topicId === topicFilter)
      .map((q) => resolveQuestion(q, exam, locale));
    const shuffled = [...all];
    let seed = Math.floor(sessionSeed * 1_000_000) + topicFilter.length * 17;
    for (let i = shuffled.length - 1; i > 0; i -= 1) {
      seed = (seed * 16807) % 2147483647;
      const j = seed % (i + 1);
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled.slice(0, Math.min(sessionSize, shuffled.length));
  }, [topicFilter, exam, locale, sessionSeed]);

  const current = questions[index];
  const isCorrect = current && selected === current.correctOptionId;

  function resetSet(nextFilter = topicFilter) {
    setTopicFilter(nextFilter);
    setSessionSeed(Math.random());
    setIndex(0);
    setSelected(null);
    setChecked(false);
    setDone(false);
  }

  function onCheck() {
    if (!current || selected === null || checked) return;
    setChecked(true);
    void recordPracticeAnswer(current.topicId, selected === current.correctOptionId);
  }

  function onNext() {
    if (index + 1 >= questions.length) {
      setDone(true);
      return;
    }
    setIndex((i) => i + 1);
    setSelected(null);
    setChecked(false);
  }

  const answeredTotal = Object.values(practice).reduce((s, p) => s + p.answered, 0);
  const correctTotal = Object.values(practice).reduce((s, p) => s + p.correct, 0);

  return (
    <ClassroomGate>
      <section className="mx-auto w-full max-w-3xl px-4 py-10 sm:px-6">
        <h1 className="text-3xl font-extrabold text-[var(--blue)]">{t("practiceTitle")}</h1>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{t("practiceSubtitle")}</p>
        <p className="mt-2 text-sm font-bold text-[var(--ink-muted)]">
          {t("practiceStats", { answered: answeredTotal, correct: correctTotal })}
        </p>

        <div className="mt-6 flex flex-wrap gap-2">
          <FilterChip
            active={topicFilter === "all"}
            onClick={() => resetSet("all")}
            label={t("allTopics")}
          />
          {topics.map((topic) => (
            <FilterChip
              key={topic.id}
              active={topicFilter === topic.id}
              onClick={() => resetSet(topic.id)}
              label={topic.title}
            />
          ))}
        </div>

        {questions.length === 0 && (
          <p className="mt-10 font-bold text-[var(--ink-muted)]">{t("practiceEmpty")}</p>
        )}

        {done && (
          <div className="card mt-8 border-b-4 text-center">
            <p className="text-xl font-extrabold text-[var(--blue)]">{t("practiceDone")}</p>
            <button
              type="button"
              className="btn-3d btn-red mt-6"
              onClick={() => resetSet()}
            >
              {t("restart")}
            </button>
          </div>
        )}

        {!done && current && (
          <div className="card mt-8 border-b-4">
            <p className="text-sm font-extrabold text-[var(--ink-muted)]">
              {index + 1} / {questions.length}
            </p>
            <h2 className="mt-2 text-xl font-extrabold text-[var(--ink)]">
              {current.stem}
            </h2>
            <div className="mt-6 flex flex-col gap-3">
              {current.options.map((option) => {
                let state = "";
                if (checked) {
                  if (option.id === current.correctOptionId) state = "is-correct";
                  else if (option.id === selected) state = "is-wrong";
                } else if (selected === option.id) {
                  state = "border-[var(--blue)] bg-[var(--blue-soft)]";
                }
                return (
                  <button
                    key={option.id}
                    type="button"
                    disabled={checked}
                    className={`quiz-option ${state}`}
                    onClick={() => setSelected(option.id)}
                  >
                    {option.text}
                  </button>
                );
              })}
            </div>

            {checked && (
              <div className="mt-4 rounded-xl bg-[var(--snow-deep)] p-4">
                <p
                  className={`font-extrabold ${isCorrect ? "text-[var(--green)]" : "text-[var(--red)]"}`}
                >
                  {isCorrect ? t("correct") : t("wrong")}
                </p>
                <p className="mt-1 text-sm font-bold text-[var(--ink-muted)]">
                  {t("explanation")}
                </p>
                <p className="mt-1 font-semibold text-[var(--ink)]">
                  {current.explanation}
                </p>
              </div>
            )}

            <div className="mt-6">
              {!checked ? (
                <button
                  type="button"
                  className="btn-3d btn-red w-full disabled:opacity-50"
                  disabled={selected === null}
                  onClick={onCheck}
                >
                  {t("check")}
                </button>
              ) : (
                <button type="button" className="btn-3d btn-blue w-full" onClick={onNext}>
                  {t("next")}
                </button>
              )}
            </div>
          </div>
        )}
      </section>
    </ClassroomGate>
  );
}

function FilterChip({
  active,
  onClick,
  label,
}: {
  active: boolean;
  onClick: () => void;
  label: string;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`rounded-full border-2 px-3 py-1.5 text-sm font-extrabold ${
        active
          ? "border-[var(--blue)] bg-[var(--blue)] text-white"
          : "border-[var(--border)] bg-white text-[var(--ink-muted)]"
      }`}
    >
      {label}
    </button>
  );
}

"use client";

import { useMemo, useState } from "react";
import { useMessages, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { VikingMascot } from "./VikingMascot";

type Question = {
  prompt: string;
  options: string[];
  correctIndex: number;
  explanation: string;
};

export function QuizTeaser() {
  const t = useTranslations("quiz");
  const messages = useMessages();

  const questions = useMemo(
    () => (messages.questions as Question[]) ?? [],
    [messages],
  );

  const [index, setIndex] = useState(0);
  const [selected, setSelected] = useState<number | null>(null);
  const [checked, setChecked] = useState(false);
  const [score, setScore] = useState(0);
  const [done, setDone] = useState(false);

  const total = questions.length;
  const current = questions[index];
  const isCorrect = selected === current?.correctIndex;

  function reset() {
    setIndex(0);
    setSelected(null);
    setChecked(false);
    setScore(0);
    setDone(false);
  }

  function onCheck() {
    if (selected === null || checked || !current) return;
    setChecked(true);
    if (selected === current.correctIndex) {
      setScore((s) => s + 1);
    }
  }

  function onNext() {
    if (index + 1 >= total) {
      setDone(true);
      return;
    }
    setIndex((i) => i + 1);
    setSelected(null);
    setChecked(false);
  }

  function scoreMessage(s: number) {
    const ratio = total === 0 ? 0 : s / total;
    if (ratio >= 0.75) return t("scoreGood");
    if (ratio >= 0.5) return t("scoreOk");
    return t("scoreLow");
  }

  if (!current && !done) {
    return null;
  }

  return (
    <section id="quiz" className="scroll-mt-24 px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-3xl text-center">
        <p className="text-sm font-extrabold uppercase tracking-wider text-[var(--red)]">
          {t("eyebrow")}
        </p>
        <h2 className="mt-2 text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">
          {t("subtitle", { count: total })}
        </p>
      </div>

      <div className="card mx-auto mt-10 max-w-2xl shadow-[0_8px_0_var(--border)]">
        {done ? (
          <div className="pop-in text-center">
            <VikingMascot size={132} className="mx-auto" />
            <h3 className="mt-4 text-2xl font-extrabold text-[var(--blue)]">
              {t("scoreTitle", { score, total })}
            </h3>
            <p className="mt-2 font-semibold text-[var(--ink-muted)]">
              {scoreMessage(score)}
            </p>
            <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:justify-center">
              <Link href="/signup" className="btn-3d btn-red">
                {t("ctaSignup")}
              </Link>
              <button type="button" className="btn-3d btn-ghost" onClick={reset}>
                {t("retry")}
              </button>
            </div>
          </div>
        ) : (
          <div key={index} className="pop-in">
            <p className="text-sm font-extrabold text-[var(--ink-muted)]">
              {t("questionOf", { current: index + 1, total })}
            </p>
            <h3 className="mt-3 text-xl font-extrabold text-[var(--ink)] sm:text-2xl">
              {current.prompt}
            </h3>

            <div
              className="mt-6 flex flex-col gap-3"
              role="radiogroup"
              aria-label={current.prompt}
            >
              {current.options.map((opt, i) => {
                let state = "";
                if (checked) {
                  if (i === current.correctIndex) state = "is-correct";
                  else if (i === selected) state = "is-wrong";
                } else if (selected === i) {
                  state = "border-[var(--blue)] bg-[var(--blue-soft)]";
                }
                return (
                  <button
                    key={opt}
                    type="button"
                    role="radio"
                    aria-checked={selected === i}
                    disabled={checked}
                    className={`quiz-option ${state}`}
                    onClick={() => setSelected(i)}
                  >
                    {opt}
                  </button>
                );
              })}
            </div>

            {checked && (
              <div
                className={`mt-5 rounded-2xl border-2 p-4 text-left ${
                  isCorrect
                    ? "border-[var(--green)] bg-[var(--green-soft)]"
                    : "border-[var(--red)] bg-[var(--red-soft)]"
                }`}
                role="status"
              >
                <p className="font-extrabold">
                  {isCorrect ? t("correct") : t("wrong")}
                </p>
                <p className="mt-1 text-sm font-semibold text-[var(--ink)]">
                  <span className="font-extrabold">{t("explanation")}: </span>
                  {current.explanation}
                </p>
              </div>
            )}

            <div className="mt-6 flex justify-end">
              {!checked ? (
                <button
                  type="button"
                  className="btn-3d btn-blue disabled:cursor-not-allowed disabled:opacity-40"
                  disabled={selected === null}
                  onClick={onCheck}
                >
                  {t("check")}
                </button>
              ) : (
                <button type="button" className="btn-3d btn-red" onClick={onNext}>
                  {index + 1 >= total ? t("seeResults") : t("next")}
                </button>
              )}
            </div>
          </div>
        )}
      </div>
    </section>
  );
}

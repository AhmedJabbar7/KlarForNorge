"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import type { ResolvedQuestion } from "@/lib/content";

function formatTime(seconds: number) {
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `${m}:${s.toString().padStart(2, "0")}`;
}

export type ExamRunnerLabels = {
  questionOf: (current: number, total: number) => string;
  timeLeft: (time: string) => string;
  next: string;
  submit: string;
};

type ExamRunnerProps = {
  questions: ResolvedQuestion[];
  durationMinutes: number;
  labels: ExamRunnerLabels;
  onComplete: (answers: Record<string, string>) => void;
};

export function ExamRunner({
  questions,
  durationMinutes,
  labels,
  onComplete,
}: ExamRunnerProps) {
  const total = questions.length;
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [secondsLeft, setSecondsLeft] = useState(durationMinutes * 60);
  const [done, setDone] = useState(false);
  const answersRef = useRef(answers);
  const onCompleteRef = useRef(onComplete);

  answersRef.current = answers;
  onCompleteRef.current = onComplete;

  const current = questions[index];
  const selected = current ? answers[current.id] : undefined;
  const isLast = index >= total - 1;

  useEffect(() => {
    if (done) return;
    if (secondsLeft <= 0) {
      setDone(true);
      onCompleteRef.current(answersRef.current);
      return;
    }
    const id = window.setTimeout(() => setSecondsLeft((s) => s - 1), 1000);
    return () => window.clearTimeout(id);
  }, [secondsLeft, done]);

  const progress = useMemo(
    () => ((index + 1) / Math.max(total, 1)) * 100,
    [index, total],
  );

  if (!current || done) return null;

  function select(optionId: string) {
    setAnswers((prev) => ({ ...prev, [current.id]: optionId }));
  }

  function goNext() {
    if (!selected) return;
    const nextAnswers = { ...answers, [current.id]: selected };
    if (isLast) {
      setDone(true);
      onComplete(nextAnswers);
      return;
    }
    setIndex((i) => i + 1);
  }

  return (
    <div className="mx-auto w-full max-w-2xl px-4 py-8 sm:px-6">
      <div className="mb-6 flex items-center justify-between gap-4">
        <p className="text-sm font-extrabold text-[var(--ink-muted)]">
          {labels.questionOf(index + 1, total)}
        </p>
        <p
          className={`rounded-full px-3 py-1 text-sm font-extrabold ${
            secondsLeft <= 60
              ? "bg-[var(--red-soft)] text-[var(--red-dark)]"
              : "bg-[var(--blue-soft)] text-[var(--blue)]"
          }`}
        >
          {labels.timeLeft(formatTime(secondsLeft))}
        </p>
      </div>

      <div className="mb-6 h-2 overflow-hidden rounded-full bg-[var(--border)]">
        <div
          className="h-full rounded-full bg-[var(--red)] transition-all"
          style={{ width: `${Math.min(progress, 100)}%` }}
        />
      </div>

      <div className="card border-b-4">
        <h2 className="text-xl font-extrabold text-[var(--ink)] sm:text-2xl">
          {current.stem}
        </h2>
        <div className="mt-6 flex flex-col gap-3">
          {current.options.map((option) => {
            const active = selected === option.id;
            return (
              <button
                key={option.id}
                type="button"
                className={`quiz-option ${active ? "border-[var(--blue)] bg-[var(--blue-soft)]" : ""}`}
                onClick={() => select(option.id)}
              >
                {option.text}
              </button>
            );
          })}
        </div>
        <button
          type="button"
          className="btn-3d btn-red mt-6 w-full disabled:cursor-not-allowed disabled:opacity-50"
          disabled={!selected}
          onClick={goNext}
        >
          {isLast ? labels.submit : labels.next}
        </button>
      </div>
    </div>
  );
}

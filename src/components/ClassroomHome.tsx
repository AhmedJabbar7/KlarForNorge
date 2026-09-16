"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { ClassroomGate } from "@/components/ClassroomGate";
import { useClassroomExam } from "@/lib/progress";

export function ClassroomHome() {
  const t = useTranslations("classroom");
  const { exam, setExam } = useClassroomExam();

  const cards = [
    {
      href: "/classroom/topics" as const,
      title: t("cardReadTitle"),
      body: t("cardReadBody"),
    },
    {
      href: "/classroom/practice" as const,
      title: t("cardPracticeTitle"),
      body: t("cardPracticeBody"),
    },
    {
      href: "/classroom/exams" as const,
      title: t("cardExamTitle"),
      body: t("cardExamBody"),
    },
  ];

  return (
    <ClassroomGate>
      <section className="mx-auto w-full max-w-5xl px-4 py-10 sm:px-6">
        <div className="text-center">
          <h1 className="text-3xl font-extrabold text-[var(--blue)] sm:text-4xl">
            {t("homeTitle")}
          </h1>
          <p className="mx-auto mt-3 max-w-xl font-semibold text-[var(--ink-muted)]">
            {t("homeSubtitle")}
          </p>
        </div>

        <div className="mx-auto mt-8 max-w-md">
          <p className="mb-2 text-center text-sm font-extrabold text-[var(--ink-muted)]">
            {t("chooseExam")}
          </p>
          <div className="inline-flex w-full rounded-full border-2 border-[var(--border)] bg-white p-1">
            <ExamToggle
              active={exam === "social-studies"}
              onClick={() => void setExam("social-studies")}
              label={t("social")}
            />
            <ExamToggle
              active={exam === "citizenship"}
              onClick={() => void setExam("citizenship")}
              label={t("citizenship")}
            />
          </div>
          {exam === "citizenship" && (
            <p className="mt-3 text-center text-sm font-bold text-[var(--blue)]">
              {t("citizenshipLangNote")}
            </p>
          )}
        </div>

        <div className="mt-10 grid gap-4 md:grid-cols-3">
          {cards.map((card) => (
            <article
              key={card.href}
              className="card flex flex-col border-b-4 shadow-[0_6px_0_var(--border)]"
            >
              <h2 className="text-xl font-extrabold text-[var(--ink)]">{card.title}</h2>
              <p className="mt-2 flex-1 font-semibold text-[var(--ink-muted)]">
                {card.body}
              </p>
              <Link href={card.href} className="btn-3d btn-red mt-6 inline-flex w-full">
                {t("open")}
              </Link>
            </article>
          ))}
        </div>
      </section>
    </ClassroomGate>
  );
}

function ExamToggle({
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
      className={`flex-1 rounded-full px-3 py-2 text-sm font-extrabold transition-colors ${
        active
          ? "bg-[var(--blue)] text-white"
          : "text-[var(--ink-muted)] hover:text-[var(--ink)]"
      }`}
    >
      {label}
    </button>
  );
}

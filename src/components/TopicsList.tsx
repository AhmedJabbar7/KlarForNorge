"use client";

import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { ClassroomGate } from "@/components/ClassroomGate";
import {
  TOPIC_CATEGORIES,
  getTopicsByCategory,
  resolveTopic,
  type LocaleCode,
  type TopicCategoryId,
} from "@/lib/content";
import { useProgress, type TopicStatus } from "@/lib/progress";

export function TopicsList() {
  const t = useTranslations("classroom");
  const locale = useLocale() as LocaleCode;
  const { topics: progress } = useProgress();

  function statusLabel(status: TopicStatus | undefined) {
    if (status === "done") return t("statusDone");
    if (status === "in_progress") return t("statusInProgress");
    return t("statusNotStarted");
  }

  function statusClass(status: TopicStatus | undefined) {
    if (status === "done") return "bg-[var(--green-soft)] text-[var(--green)]";
    if (status === "in_progress") return "bg-[var(--blue-soft)] text-[var(--blue)]";
    return "bg-[var(--snow-deep)] text-[var(--ink-muted)]";
  }

  function categoryTitle(id: TopicCategoryId) {
    if (id === "education-work") return t("categoryEducationWork");
    if (id === "family-health") return t("categoryFamilyHealth");
    return t("categoryNorwayThenNow");
  }

  return (
    <ClassroomGate>
      <section className="mx-auto w-full max-w-4xl px-4 py-10 sm:px-6">
        <h1 className="text-3xl font-extrabold text-[var(--blue)]">{t("topicsTitle")}</h1>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{t("topicsSubtitle")}</p>

        <div className="mt-8 space-y-10">
          {TOPIC_CATEGORIES.map((category) => {
            const topics = getTopicsByCategory(category.id).map((topic) =>
              resolveTopic(topic, locale),
            );
            return (
              <div key={category.id}>
                <h2 className="text-sm font-extrabold uppercase tracking-wide text-[var(--ink-muted)]">
                  {categoryTitle(category.id)}
                </h2>
                <div className="mt-3 grid gap-4">
                  {topics.map((topic) => {
                    const status = progress[topic.id];
                    return (
                      <Link
                        key={topic.id}
                        href={`/classroom/topics/${topic.id}`}
                        className="card block border-b-4 transition-transform hover:-translate-y-0.5"
                      >
                        <div className="flex flex-wrap items-start justify-between gap-3">
                          <h3 className="text-xl font-extrabold text-[var(--ink)]">
                            {topic.title}
                          </h3>
                          <span
                            className={`rounded-full px-3 py-1 text-xs font-extrabold uppercase ${statusClass(status)}`}
                          >
                            {statusLabel(status)}
                          </span>
                        </div>
                        <p className="mt-2 font-semibold text-[var(--ink-muted)]">
                          {topic.summary}
                        </p>
                      </Link>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </div>
      </section>
    </ClassroomGate>
  );
}

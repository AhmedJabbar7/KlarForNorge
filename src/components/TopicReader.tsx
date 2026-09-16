"use client";

import { useEffect, useRef, type ReactNode } from "react";
import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { ClassroomGate } from "@/components/ClassroomGate";
import { getTopic, resolveTopic, type LocaleCode } from "@/lib/content";
import { setTopicStatus, useProgress } from "@/lib/progress";

type TopicReaderProps = {
  topicId: string;
};

function renderInline(text: string): ReactNode[] {
  const parts = text.split(/(\*\*[^*]+\*\*)/g);
  return parts.map((part, index) => {
    if (part.startsWith("**") && part.endsWith("**")) {
      return <strong key={index}>{part.slice(2, -2)}</strong>;
    }
    return <span key={index}>{part}</span>;
  });
}

export function TopicReader({ topicId }: TopicReaderProps) {
  const t = useTranslations("classroom");
  const locale = useLocale() as LocaleCode;
  const raw = getTopic(topicId);
  const { topics: topicProgress } = useProgress();
  const markedRef = useRef(false);

  useEffect(() => {
    markedRef.current = false;
  }, [topicId]);

  useEffect(() => {
    if (!raw || markedRef.current) return;
    const current = topicProgress[topicId];
    if (!current || current === "not_started") {
      markedRef.current = true;
      void setTopicStatus(topicId, "in_progress");
    }
  }, [raw, topicId, topicProgress]);

  if (!raw) {
    return (
      <ClassroomGate>
        <p className="p-10 text-center font-bold">Topic not found</p>
      </ClassroomGate>
    );
  }

  const topic = resolveTopic(raw, locale);
  const paragraphs = topic.bodyMarkdown.split(/\n\n+/);
  const verifiedLabel = new Intl.DateTimeFormat(locale === "no" ? "nb-NO" : "en-GB", {
    year: "numeric",
    month: "long",
    day: "numeric",
  }).format(new Date(topic.lastVerified));

  return (
    <ClassroomGate>
      <article className="mx-auto w-full max-w-3xl px-4 py-10 sm:px-6">
        <Link
          href="/classroom/topics"
          className="text-sm font-extrabold text-[var(--blue)] hover:underline"
        >
          ← {t("backTopics")}
        </Link>
        <h1 className="mt-4 text-3xl font-extrabold text-[var(--blue)]">{topic.title}</h1>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{topic.summary}</p>

        <div className="card mt-8 space-y-4 border-b-4">
          {paragraphs.map((block) => {
            if (block.startsWith("## ")) {
              return (
                <h2 key={block} className="text-xl font-extrabold text-[var(--ink)]">
                  {block.replace(/^##\s+/, "")}
                </h2>
              );
            }
            if (block.startsWith("### ")) {
              return (
                <h3 key={block} className="text-lg font-extrabold text-[var(--ink)]">
                  {block.replace(/^###\s+/, "")}
                </h3>
              );
            }
            if (block.startsWith("- ")) {
              const items = block.split("\n").filter((l) => l.startsWith("- "));
              return (
                <ul
                  key={block}
                  className="list-disc space-y-2 pl-5 font-semibold text-[var(--ink)]"
                >
                  {items.map((item) => (
                    <li key={item}>{renderInline(item.replace(/^-\s+/, ""))}</li>
                  ))}
                </ul>
              );
            }
            return (
              <p key={block} className="font-semibold leading-relaxed text-[var(--ink)]">
                {renderInline(block)}
              </p>
            );
          })}
        </div>

        <aside className="card mt-6 space-y-3 border-b-4 bg-[var(--snow-deep)]">
          <p className="text-sm font-semibold text-[var(--ink-muted)]">
            {t("lastVerified", { date: verifiedLabel })}
          </p>
          <div>
            <h2 className="text-sm font-extrabold uppercase tracking-wide text-[var(--ink-muted)]">
              {t("furtherReading")}
            </h2>
            <a
              href={topic.officialUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="mt-1 inline-block font-extrabold text-[var(--blue)] hover:underline"
            >
              {t("officialCourseLink")}
            </a>
          </div>
          <div>
            <h2 className="text-sm font-extrabold uppercase tracking-wide text-[var(--ink-muted)]">
              {t("sourcesTitle")}
            </h2>
            <ul className="mt-2 list-disc space-y-1 pl-5 font-semibold text-[var(--ink)]">
              {topic.sources.map((source) => (
                <li key={source.url}>
                  <a
                    href={source.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-[var(--blue)] hover:underline"
                  >
                    {source.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </aside>

        <div className="mt-8 flex flex-col gap-3 sm:flex-row">
          <button
            type="button"
            className="btn-3d btn-ghost flex-1"
            onClick={() => void setTopicStatus(topicId, "done")}
          >
            {t("markDone")}
          </button>
          <Link
            href={`/classroom/practice?topic=${topicId}`}
            className="btn-3d btn-red flex-1"
          >
            {t("practiceThis")}
          </Link>
        </div>
      </article>
    </ClassroomGate>
  );
}

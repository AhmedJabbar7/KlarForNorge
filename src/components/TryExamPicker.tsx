"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import type { ExamId } from "@/lib/content";

export function TryExamPicker() {
  const t = useTranslations("try");

  return (
    <section className="mx-auto flex w-full max-w-3xl flex-1 flex-col justify-center px-4 py-12 sm:px-6">
      <div className="text-center">
        <h1 className="text-3xl font-extrabold text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h1>
        <p className="mx-auto mt-3 max-w-xl font-semibold text-[var(--ink-muted)]">
          {t("subtitle")}
        </p>
      </div>

      <div className="mt-10 grid gap-4 sm:grid-cols-2">
        <ExamCard
          exam="social-studies"
          title={t("socialName")}
          blurb={t("socialBlurb")}
          cta={t("start")}
        />
        <ExamCard
          exam="citizenship"
          title={t("citizenshipName")}
          blurb={t("citizenshipBlurb")}
          cta={t("start")}
        />
      </div>

      <p className="mt-8 text-center">
        <Link href="/" className="font-extrabold text-[var(--blue)] hover:underline">
          {t("backHome")}
        </Link>
      </p>
    </section>
  );
}

function ExamCard({
  exam,
  title,
  blurb,
  cta,
}: {
  exam: ExamId;
  title: string;
  blurb: string;
  cta: string;
}) {
  return (
    <article className="card flex flex-col border-b-4 text-left shadow-[0_6px_0_var(--border)]">
      <h2 className="text-xl font-extrabold text-[var(--ink)]">{title}</h2>
      <p className="mt-2 flex-1 font-semibold text-[var(--ink-muted)]">{blurb}</p>
      <Link href={`/try/${exam}`} className="btn-3d btn-red mt-6 inline-flex w-full">
        {cta}
      </Link>
    </article>
  );
}

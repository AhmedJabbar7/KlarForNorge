import { useTranslations } from "next-intl";

export function ExamInfo() {
  const t = useTranslations("exams");

  const exams = [
    {
      key: "social",
      name: t("social.name"),
      facts: t.raw("social.facts") as string[],
      accent: "border-[var(--blue)]",
      badge: "bg-[var(--blue-soft)] text-[var(--blue)]",
    },
    {
      key: "citizenship",
      name: t("citizenship.name"),
      facts: t.raw("citizenship.facts") as string[],
      accent: "border-[var(--red)]",
      badge: "bg-[var(--red-soft)] text-[var(--red-dark)]",
    },
  ] as const;

  return (
    <section id="exams" className="scroll-mt-24 px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-6xl text-center">
        <h2 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("subtitle")}</p>

        <div className="mt-10 grid gap-5 md:grid-cols-2">
          {exams.map((exam) => (
            <article
              key={exam.key}
              className={`card border-b-4 text-left shadow-[0_6px_0_var(--border)] ${exam.accent}`}
            >
              <span
                className={`inline-block rounded-full px-3 py-1 text-xs font-extrabold uppercase tracking-wide ${exam.badge}`}
              >
                {exam.key === "social" ? "Samfunnskunnskap" : "Statsborger"}
              </span>
              <h3 className="mt-3 text-2xl font-extrabold text-[var(--ink)]">{exam.name}</h3>
              <ul className="mt-5 space-y-3">
                {exam.facts.map((fact) => (
                  <li key={fact} className="flex items-start gap-3 font-semibold text-[var(--ink)]">
                    <span
                      className="mt-1.5 inline-block h-2.5 w-2.5 shrink-0 rounded-full bg-[var(--red)]"
                      aria-hidden
                    />
                    {fact}
                  </li>
                ))}
              </ul>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}

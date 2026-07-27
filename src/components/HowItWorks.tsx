import { useTranslations } from "next-intl";

export function HowItWorks() {
  const t = useTranslations("how");
  const steps = t.raw("steps") as { title: string; body: string }[];

  return (
    <section className="px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-5xl text-center">
        <h2 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>

        <ol className="mt-10 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
          {steps.map((step, i) => (
            <li key={step.title} className="relative text-center">
              <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-[var(--red)] text-lg font-extrabold text-white shadow-[0_4px_0_var(--red-dark)]">
                {i + 1}
              </div>
              <h3 className="mt-4 text-lg font-extrabold text-[var(--ink)]">{step.title}</h3>
              <p className="mt-2 text-sm font-semibold text-[var(--ink-muted)]">{step.body}</p>
            </li>
          ))}
        </ol>
      </div>
    </section>
  );
}

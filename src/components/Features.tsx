import { useTranslations } from "next-intl";

const icons = [
  // Document / questions
  <svg key="q" viewBox="0 0 48 48" className="h-10 w-10" aria-hidden>
    <rect x="8" y="6" width="32" height="36" rx="8" fill="hsl(223 82% 34%)" />
    <path d="M16 16h16M16 24h16M16 32h10" stroke="white" strokeWidth="3" strokeLinecap="round" />
  </svg>,
  // Lightbulb / explanations
  <svg key="e" viewBox="0 0 48 48" className="h-10 w-10" aria-hidden>
    <circle cx="24" cy="20" r="12" fill="hsl(347 90% 55%)" />
    <path d="M18 34h12M20 38h8" stroke="hsl(223 82% 34%)" strokeWidth="3" strokeLinecap="round" />
    <path d="M24 12v4M16 16l2 2M32 16l-2 2" stroke="white" strokeWidth="2.5" strokeLinecap="round" />
  </svg>,
  // Chart / progress
  <svg key="p" viewBox="0 0 48 48" className="h-10 w-10" aria-hidden>
    <rect x="8" y="28" width="8" height="12" rx="2" fill="hsl(223 82% 34%)" />
    <rect x="20" y="18" width="8" height="22" rx="2" fill="hsl(347 90% 55%)" />
    <rect x="32" y="10" width="8" height="30" rx="2" fill="hsl(145 60% 38%)" />
  </svg>,
];

export function Features() {
  const t = useTranslations("features");
  const items = t.raw("items") as { title: string; body: string }[];

  return (
    <section id="features" className="scroll-mt-24 px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-5xl text-center">
        <h2 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("subtitle")}</p>

        <div className="mt-10 grid gap-5 sm:grid-cols-3">
          {items.map((item, i) => (
            <article
              key={item.title}
              className="card-soft text-left transition-transform hover:-translate-y-1"
            >
              <div className="mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-white shadow-[0_3px_0_var(--border)]">
                {icons[i]}
              </div>
              <h3 className="text-xl font-extrabold text-[var(--ink)]">{item.title}</h3>
              <p className="mt-2 font-semibold text-[var(--ink-muted)]">{item.body}</p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}

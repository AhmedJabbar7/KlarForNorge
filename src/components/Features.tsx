import { useTranslations } from "next-intl";

const icons = [
  <svg key="q" viewBox="0 0 48 48" className="h-16 w-16" aria-hidden>
    <rect x="8" y="6" width="32" height="36" rx="8" fill="hsl(223 82% 34%)" />
    <path d="M16 16h16M16 24h16M16 32h10" stroke="white" strokeWidth="3" strokeLinecap="round" />
  </svg>,
  <svg key="e" viewBox="0 0 48 48" className="h-16 w-16" aria-hidden>
    <circle cx="24" cy="20" r="12" fill="hsl(347 90% 55%)" />
    <path d="M18 34h12M20 38h8" stroke="hsl(223 82% 34%)" strokeWidth="3" strokeLinecap="round" />
    <path d="M24 12v4M16 16l2 2M32 16l-2 2" stroke="white" strokeWidth="2.5" strokeLinecap="round" />
  </svg>,
  <svg key="p" viewBox="0 0 48 48" className="h-16 w-16" aria-hidden>
    <rect x="8" y="28" width="8" height="12" rx="2" fill="hsl(223 82% 34%)" />
    <rect x="20" y="18" width="8" height="22" rx="2" fill="hsl(347 90% 55%)" />
    <rect x="32" y="10" width="8" height="30" rx="2" fill="hsl(145 60% 38%)" />
  </svg>,
];

const placeholderTones = [
  "bg-[var(--blue-soft)]",
  "bg-[var(--red-soft)]",
  "bg-[var(--green-soft)]",
];

/** Swap `null` for `{ src, alt }` when illustrations are ready. */
const FEATURE_IMAGES: Array<{ src: string; alt: string } | null> = [null, null, null];

function FeatureMedia({
  index,
  placeholderLabel,
}: {
  index: number;
  placeholderLabel: string;
}) {
  const image = FEATURE_IMAGES[index];

  return (
    <figure className="m-0">
      {image ? (
        <img
          src={image.src}
          alt={image.alt}
          className="aspect-[4/3] w-full rounded-[var(--radius-card)] object-cover shadow-[0_6px_0_var(--border)]"
        />
      ) : (
        <div
          className={`flex aspect-[4/3] w-full flex-col items-center justify-center gap-3 rounded-[var(--radius-card)] border-2 border-dashed border-[var(--border)] ${placeholderTones[index]} px-6`}
        >
          <div className="flex h-20 w-20 items-center justify-center rounded-2xl bg-white shadow-[0_3px_0_var(--border)]">
            {icons[index]}
          </div>
          <p className="text-sm font-bold text-[var(--ink-muted)]">{placeholderLabel}</p>
        </div>
      )}
    </figure>
  );
}

export function Features() {
  const t = useTranslations("features");
  const items = t.raw("items") as { title: string; body: string }[];

  return (
    <section id="features" className="scroll-mt-24 px-4 py-16 sm:px-6">
      <div className="mx-auto max-w-6xl">
        <div className="text-center">
          <h2 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
            {t("title")}
          </h2>
          <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("subtitle")}</p>
        </div>

        <div className="mt-12 flex flex-col gap-12 lg:gap-16">
          {items.map((item, i) => {
            const imageOnRight = i % 2 === 1;

            return (
              <article
                key={item.title}
                className="grid items-center gap-6 lg:grid-cols-2 lg:gap-14"
              >
                <div className={imageOnRight ? "lg:order-2" : undefined}>
                  <FeatureMedia
                    index={i}
                    placeholderLabel={t("imagePlaceholder")}
                  />
                </div>
                <div className={imageOnRight ? "lg:order-1" : undefined}>
                  <h3 className="text-2xl font-extrabold text-[var(--ink)] sm:text-3xl">
                    {item.title}
                  </h3>
                  <p className="mt-3 max-w-md text-lg font-semibold text-[var(--ink-muted)]">
                    {item.body}
                  </p>
                </div>
              </article>
            );
          })}
        </div>
      </div>
    </section>
  );
}

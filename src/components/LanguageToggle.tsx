"use client";

import { useLocale } from "next-intl";
import { usePathname, useRouter } from "@/i18n/navigation";
import { routing, type Locale } from "@/i18n/routing";

export function LanguageToggle() {
  const locale = useLocale() as Locale;
  const pathname = usePathname();
  const router = useRouter();

  function switchLocale(next: Locale) {
    if (next === locale) return;
    router.replace(pathname, { locale: next });
  }

  return (
    <div
      className="inline-flex items-center rounded-full border-2 border-[var(--border)] bg-white p-1 text-sm font-extrabold"
      role="group"
      aria-label="Language"
    >
      {routing.locales.map((loc) => {
        const active = loc === locale;
        return (
          <button
            key={loc}
            type="button"
            onClick={() => switchLocale(loc)}
            className={`rounded-full px-3 py-1 transition-colors ${
              active
                ? "bg-[var(--blue)] text-white"
                : "text-[var(--ink-muted)] hover:text-[var(--ink)]"
            }`}
            aria-pressed={active}
          >
            {loc.toUpperCase()}
          </button>
        );
      })}
    </div>
  );
}

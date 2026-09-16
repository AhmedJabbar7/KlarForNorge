"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { VikingMascot } from "./VikingMascot";

export function SiteFooter() {
  const t = useTranslations("footer");
  const year = new Date().getFullYear();

  const links = [
    { href: "/signup", label: t("privacy") },
    { href: "/signup", label: t("terms") },
    { href: "/signup", label: t("contact") },
    { href: "/signup", label: t("faq") },
  ] as const;

  return (
    <footer className="mt-8 border-t-2 border-[var(--border)] bg-white">
      <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-6 px-4 py-10 sm:flex-row sm:px-6">
        <div className="flex items-center gap-2 font-extrabold text-[var(--blue)]">
          <VikingMascot size={36} />
          <span>KlarForNorge</span>
        </div>
        <nav className="flex flex-wrap justify-center gap-5" aria-label="Footer">
          {links.map((link) => (
            <Link
              key={link.label}
              href={link.href}
              className="text-sm font-bold text-[var(--ink-muted)] hover:text-[var(--blue)]"
            >
              {link.label}
            </Link>
          ))}
        </nav>
        <p className="text-sm font-semibold text-[var(--ink-muted)]">
          {t("rights", { year })}
        </p>
      </div>
    </footer>
  );
}

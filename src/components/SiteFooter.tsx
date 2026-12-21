"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { VikingMascot } from "./VikingMascot";

export function SiteFooter() {
  const t = useTranslations("footer");
  const year = new Date().getFullYear();

  const links = [
    { href: "/faq" as const, label: t("faq") },
    { href: "/contact" as const, label: t("contact") },
    { href: "/privacy" as const, label: t("privacy") },
    { href: "/terms" as const, label: t("terms") },
    { href: "/refunds" as const, label: t("refunds") },
    { href: "/cookies" as const, label: t("cookies") },
  ];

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
              key={link.href}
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

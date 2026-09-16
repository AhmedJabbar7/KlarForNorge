"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { LanguageToggle } from "./LanguageToggle";
import { VikingMascot } from "./VikingMascot";

export function SiteHeader() {
  const t = useTranslations("nav");
  const [open, setOpen] = useState(false);

  const links = [{ href: "#exams" as const, label: t("examGuides") }];

  return (
    <header className="sticky top-0 z-50 border-b-2 border-[var(--border)] bg-[var(--snow)]/90 backdrop-blur-md">
      <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3 sm:px-6">
        <Link href="/" className="flex items-center gap-2 font-extrabold text-[var(--blue)]">
          <VikingMascot size={40} className="shrink-0" />
          <span className="text-lg tracking-tight">{t("brand")}</span>
        </Link>

        <nav className="hidden items-center gap-6 md:flex" aria-label="Main">
          {links.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-sm font-bold text-[var(--ink-muted)] transition-colors hover:text-[var(--blue)]"
            >
              {link.label}
            </a>
          ))}
          <LanguageToggle />
          <Link href="/login" className="btn-3d btn-ghost !px-4 !py-2 !text-sm">
            {t("signIn")}
          </Link>
          <Link href="/try" className="btn-3d btn-red !px-4 !py-2 !text-sm">
            {t("cta")}
          </Link>
        </nav>

        <div className="flex items-center gap-2 md:hidden">
          <LanguageToggle />
          <button
            type="button"
            className="rounded-xl border-2 border-[var(--border)] bg-white px-3 py-2 text-sm font-extrabold"
            aria-expanded={open}
            aria-controls="mobile-nav"
            onClick={() => setOpen((v) => !v)}
          >
            Menu
          </button>
        </div>
      </div>

      {open && (
        <div
          id="mobile-nav"
          className="border-t-2 border-[var(--border)] bg-white px-4 py-4 md:hidden"
        >
          <nav className="flex flex-col gap-3" aria-label="Mobile">
            {links.map((link) => (
              <a
                key={link.href}
                href={link.href}
                className="font-bold text-[var(--ink)]"
                onClick={() => setOpen(false)}
              >
                {link.label}
              </a>
            ))}
            <Link
              href="/login"
              className="btn-3d btn-ghost mt-2"
              onClick={() => setOpen(false)}
            >
              {t("signIn")}
            </Link>
            <Link
              href="/try"
              className="btn-3d btn-red"
              onClick={() => setOpen(false)}
            >
              {t("cta")}
            </Link>
          </nav>
        </div>
      )}
    </header>
  );
}

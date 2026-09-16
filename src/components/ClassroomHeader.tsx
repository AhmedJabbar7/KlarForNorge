"use client";

import { useState } from "react";
import { useTranslations } from "next-intl";
import { Link, usePathname, useRouter } from "@/i18n/navigation";
import { LanguageToggle } from "./LanguageToggle";
import { VikingMascot } from "./VikingMascot";
import { logout, useClassroomExam, useCurrentUser } from "@/lib/progress";

export function ClassroomHeader() {
  const t = useTranslations("classroom");
  const pathname = usePathname();
  const router = useRouter();
  const { exam } = useClassroomExam();
  const { user } = useCurrentUser();
  const [open, setOpen] = useState(false);

  async function handleSignOut() {
    await logout();
    setOpen(false);
    router.push("/");
    router.refresh();
  }

  const links = [
    { href: "/classroom/topics" as const, label: t("navRead") },
    { href: "/classroom/practice" as const, label: t("navPractice") },
    { href: "/classroom/exams" as const, label: t("navExam") },
    { href: "/billing" as const, label: t("navBilling") },
  ];

  function isActive(href: string) {
    return pathname === href || pathname.startsWith(`${href}/`);
  }

  return (
    <header className="sticky top-0 z-50 border-b-2 border-[var(--border)] bg-[var(--snow)]/90 backdrop-blur-md">
      <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3 sm:px-6">
        <Link
          href="/classroom"
          className="flex items-center gap-2 font-extrabold text-[var(--blue)]"
        >
          <VikingMascot size={40} className="shrink-0" />
          <span className="text-lg tracking-tight">{t("brand")}</span>
        </Link>

        <nav className="hidden items-center gap-5 md:flex" aria-label="Classroom">
          {links.map((link) => (
            <Link
              key={link.href}
              href={link.href}
              className={`text-sm font-bold transition-colors ${
                isActive(link.href)
                  ? "text-[var(--blue)]"
                  : "text-[var(--ink-muted)] hover:text-[var(--blue)]"
              }`}
            >
              {link.label}
            </Link>
          ))}
          {exam !== "citizenship" && <LanguageToggle />}
          {user ? (
            <button
              type="button"
              className="btn-3d btn-ghost !px-4 !py-2 !text-sm"
              onClick={handleSignOut}
            >
              {t("signOut")}
            </button>
          ) : (
            <Link href="/login" className="btn-3d btn-ghost !px-4 !py-2 !text-sm">
              {t("signIn")}
            </Link>
          )}
        </nav>

        <div className="flex items-center gap-2 md:hidden">
          {exam !== "citizenship" && <LanguageToggle />}
          <button
            type="button"
            className="rounded-xl border-2 border-[var(--border)] bg-white px-3 py-2 text-sm font-extrabold"
            aria-expanded={open}
            onClick={() => setOpen((v) => !v)}
          >
            Menu
          </button>
        </div>
      </div>

      {open && (
        <div className="border-t-2 border-[var(--border)] bg-white px-4 py-4 md:hidden">
          <nav className="flex flex-col gap-3">
            {links.map((link) => (
              <Link
                key={link.href}
                href={link.href}
                className="font-bold text-[var(--ink)]"
                onClick={() => setOpen(false)}
              >
                {link.label}
              </Link>
            ))}
            {user ? (
              <button type="button" className="btn-3d btn-ghost mt-2" onClick={handleSignOut}>
                {t("signOut")}
              </button>
            ) : (
              <Link
                href="/login"
                className="btn-3d btn-ghost mt-2"
                onClick={() => setOpen(false)}
              >
                {t("signIn")}
              </Link>
            )}
          </nav>
        </div>
      )}
    </header>
  );
}

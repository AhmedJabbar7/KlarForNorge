"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";

/** Server-rendered paywall shell (used when layout blocks unpaid users). */
export function ClassroomPaywall() {
  const t = useTranslations("classroom");

  return (
    <section className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-16 sm:px-6">
      <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
        <h1 className="text-2xl font-extrabold text-[var(--blue)] sm:text-3xl">
          {t("paywallTitle")}
        </h1>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">
          {t("paywallBody")}
        </p>
        <Link href="/#pricing" className="btn-3d btn-red mt-8 inline-flex w-full">
          {t("paywallCta")}
        </Link>
        <Link href="/" className="btn-3d btn-ghost mt-3 inline-flex w-full">
          KlarForNorge
        </Link>
      </div>
    </section>
  );
}

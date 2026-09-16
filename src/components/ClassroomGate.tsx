"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { useIsPaid } from "@/lib/progress";

export function ClassroomGate({ children }: { children: React.ReactNode }) {
  const t = useTranslations("classroom");
  const { paid, ready } = useIsPaid();

  if (!ready) {
    return (
      <div className="mx-auto flex w-full max-w-lg flex-1 items-center justify-center px-4 py-20">
        <div className="h-8 w-8 animate-pulse rounded-full bg-[var(--border)]" />
      </div>
    );
  }

  if (!paid) {
    return (
      <section className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-16 sm:px-6">
        <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
          <h1 className="text-2xl font-extrabold text-[var(--blue)] sm:text-3xl">
            {t("paywallTitle")}
          </h1>
          <p className="mt-3 font-semibold text-[var(--ink-muted)]">
            {t("paywallBody")}
          </p>
          <Link href="/login" className="btn-3d btn-red mt-8 inline-flex w-full">
            {t("signIn")}
          </Link>
          <Link href="/#pricing" className="btn-3d btn-ghost mt-3 inline-flex w-full">
            {t("paywallCta")}
          </Link>
          <Link
            href="/"
            className="mt-6 inline-block text-sm font-extrabold text-[var(--blue)] hover:underline"
          >
            KlarForNorge
          </Link>
        </div>
      </section>
    );
  }

  return <>{children}</>;
}

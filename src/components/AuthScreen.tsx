import { Suspense } from "react";
import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import { AuthForm, type AuthMode } from "./AuthForm";

type AuthScreenProps = {
  mode: AuthMode;
};

export async function AuthScreen({ mode }: AuthScreenProps) {
  const t = await getTranslations("auth");

  return (
    <section className="mx-auto flex w-full max-w-5xl flex-1 flex-col items-center justify-center px-4 py-10 sm:px-6 lg:py-16">
      <div className="relative w-full max-w-md">
        <Link
          href="/"
          className="absolute -top-1 -right-1 z-10 flex h-10 w-10 items-center justify-center rounded-full text-2xl font-extrabold text-[var(--ink-muted)] hover:bg-[var(--snow-deep)] hover:text-[var(--ink)]"
          aria-label={t("close")}
        >
          ×
        </Link>
        <div className="card border-b-4 px-5 py-8 sm:px-8">
          <Suspense fallback={<div className="h-40 animate-pulse rounded-xl bg-[var(--border)]" />}>
            <AuthForm mode={mode} />
          </Suspense>
        </div>
      </div>
    </section>
  );
}

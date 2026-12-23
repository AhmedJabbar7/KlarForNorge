"use client";

import { useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { authCallbackUrl } from "@/lib/auth-redirect";
import { createClient } from "@/lib/supabase/client";

export function ForgotPasswordForm() {
  const t = useTranslations("auth");
  const locale = useLocale();
  const [email, setEmail] = useState("");
  const [error, setError] = useState("");
  const [sent, setSent] = useState(false);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
      setError(t("errorEmail"));
      return;
    }
    setLoading(true);
    try {
      const supabase = createClient();
      const origin = window.location.origin;
      const { error: resetError } = await supabase.auth.resetPasswordForEmail(
        email.trim(),
        {
          redirectTo: authCallbackUrl(origin, `/${locale}/reset-password`),
        },
      );
      if (resetError) {
        setError(t("errorGeneric"));
        return;
      }
      setSent(true);
    } catch {
      setError(t("errorGeneric"));
    } finally {
      setLoading(false);
    }
  }

  if (sent) {
    return (
      <div className="pop-in text-center">
        <p className="text-xl font-extrabold text-[var(--blue)]">{t("resetSentTitle")}</p>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{t("resetSentBody")}</p>
        <Link href="/login" className="btn-3d btn-blue mt-6 inline-flex">
          {t("loginLink")}
        </Link>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="flex w-full flex-col gap-3" noValidate>
      <h1 className="mb-1 text-center text-2xl font-extrabold text-[var(--ink)] sm:text-3xl">
        {t("forgotTitle")}
      </h1>
      <p className="mb-2 text-center text-sm font-semibold text-[var(--ink-muted)]">
        {t("forgotBody")}
      </p>
      <label className="block">
        <span className="sr-only">{t("email")}</span>
        <input
          className="auth-input"
          type="email"
          name="email"
          autoComplete="email"
          placeholder={t("email")}
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          disabled={loading}
        />
      </label>
      {error && (
        <p className="rounded-xl bg-[var(--red-soft)] px-3 py-2 text-sm font-bold text-[var(--red-dark)]" role="alert">
          {error}
        </p>
      )}
      <button type="submit" className="btn-3d btn-red mt-1 w-full" disabled={loading}>
        {loading ? t("loading") : t("forgotCta")}
      </button>
      <Link
        href="/login"
        className="text-center text-sm font-extrabold text-[var(--blue)] hover:underline"
      >
        {t("loginLink")}
      </Link>
    </form>
  );
}

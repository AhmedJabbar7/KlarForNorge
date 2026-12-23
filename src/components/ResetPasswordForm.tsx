"use client";

import { useEffect, useState } from "react";
import { useTranslations } from "next-intl";
import { Link, useRouter } from "@/i18n/navigation";
import { createClient } from "@/lib/supabase/client";

export function ResetPasswordForm() {
  const t = useTranslations("auth");
  const router = useRouter();
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [done, setDone] = useState(false);
  const [sessionReady, setSessionReady] = useState(false);
  const [hasSession, setHasSession] = useState(false);

  useEffect(() => {
    let unsubscribe = () => {};

    try {
      const supabase = createClient();

      async function checkSession() {
        try {
          const {
            data: { user },
          } = await supabase.auth.getUser();
          setHasSession(Boolean(user));
        } catch {
          setHasSession(false);
        } finally {
          setSessionReady(true);
        }
      }

      void checkSession();

      const {
        data: { subscription },
      } = supabase.auth.onAuthStateChange((event, session) => {
        if (event === "PASSWORD_RECOVERY" || session?.user) {
          setHasSession(Boolean(session?.user));
          setSessionReady(true);
        }
      });

      unsubscribe = () => {
        subscription.unsubscribe();
      };
    } catch {
      setHasSession(false);
      setSessionReady(true);
    }

    return () => {
      unsubscribe();
    };
  }, []);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    if (password.length < 8) {
      setError(t("errorPassword"));
      return;
    }
    if (password !== confirm) {
      setError(t("errorPasswordMatch"));
      return;
    }
    setLoading(true);
    try {
      const supabase = createClient();
      const { error: updateError } = await supabase.auth.updateUser({ password });
      if (updateError) {
        setError(t("errorGeneric"));
        return;
      }
      setDone(true);
      setTimeout(() => {
        router.push("/classroom");
        router.refresh();
      }, 1500);
    } catch {
      setError(t("errorGeneric"));
    } finally {
      setLoading(false);
    }
  }

  if (!sessionReady) {
    return (
      <div className="h-24 animate-pulse rounded-xl bg-[var(--border)]" aria-hidden />
    );
  }

  if (!hasSession) {
    return (
      <div className="text-center">
        <h1 className="text-2xl font-extrabold text-[var(--ink)]">{t("resetTitle")}</h1>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("resetNeedLink")}</p>
        <Link href="/forgot-password" className="btn-3d btn-red mt-6 inline-flex">
          {t("forgotCta")}
        </Link>
      </div>
    );
  }

  if (done) {
    return (
      <div className="pop-in text-center">
        <p className="text-xl font-extrabold text-[var(--blue)]">{t("resetDoneTitle")}</p>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{t("resetDoneBody")}</p>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="flex w-full flex-col gap-3" noValidate>
      <h1 className="mb-1 text-center text-2xl font-extrabold text-[var(--ink)] sm:text-3xl">
        {t("resetTitle")}
      </h1>
      <label className="block">
        <span className="sr-only">{t("password")}</span>
        <input
          className="auth-input"
          type="password"
          name="password"
          autoComplete="new-password"
          placeholder={t("password")}
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          disabled={loading}
        />
      </label>
      <label className="block">
        <span className="sr-only">{t("confirmPassword")}</span>
        <input
          className="auth-input"
          type="password"
          name="confirmPassword"
          autoComplete="new-password"
          placeholder={t("confirmPassword")}
          value={confirm}
          onChange={(e) => setConfirm(e.target.value)}
          disabled={loading}
        />
      </label>
      {error && (
        <p className="rounded-xl bg-[var(--red-soft)] px-3 py-2 text-sm font-bold text-[var(--red-dark)]" role="alert">
          {error}
        </p>
      )}
      <button type="submit" className="btn-3d btn-red mt-1 w-full" disabled={loading}>
        {loading ? t("loading") : t("resetCta")}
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

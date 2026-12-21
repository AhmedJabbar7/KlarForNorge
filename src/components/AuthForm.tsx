"use client";

import { useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { useSearchParams } from "next/navigation";
import { Link, useRouter } from "@/i18n/navigation";
import { authCallbackUrl } from "@/lib/auth-redirect";
import { createClient } from "@/lib/supabase/client";
import { isPaidPlanId } from "@/lib/plans";

export type AuthMode = "login" | "signup";

type AuthFormProps = {
  mode: AuthMode;
  onSuccess?: () => void;
  hideTitle?: boolean;
  compact?: boolean;
};

function mapAuthError(
  message: string,
  t: (key: "errorCredentials" | "errorExists" | "errorPassword" | "errorGeneric") => string,
) {
  const lower = message.toLowerCase();
  if (
    lower.includes("invalid login") ||
    lower.includes("invalid credentials") ||
    lower.includes("email not confirmed")
  ) {
    return t("errorCredentials");
  }
  if (lower.includes("already registered") || lower.includes("user already")) {
    return t("errorExists");
  }
  if (lower.includes("password")) {
    return t("errorPassword");
  }
  return t("errorGeneric");
}

export function AuthForm({
  mode,
  onSuccess,
  hideTitle = false,
  compact = false,
}: AuthFormProps) {
  const t = useTranslations("auth");
  const locale = useLocale();
  const router = useRouter();
  const searchParams = useSearchParams();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [name, setName] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [loading, setLoading] = useState(false);
  const [needsConfirm, setNeedsConfirm] = useState(false);

  const isLogin = mode === "login";
  const authLinkError = searchParams.get("error") === "auth";

  async function resumeCheckoutIfNeeded() {
    const plan = searchParams.get("plan");
    if (!plan || !isPaidPlanId(plan)) return false;
    if (searchParams.get("consent") !== "1") return false;
    const examDate = searchParams.get("examDate") ?? undefined;
    const res = await fetch("/api/stripe/checkout", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        plan,
        examDate,
        locale,
        immediateAccessConsent: true,
      }),
    });
    const data = (await res.json()) as { url?: string };
    if (res.ok && data.url) {
      window.location.href = data.url;
      return true;
    }
    return false;
  }

  async function finishSuccess() {
    if (onSuccess) {
      onSuccess();
      return;
    }
    if (await resumeCheckoutIfNeeded()) {
      return;
    }
    const next = searchParams.get("next");
    if (next && next.startsWith("/")) {
      window.location.href = `/${locale}${next === "/" ? "" : next}`;
      return;
    }
    router.push("/classroom");
    router.refresh();
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    setNotice("");
    setNeedsConfirm(false);

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
      setError(t("errorEmail"));
      return;
    }
    if (password.length < 8) {
      setError(t("errorPassword"));
      return;
    }
    if (!isLogin && name.trim().length < 2) {
      setError(t("errorName"));
      return;
    }

    setLoading(true);
    const supabase = createClient();

    try {
      if (isLogin) {
        const { error: signInError } = await supabase.auth.signInWithPassword({
          email: email.trim(),
          password,
        });
        if (signInError) {
          setError(mapAuthError(signInError.message, t));
          return;
        }
        await finishSuccess();
        return;
      }

      const { data, error: signUpError } = await supabase.auth.signUp({
        email: email.trim(),
        password,
        options: {
          emailRedirectTo: authCallbackUrl(
            window.location.origin,
            `/${locale}/classroom`,
          ),
          data: {
            display_name: name.trim(),
            locale,
          },
        },
      });

      if (signUpError) {
        setError(mapAuthError(signUpError.message, t));
        return;
      }

      if (data.user && !data.session) {
        setNeedsConfirm(true);
        return;
      }

      if (data.user) {
        await supabase
          .from("profiles")
          .update({
            display_name: name.trim(),
            locale: locale === "en" ? "en" : "no",
          })
          .eq("id", data.user.id);
      }

      await finishSuccess();
    } catch {
      setError(t("errorGeneric"));
    } finally {
      setLoading(false);
    }
  }

  function handleSocial(provider: string) {
    setError("");
    setNotice(t("socialSoon", { provider }));
  }

  if (needsConfirm) {
    return (
      <div className="pop-in text-center">
        <p className="text-xl font-extrabold text-[var(--blue)]">{t("confirmTitle")}</p>
        <p className="mt-2 font-semibold text-[var(--ink-muted)]">{t("confirmBody")}</p>
        <Link href="/login" className="btn-3d btn-blue mt-6 inline-flex">
          {t("loginLink")}
        </Link>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="flex w-full flex-col gap-3" noValidate>
      {!hideTitle && (
        <h1 className="mb-1 text-center text-2xl font-extrabold text-[var(--ink)] sm:text-3xl">
          {isLogin ? t("loginTitle") : t("signupTitle")}
        </h1>
      )}

      {!isLogin && (
        <label className="block">
          <span className="sr-only">{t("name")}</span>
          <input
            className="auth-input"
            type="text"
            name="name"
            autoComplete="name"
            placeholder={t("name")}
            value={name}
            onChange={(e) => setName(e.target.value)}
            disabled={loading}
          />
        </label>
      )}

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

      <div className="relative">
        <label className="block">
          <span className="sr-only">{t("password")}</span>
          <input
            className="auth-input pr-14"
            type={showPassword ? "text" : "password"}
            name="password"
            autoComplete={isLogin ? "current-password" : "new-password"}
            placeholder={t("password")}
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            disabled={loading}
          />
        </label>
        <button
          type="button"
          className="absolute top-1/2 right-3 -translate-y-1/2 text-xs font-extrabold text-[var(--blue)]"
          onClick={() => setShowPassword((v) => !v)}
        >
          {showPassword ? t("hide") : t("show")}
        </button>
      </div>

      {(error || (isLogin && authLinkError)) && (
        <p className="rounded-xl bg-[var(--red-soft)] px-3 py-2 text-sm font-bold text-[var(--red-dark)]" role="alert">
          {error || t("errorAuthLink")}
        </p>
      )}
      {notice && (
        <p className="rounded-xl bg-[var(--blue-soft)] px-3 py-2 text-sm font-bold text-[var(--blue)]" role="status">
          {notice}
        </p>
      )}

      <button type="submit" className="btn-3d btn-red mt-1 w-full" disabled={loading}>
        {loading ? t("loading") : isLogin ? t("loginCta") : t("signupCta")}
      </button>

      {isLogin && (
        <Link
          href="/forgot-password"
          className="text-sm font-extrabold text-[var(--blue)] hover:underline"
        >
          {t("forgot")}
        </Link>
      )}

      {!isLogin && (
        <p className="text-center text-xs font-semibold text-[var(--ink-muted)]">
          {t.rich("terms", {
            terms: (chunks) => (
              <Link href="/terms" className="font-extrabold text-[var(--blue)] hover:underline">
                {chunks}
              </Link>
            ),
            privacy: (chunks) => (
              <Link href="/privacy" className="font-extrabold text-[var(--blue)] hover:underline">
                {chunks}
              </Link>
            ),
          })}
        </p>
      )}

      {!compact && (
        <>
          <div className="my-2 flex items-center gap-3">
            <span className="h-px flex-1 bg-[var(--border)]" />
            <span className="text-xs font-extrabold tracking-wide text-[var(--ink-muted)] uppercase">
              {t("or")}
            </span>
            <span className="h-px flex-1 bg-[var(--border)]" />
          </div>

          <div className="grid grid-cols-3 gap-2">
            <SocialButton label="Google" onClick={() => handleSocial("Google")}>
              <GoogleIcon />
            </SocialButton>
            <SocialButton label="Facebook" onClick={() => handleSocial("Facebook")}>
              <FacebookIcon />
            </SocialButton>
            <SocialButton label="Apple" onClick={() => handleSocial("Apple")}>
              <AppleIcon />
            </SocialButton>
          </div>

          <p className="mt-4 text-center text-sm font-bold text-[var(--ink-muted)]">
            {isLogin ? t("noAccount") : t("hasAccount")}{" "}
            <Link
              href={isLogin ? "/signup" : "/login"}
              className="font-extrabold text-[var(--blue)] hover:underline"
            >
              {isLogin ? t("signupLink") : t("loginLink")}
            </Link>
          </p>
        </>
      )}
    </form>
  );
}

function SocialButton({
  label,
  onClick,
  children,
}: {
  label: string;
  onClick: () => void;
  children: React.ReactNode;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-label={label}
      className="btn-3d btn-ghost !px-0 !py-3"
    >
      {children}
    </button>
  );
}

function GoogleIcon() {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true">
      <path
        fill="#4285F4"
        d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"
      />
      <path
        fill="#34A853"
        d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"
      />
      <path
        fill="#FBBC05"
        d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l3.66-2.84z"
      />
      <path
        fill="#EA4335"
        d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"
      />
    </svg>
  );
}

function FacebookIcon() {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true">
      <path
        fill="#1877F2"
        d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.09 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.7 4.54-4.7 1.32 0 2.7.24 2.7.24v2.98h-1.52c-1.5 0-1.97.93-1.97 1.89v2.26h3.34l-.53 3.49h-2.81V24C19.61 23.09 24 18.1 24 12.07z"
      />
    </svg>
  );
}

function AppleIcon() {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true">
      <path
        fill="currentColor"
        d="M16.37 12.64c.03-3.18 2.6-4.7 2.72-4.78-1.48-2.17-3.79-2.47-4.61-2.5-1.96-.2-3.83 1.16-4.82 1.16-.99 0-2.53-1.13-4.16-1.1-2.14.03-4.12 1.25-5.22 3.17-2.23 3.87-.57 9.6 1.6 12.74 1.06 1.54 2.32 3.26 3.98 3.2 1.62-.07 2.23-1.04 4.19-1.04s2.51.99 4.21 1.02c1.74.03 2.84-1.57 3.89-3.12 1.22-1.79 1.72-3.52 1.75-3.61-.04-.02-3.36-1.29-3.53-5.14zM13.9 3.9c.89-1.08 1.49-2.58 1.33-4.07-1.28.05-2.84.86-3.76 1.94-.83.96-1.55 2.5-1.36 3.97 1.44.11 2.91-.73 3.79-1.84z"
      />
    </svg>
  );
}

"use client";

import { useEffect, useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { createClient } from "@/lib/supabase/client";

export function BillingAccount() {
  const t = useTranslations("billing");
  const locale = useLocale();
  const [accessUntil, setAccessUntil] = useState<string | null>(null);
  const [plan, setPlan] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [portalLoading, setPortalLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    async function load() {
      const supabase = createClient();
      const {
        data: { user },
      } = await supabase.auth.getUser();
      if (!user) {
        setLoading(false);
        return;
      }
      const { data } = await supabase
        .from("entitlements")
        .select("plan, access_until")
        .eq("user_id", user.id)
        .gt("access_until", new Date().toISOString())
        .order("access_until", { ascending: false })
        .limit(1)
        .maybeSingle();

      if (data) {
        setPlan(data.plan);
        setAccessUntil(
          new Date(data.access_until).toLocaleDateString(
            locale === "no" ? "nb-NO" : "en-GB",
            { day: "numeric", month: "long", year: "numeric" },
          ),
        );
      }
      setLoading(false);
    }
    void load();
  }, [locale]);

  async function openPortal() {
    setError("");
    setPortalLoading(true);
    try {
      const res = await fetch("/api/stripe/portal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ locale }),
      });
      const data = (await res.json()) as { url?: string; error?: string };
      if (!res.ok || !data.url) {
        setError(data.error || t("portalError"));
        return;
      }
      window.location.href = data.url;
    } catch {
      setError(t("portalError"));
    } finally {
      setPortalLoading(false);
    }
  }

  return (
    <section className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-16 sm:px-6">
      <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
        <h1 className="text-2xl font-extrabold text-[var(--blue)] sm:text-3xl">
          {t("accountTitle")}
        </h1>
        {loading ? (
          <div className="mx-auto mt-8 h-8 w-8 animate-pulse rounded-full bg-[var(--border)]" />
        ) : accessUntil ? (
          <>
            <p className="mt-3 font-semibold text-[var(--ink-muted)]">
              {t("accountActive", { plan: plan ?? "" })}
            </p>
            <p className="mt-2 text-sm font-extrabold text-[var(--green)]">
              {t("accessUntil", { date: accessUntil })}
            </p>
            <p className="mt-4 text-xs font-semibold text-[var(--ink-muted)]">
              {t("expiryNote")}
            </p>
          </>
        ) : (
          <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("accountNone")}</p>
        )}

        {error && (
          <p className="mt-4 rounded-xl bg-[var(--red-soft)] px-3 py-2 text-sm font-bold text-[var(--red-dark)]" role="alert">
            {error}
          </p>
        )}

        <button
          type="button"
          className="btn-3d btn-ghost mt-8 inline-flex w-full"
          disabled={portalLoading}
          onClick={() => void openPortal()}
        >
          {portalLoading ? t("portalLoading") : t("manageBilling")}
        </button>
        {!accessUntil && (
          <Link href="/#pricing" className="btn-3d btn-red mt-3 inline-flex w-full">
            {t("viewPricing")}
          </Link>
        )}
        <Link href="/classroom" className="btn-3d btn-ghost mt-3 inline-flex w-full">
          {t("openClassroom")}
        </Link>
      </div>
    </section>
  );
}

"use client";

import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { useIsPaid } from "@/lib/progress";
import { createClient } from "@/lib/supabase/client";
import { useEffect, useState } from "react";
import { useLocale } from "next-intl";

export function BillingSuccess() {
  const t = useTranslations("billing");
  const locale = useLocale();
  const { paid, ready } = useIsPaid();
  const [portalLoading, setPortalLoading] = useState(false);
  const [accessUntil, setAccessUntil] = useState<string | null>(null);

  useEffect(() => {
    async function load() {
      const supabase = createClient();
      const {
        data: { user },
      } = await supabase.auth.getUser();
      if (!user) return;
      const { data } = await supabase
        .from("entitlements")
        .select("access_until")
        .eq("user_id", user.id)
        .gt("access_until", new Date().toISOString())
        .order("access_until", { ascending: false })
        .limit(1)
        .maybeSingle();
      if (data?.access_until) {
        setAccessUntil(
          new Date(data.access_until).toLocaleDateString(
            locale === "no" ? "nb-NO" : "en-GB",
            { day: "numeric", month: "long", year: "numeric" },
          ),
        );
      }
    }
    void load();
  }, [locale]);

  async function openPortal() {
    setPortalLoading(true);
    try {
      const res = await fetch("/api/stripe/portal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ locale }),
      });
      const data = (await res.json()) as { url?: string };
      if (data.url) {
        window.location.href = data.url;
        return;
      }
    } finally {
      setPortalLoading(false);
    }
  }

  return (
    <section className="mx-auto flex w-full max-w-lg flex-1 flex-col justify-center px-4 py-16 sm:px-6">
      <div className="card border-b-4 text-center shadow-[0_8px_0_var(--border)]">
        <h1 className="text-2xl font-extrabold text-[var(--blue)] sm:text-3xl">
          {t("successTitle")}
        </h1>
        <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("successBody")}</p>
        {accessUntil && (
          <p className="mt-4 text-sm font-extrabold text-[var(--green)]">
            {t("accessUntil", { date: accessUntil })}
          </p>
        )}
        {!ready ? (
          <div className="mx-auto mt-8 h-8 w-8 animate-pulse rounded-full bg-[var(--border)]" />
        ) : (
          <Link
            href="/classroom"
            className="btn-3d btn-red mt-8 inline-flex w-full"
          >
            {paid ? t("openClassroom") : t("refreshAccess")}
          </Link>
        )}
        <button
          type="button"
          className="btn-3d btn-ghost mt-3 inline-flex w-full"
          disabled={portalLoading}
          onClick={() => void openPortal()}
        >
          {portalLoading ? t("portalLoading") : t("manageBilling")}
        </button>
        <p className="mt-4 text-xs font-semibold text-[var(--ink-muted)]">
          {t("expiryNote")}
        </p>
      </div>
    </section>
  );
}

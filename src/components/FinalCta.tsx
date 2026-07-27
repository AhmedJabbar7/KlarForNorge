import { useTranslations } from "next-intl";
import { VikingMascot } from "./VikingMascot";

export function FinalCta() {
  const t = useTranslations("finalCta");

  return (
    <section className="px-4 py-16 sm:px-6">
      <div className="card mx-auto max-w-3xl border-b-4 border-[var(--blue)] bg-[var(--blue-soft)] text-center shadow-[0_8px_0_var(--border)]">
        <VikingMascot size={100} className="mx-auto mascot-bob" />
        <h2 className="mt-4 text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
          {t("title")}
        </h2>
        <p className="mx-auto mt-3 max-w-md font-semibold text-[var(--ink-muted)]">
          {t("subtitle")}
        </p>
        <a href="#quiz" className="btn-3d btn-red mt-8 inline-flex">
          {t("cta")}
        </a>
      </div>
    </section>
  );
}

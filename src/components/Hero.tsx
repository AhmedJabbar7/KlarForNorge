import { useTranslations } from "next-intl";
import { VikingMascot } from "./VikingMascot";

export function Hero() {
  const t = useTranslations("hero");

  return (
    <section className="mx-auto grid max-w-5xl items-center gap-10 px-4 py-14 sm:px-6 sm:py-20 lg:grid-cols-[1.1fr_0.9fr]">
      <div className="fade-up order-2 text-center lg:order-1 lg:text-left">
        <h1 className="text-4xl font-extrabold tracking-tight text-[var(--blue)] sm:text-5xl lg:text-6xl">
          {t("headline")}
        </h1>
        <p className="mx-auto mt-4 max-w-xl text-lg font-semibold text-[var(--ink-muted)] sm:text-xl lg:mx-0">
          {t("subhead")}
        </p>
        <div className="mt-8 flex flex-col items-center gap-3 sm:flex-row lg:justify-start">
          <a href="#quiz" className="btn-3d btn-red w-full sm:w-auto">
            {t("cta")}
          </a>
        </div>
        <p className="mt-4 text-sm font-bold text-[var(--ink-muted)]">{t("trust")}</p>
      </div>

      <div className="order-1 flex justify-center lg:order-2">
        <div className="mascot-bob relative">
          <div className="absolute inset-0 -z-10 scale-110 rounded-full bg-[var(--blue-soft)] blur-2xl" />
          <VikingMascot size={240} className="sm:h-[280px] sm:w-[280px]" />
        </div>
      </div>
    </section>
  );
}

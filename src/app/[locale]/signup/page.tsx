import { getTranslations, setRequestLocale } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import { VikingMascot } from "@/components/VikingMascot";

type Props = {
  params: Promise<{ locale: string }>;
};

export default async function SignupPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  const t = await getTranslations("signup");

  return (
    <section className="mx-auto flex max-w-lg flex-col items-center px-4 py-24 text-center sm:px-6">
      <VikingMascot size={140} className="mascot-bob" />
      <h1 className="mt-6 text-3xl font-extrabold text-[var(--blue)] sm:text-4xl">
        {t("title")}
      </h1>
      <p className="mt-3 font-semibold text-[var(--ink-muted)]">{t("body")}</p>
      <Link href="/" className="btn-3d btn-blue mt-8">
        {t("back")}
      </Link>
    </section>
  );
}

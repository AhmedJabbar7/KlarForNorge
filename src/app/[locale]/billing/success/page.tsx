import { setRequestLocale } from "next-intl/server";
import { getTranslations } from "next-intl/server";
import { BillingSuccess } from "@/components/BillingSuccess";

type Props = {
  params: Promise<{ locale: string }>;
};

export async function generateMetadata({ params }: Props) {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "billing" });
  return { title: t("successTitle") };
}

export default async function BillingSuccessPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  return <BillingSuccess />;
}

import { setRequestLocale } from "next-intl/server";
import { getTranslations } from "next-intl/server";
import { BillingAccount } from "@/components/BillingAccount";

type Props = {
  params: Promise<{ locale: string }>;
};

export async function generateMetadata({ params }: Props) {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "billing" });
  return { title: t("accountTitle") };
}

export default async function BillingPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  return <BillingAccount />;
}

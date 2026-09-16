import { setRequestLocale } from "next-intl/server";
import { TryExamPicker } from "@/components/TryExamPicker";

type Props = {
  params: Promise<{ locale: string }>;
};

export default async function TryPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  return <TryExamPicker />;
}

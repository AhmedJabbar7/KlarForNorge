import { setRequestLocale } from "next-intl/server";
import { ExamsHub } from "@/components/ExamsHub";

type Props = {
  params: Promise<{ locale: string }>;
};

export default async function ClassroomExamsPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  return <ExamsHub />;
}

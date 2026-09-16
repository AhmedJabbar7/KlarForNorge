import { setRequestLocale } from "next-intl/server";
import { TopicsList } from "@/components/TopicsList";

type Props = {
  params: Promise<{ locale: string }>;
};

export default async function ClassroomTopicsPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  return <TopicsList />;
}

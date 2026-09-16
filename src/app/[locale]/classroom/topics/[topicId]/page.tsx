import { setRequestLocale } from "next-intl/server";
import { notFound } from "next/navigation";
import { TopicReader } from "@/components/TopicReader";
import { getTopic } from "@/lib/content";

type Props = {
  params: Promise<{ locale: string; topicId: string }>;
};

export default async function ClassroomTopicPage({ params }: Props) {
  const { locale, topicId } = await params;
  setRequestLocale(locale);
  if (!getTopic(topicId)) notFound();
  return <TopicReader topicId={topicId} />;
}

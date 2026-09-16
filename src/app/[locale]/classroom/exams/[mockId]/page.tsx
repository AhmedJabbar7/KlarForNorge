import { setRequestLocale } from "next-intl/server";
import { notFound } from "next/navigation";
import { ClassroomExamSession } from "@/components/ClassroomExamSession";
import { getMock } from "@/lib/content";

type Props = {
  params: Promise<{ locale: string; mockId: string }>;
};

export default async function ClassroomExamPage({ params }: Props) {
  const { locale, mockId } = await params;
  setRequestLocale(locale);
  const mock = getMock(mockId);
  if (!mock || mock.isDemo) notFound();
  return <ClassroomExamSession mockId={mockId} />;
}

import { setRequestLocale } from "next-intl/server";
import { notFound } from "next/navigation";
import { FreeExamSession } from "@/components/FreeExamSession";
import {
  getDemoMock,
  getMockQuestions,
  isExamId,
  resolveQuestion,
  type LocaleCode,
} from "@/lib/content";

type Props = {
  params: Promise<{ locale: string; exam: string }>;
};

export default async function TryExamPage({ params }: Props) {
  const { locale, exam } = await params;
  setRequestLocale(locale);

  if (!isExamId(exam)) notFound();

  const mock = getDemoMock(exam);
  if (!mock) notFound();

  const questions = getMockQuestions(mock).map((q) =>
    resolveQuestion(q, exam, locale as LocaleCode),
  );

  return (
    <FreeExamSession
      exam={exam}
      durationMinutes={mock.durationMinutes}
      passingScore={mock.passingScore}
      questions={questions}
    />
  );
}

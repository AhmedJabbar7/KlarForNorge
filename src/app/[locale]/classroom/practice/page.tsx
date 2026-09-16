import { Suspense } from "react";
import { setRequestLocale } from "next-intl/server";
import { PracticePlayer } from "@/components/PracticePlayer";

type Props = {
  params: Promise<{ locale: string }>;
};

export default async function ClassroomPracticePage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  return (
    <Suspense fallback={<div className="p-10 text-center font-bold">…</div>}>
      <PracticePlayer />
    </Suspense>
  );
}

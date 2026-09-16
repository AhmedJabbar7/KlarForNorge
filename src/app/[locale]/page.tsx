import { setRequestLocale } from "next-intl/server";
import { Hero } from "@/components/Hero";
import { Features } from "@/components/Features";
import { Pricing } from "@/components/Pricing";
import { ExamInfo } from "@/components/ExamInfo";
import { HowItWorks } from "@/components/HowItWorks";
import { FinalCta } from "@/components/FinalCta";

type Props = {
  params: Promise<{ locale: string }>;
};

export default async function HomePage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);

  return (
    <>
      <Hero />
      <Pricing />
      <Features />
      <ExamInfo />
      <HowItWorks />
      <FinalCta />
    </>
  );
}

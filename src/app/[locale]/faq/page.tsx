import type { Metadata } from "next";
import { setRequestLocale } from "next-intl/server";
import { getFaqItems } from "@/content/legal";

type Props = {
  params: Promise<{ locale: string }>;
};

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { locale } = await params;
  const isEn = locale === "en";
  return {
    title: isEn ? "FAQ · KlarForNorge" : "FAQ · KlarForNorge",
    description: isEn
      ? "Answers about exams, pricing, refunds, and accounts."
      : "Svar om prøver, priser, refusjon og konto.",
    alternates: {
      canonical: `/${locale}/faq`,
      languages: { no: "/no/faq", en: "/en/faq" },
    },
  };
}

export default async function FaqPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  const items = getFaqItems(locale);
  const isEn = locale === "en";

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: items.map((item) => ({
      "@type": "Question",
      name: item.question,
      acceptedAnswer: {
        "@type": "Answer",
        text: item.answer,
      },
    })),
  };

  return (
    <article className="mx-auto w-full max-w-3xl px-4 py-12 sm:px-6">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
      <h1 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
        {isEn ? "Frequently asked questions" : "Ofte stilte spørsmål"}
      </h1>
      <p className="mt-3 text-lg font-semibold text-[var(--ink-muted)]">
        {isEn
          ? "Short answers about the exams, free practice, payment, and accounts."
          : "Korte svar om prøvene, gratis øving, betaling og konto."}
      </p>
      <dl className="mt-10 space-y-6">
        {items.map((item) => (
          <div key={item.question} className="card border-b-4">
            <dt className="text-lg font-extrabold text-[var(--ink)]">
              {item.question}
            </dt>
            <dd className="mt-2 font-semibold leading-relaxed text-[var(--ink-muted)]">
              {item.answer}
            </dd>
          </div>
        ))}
      </dl>
    </article>
  );
}

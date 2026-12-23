import type { Metadata } from "next";
import { setRequestLocale } from "next-intl/server";
import { LegalDocumentView } from "@/components/LegalDocumentView";
import {
  getLegalDocument,
  type LegalDocId,
} from "@/content/legal";

type LocaleParams = { params: Promise<{ locale: string }> };

export function legalMetadata(id: LegalDocId) {
  return async function generateMetadata({
    params,
  }: LocaleParams): Promise<Metadata> {
    const { locale } = await params;
    const document = getLegalDocument(id, locale);
    const path = `/${locale}/${id}`;

    return {
      title: `${document.title} · KlarForNorge`,
      description: document.description,
      alternates: {
        canonical: path,
        languages: {
          no: `/no/${id}`,
          en: `/en/${id}`,
        },
      },
    };
  };
}

export function LegalDocPage({ id }: { id: LegalDocId }) {
  return async function Page({ params }: LocaleParams) {
    const { locale } = await params;
    setRequestLocale(locale);
    return <LegalDocumentView document={getLegalDocument(id, locale)} />;
  };
}

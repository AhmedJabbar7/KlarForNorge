import { cookiesByLocale } from "./cookies";
import { faqByLocale } from "./faq";
import { privacyByLocale } from "./privacy";
import { refundsByLocale } from "./refunds";
import { termsByLocale } from "./terms";
import type { FaqItem, LegalDocument } from "./types";

export type LegalLocale = "no" | "en";
export type LegalDocId = "privacy" | "terms" | "refunds" | "cookies";

const docs = {
  privacy: privacyByLocale,
  terms: termsByLocale,
  refunds: refundsByLocale,
  cookies: cookiesByLocale,
} as const;

export function resolveLegalLocale(locale: string): LegalLocale {
  return locale === "en" ? "en" : "no";
}

export function getLegalDocument(
  id: LegalDocId,
  locale: string,
): LegalDocument {
  return docs[id][resolveLegalLocale(locale)];
}

export function getFaqItems(locale: string): FaqItem[] {
  return faqByLocale[resolveLegalLocale(locale)];
}

export type { FaqItem, LegalDocument, LegalSection } from "./types";

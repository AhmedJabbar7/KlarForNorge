export type LocaleCode = "no" | "en";
export type ExamId = "social-studies" | "citizenship";

export type LocalizedString = {
  no: string;
  en?: string;
};

export type TopicCategoryId =
  | "education-work"
  | "family-health"
  | "norway-then-now";

export type TopicSource = {
  label: string;
  url: string;
};

export type Topic = {
  id: string;
  categoryId: TopicCategoryId;
  title: LocalizedString;
  summary: LocalizedString;
  bodyMarkdown: LocalizedString;
  /** Further reading on the official course site (not a content source for our wording). */
  officialUrl: string;
  /** Primary sources used to write and verify the lesson. */
  sources: TopicSource[];
  /** ISO date when the lesson facts were last checked. */
  lastVerified: string;
};

export type QuestionOption = {
  id: string;
  text: LocalizedString;
};

export type Question = {
  id: string;
  topicId: string;
  stem: LocalizedString;
  options: QuestionOption[];
  correctOptionId: string;
  explanation: LocalizedString;
};

export type MockExam = {
  id: string;
  exam: ExamId;
  title: LocalizedString;
  isDemo: boolean;
  durationMinutes: number;
  passingScore: number;
  questionIds: string[];
};

export function pickLocalized(
  value: LocalizedString,
  locale: LocaleCode,
  forceNo = false,
): string {
  if (forceNo) return value.no;
  return value[locale] ?? value.no;
}

export function questionLanguage(
  exam: ExamId,
  siteLocale: LocaleCode,
): LocaleCode {
  return exam === "citizenship" ? "no" : siteLocale;
}

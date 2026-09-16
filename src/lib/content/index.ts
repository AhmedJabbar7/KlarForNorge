import topicsData from "../../../content/topics.json";
import questionsData from "../../../content/questions.json";
import mocksData from "../../../content/mocks.json";
import type {
  ExamId,
  LocaleCode,
  MockExam,
  Question,
  Topic,
  TopicCategoryId,
  TopicSource,
} from "./types";
import { pickLocalized, questionLanguage } from "./types";

export type {
  ExamId,
  LocaleCode,
  LocalizedString,
  MockExam,
  Question,
  QuestionOption,
  Topic,
  TopicCategoryId,
  TopicSource,
} from "./types";

export { pickLocalized, questionLanguage } from "./types";

const topics = topicsData as Topic[];
const questions = questionsData as Question[];
const mocks = mocksData as MockExam[];

export const EXAMS: {
  id: ExamId;
  name: { no: string; en: string };
  blurb: { no: string; en: string };
}[] = [
  {
    id: "social-studies",
    name: {
      no: "Samfunnskunnskapsprøven",
      en: "Social Studies Exam",
    },
    blurb: {
      no: "Kan tas på flere språk, inkludert engelsk.",
      en: "Available in several languages, including English.",
    },
  },
  {
    id: "citizenship",
    name: {
      no: "Statsborgerprøven",
      en: "Citizenship Exam",
    },
    blurb: {
      no: "Må tas på norsk (bokmål eller nynorsk).",
      en: "Must be taken in Norwegian (Bokmål or Nynorsk).",
    },
  },
];

export function isExamId(value: string): value is ExamId {
  return value === "social-studies" || value === "citizenship";
}

export function getTopics(): Topic[] {
  return topics;
}

export function getTopic(topicId: string): Topic | undefined {
  return topics.find((t) => t.id === topicId);
}

export function getQuestions(): Question[] {
  return questions;
}

export function getQuestionsByTopic(topicId: string): Question[] {
  return questions.filter((q) => q.topicId === topicId);
}

export function getQuestion(questionId: string): Question | undefined {
  return questions.find((q) => q.id === questionId);
}

export function getMocks(exam?: ExamId): MockExam[] {
  if (!exam) return mocks;
  return mocks.filter((m) => m.exam === exam);
}

export function getMock(mockId: string): MockExam | undefined {
  return mocks.find((m) => m.id === mockId);
}

export function getDemoMock(exam: ExamId): MockExam | undefined {
  return mocks.find((m) => m.exam === exam && m.isDemo);
}

export function getMockQuestions(mock: MockExam): Question[] {
  return mock.questionIds
    .map((id) => getQuestion(id))
    .filter((q): q is Question => Boolean(q));
}

export type ResolvedQuestion = {
  id: string;
  topicId: string;
  stem: string;
  options: { id: string; text: string }[];
  correctOptionId: string;
  explanation: string;
};

export function resolveQuestion(
  question: Question,
  exam: ExamId,
  siteLocale: LocaleCode,
): ResolvedQuestion {
  const lang = questionLanguage(exam, siteLocale);
  const forceNo = exam === "citizenship";
  return {
    id: question.id,
    topicId: question.topicId,
    stem: pickLocalized(question.stem, lang, forceNo),
    options: question.options.map((o) => ({
      id: o.id,
      text: pickLocalized(o.text, lang, forceNo),
    })),
    correctOptionId: question.correctOptionId,
    explanation: pickLocalized(question.explanation, lang, forceNo),
  };
}

export const TOPIC_CATEGORIES: {
  id: TopicCategoryId;
  order: number;
}[] = [
  { id: "education-work", order: 0 },
  { id: "family-health", order: 1 },
  { id: "norway-then-now", order: 2 },
];

export function getTopicsByCategory(categoryId: TopicCategoryId): Topic[] {
  return topics.filter((t) => t.categoryId === categoryId);
}

export function resolveTopic(
  topic: Topic,
  locale: LocaleCode,
): {
  id: string;
  categoryId: TopicCategoryId;
  title: string;
  summary: string;
  bodyMarkdown: string;
  officialUrl: string;
  sources: TopicSource[];
  lastVerified: string;
} {
  return {
    id: topic.id,
    categoryId: topic.categoryId,
    title: pickLocalized(topic.title, locale),
    summary: pickLocalized(topic.summary, locale),
    bodyMarkdown: pickLocalized(topic.bodyMarkdown, locale),
    officialUrl: topic.officialUrl,
    sources: topic.sources,
    lastVerified: topic.lastVerified,
  };
}

export function resolveMockTitle(
  mock: MockExam,
  locale: LocaleCode,
  exam: ExamId,
): string {
  return pickLocalized(mock.title, questionLanguage(exam, locale), exam === "citizenship");
}

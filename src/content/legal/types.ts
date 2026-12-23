export type LegalSection = {
  heading: string;
  paragraphs: string[];
};

export type LegalDocument = {
  title: string;
  description: string;
  updatedLabel: string;
  updated: string;
  intro: string;
  sections: LegalSection[];
};

export type FaqItem = {
  question: string;
  answer: string;
};

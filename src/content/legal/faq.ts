import type { FaqItem } from "./types";

export const faqByLocale: Record<"no" | "en", FaqItem[]> = {
  en: [
    {
      question: "Which exams does KlarForNorge cover?",
      answer:
        "Social Studies (samfunnskunnskapsprøven) and Citizenship (statsborgerprøven). The app is a practice tool and is not an official exam service.",
    },
    {
      question: "Can I use the site in English?",
      answer:
        "Yes. The interface is available in Norwegian and English. The Citizenship exam itself is in Norwegian, so those practice questions stay in Norwegian.",
    },
    {
      question: "What is free?",
      answer:
        "You can take a 15-question demo exam without paying. Full topic lessons, the question bank, and the longer mock exams need Classroom access.",
    },
    {
      question: "How do paid plans work?",
      answer:
        "You pay once for 10 days, 30 days, or access until a chosen exam date within 100 days. Plans do not renew automatically.",
    },
    {
      question: "Do you guarantee that I will pass?",
      answer:
        "No. KlarForNorge helps you practise. We do not guarantee an official exam result.",
    },
    {
      question: "Can I get a refund?",
      answer:
        "Consumers have a 14-day right of withdrawal, unless digital delivery has started after you gave the consent asked for at checkout. See the refunds page.",
    },
    {
      question: "I forgot my password. What now?",
      answer:
        "Use Forgot password on the login page. We send a reset link to your email if an account exists.",
    },
    {
      question: "How do I contact you?",
      answer:
        "Open the contact page. Billing questions can also be handled from the billing page after you have paid.",
    },
  ],
  no: [
    {
      question: "Hvilke prøver dekker KlarForNorge?",
      answer:
        "Samfunnskunnskapsprøven og statsborgerprøven. Appen er et øvingsverktøy og er ikke en offisiell prøvetjeneste.",
    },
    {
      question: "Kan jeg bruke nettstedet på engelsk?",
      answer:
        "Ja. Grensesnittet finnes på norsk og engelsk. Statsborgerprøven tas på norsk, så de øvingsspørsmålene blir værende på norsk.",
    },
    {
      question: "Hva er gratis?",
      answer:
        "Du kan ta en demo-prøve med 15 spørsmål uten å betale. Fulle temaleksjoner, spørsmålsbanken og de lengre mock-prøvene krever Classroom-tilgang.",
    },
    {
      question: "Hvordan fungerer de betalte planene?",
      answer:
        "Du betaler én gang for 10 dager, 30 dager, eller tilgang frem til en valgt prøvedato innen 100 dager. Planene fornyes ikke automatisk.",
    },
    {
      question: "Garanterer dere at jeg består?",
      answer:
        "Nei. KlarForNorge hjelper deg å øve. Vi garanterer ikke et offisielt prøveresultat.",
    },
    {
      question: "Kan jeg få pengene tilbake?",
      answer:
        "Forbrukere har 14 dagers angrerett, med mindre digital levering har startet etter at du ga samtykket kassen ber om. Se refusjonssiden.",
    },
    {
      question: "Jeg har glemt passordet. Hva gjør jeg?",
      answer:
        "Bruk Glemt passord på innloggingssiden. Vi sender en lenke til e-posten din hvis det finnes en konto.",
    },
    {
      question: "Hvordan kontakter jeg dere?",
      answer:
        "Åpne kontaktsiden. Betalingsspørsmål kan også håndteres fra betalingssiden etter at du har betalt.",
    },
  ],
};

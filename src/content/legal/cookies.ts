import type { LegalDocument } from "./types";

export const cookiesByLocale: Record<"no" | "en", LegalDocument> = {
  en: {
    title: "Cookie Policy",
    description: "Which cookies and similar technologies KlarForNorge uses.",
    updatedLabel: "Last updated",
    updated: "21 December 2026",
    intro:
      "This page lists the cookies and similar storage the site uses today. We only use what is needed to run the service.",
    sections: [
      {
        heading: "What we use",
        paragraphs: [
          "Sign-in cookies from Supabase Auth keep you logged in and refresh the session. These are strictly necessary for Classroom, billing, and password reset.",
          "A language preference is stored so the site can show Norwegian or English after you switch locale.",
          "Stripe may set cookies on its hosted checkout and billing pages to process payment and prevent fraud. Those pages are controlled by Stripe.",
        ],
      },
      {
        heading: "What we do not use",
        paragraphs: [
          "We do not currently use analytics cookies, advertising cookies, or social-media tracking pixels.",
          "If that changes, we will update this page and ask for consent where the law requires it.",
        ],
      },
      {
        heading: "How to control cookies",
        paragraphs: [
          "You can block or delete cookies in your browser. If you block necessary cookies, sign-in and paid access will not work.",
          "More about personal data is in the privacy policy.",
        ],
      },
    ],
  },
  no: {
    title: "Informasjonskapsler",
    description:
      "Hvilke informasjonskapsler og lignende teknologi KlarForNorge bruker.",
    updatedLabel: "Sist oppdatert",
    updated: "21. desember 2026",
    intro:
      "Denne siden viser hvilke informasjonskapsler og lignende lagring nettstedet bruker i dag. Vi bruker bare det som trengs for å drive tjenesten.",
    sections: [
      {
        heading: "Hva vi bruker",
        paragraphs: [
          "Innloggingskapsler fra Supabase Auth holder deg innlogget og fornyer økten. Disse er strengt nødvendige for Classroom, betaling og tilbakestilling av passord.",
          "Et språkvalg lagres slik at nettstedet kan vise norsk eller engelsk etter at du bytter språk.",
          "Stripe kan sette informasjonskapsler på sine betalte kasse- og portalsider for å gjennomføre betaling og hindre svindel. De sidene styres av Stripe.",
        ],
      },
      {
        heading: "Hva vi ikke bruker",
        paragraphs: [
          "Vi bruker foreløpig ikke analyse-kapsler, annonsekapsler eller sporingspiksler fra sosiale medier.",
          "Hvis det endrer seg, oppdaterer vi denne siden og ber om samtykke der loven krever det.",
        ],
      },
      {
        heading: "Slik styrer du informasjonskapsler",
        paragraphs: [
          "Du kan blokkere eller slette informasjonskapsler i nettleseren. Hvis du blokkerer nødvendige kapsler, vil innlogging og betalt tilgang ikke virke.",
          "Mer om personopplysninger står i personvernerklæringen.",
        ],
      },
    ],
  },
};

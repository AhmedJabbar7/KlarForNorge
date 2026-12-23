import type { LegalDocument } from "./types";

export const termsByLocale: Record<"no" | "en", LegalDocument> = {
  en: {
    title: "Terms of Service",
    description: "The rules for using KlarForNorge and buying Classroom access.",
    updatedLabel: "Last updated",
    updated: "21 December 2026",
    intro:
      "These terms apply when you use KlarForNorge, create an account, or buy access. By using the service you agree to them.",
    sections: [
      {
        heading: "The service",
        paragraphs: [
          "KlarForNorge is a practice tool for Norway’s Social Studies exam (samfunnskunnskapsprøven) and Citizenship exam (statsborgerprøven). It offers a free demo, topic lessons, practice questions, and mock exams.",
          "The service is independent. It is not affiliated with Kompetanse Norge, HK-dir, or any official exam authority. Practice questions are original study material, not official exam papers.",
          "We work to keep lessons accurate, but exam rules and official facts can change. Always check official sources before test day.",
        ],
      },
      {
        heading: "Accounts",
        paragraphs: [
          "You must give a valid email address and keep your password private. You are responsible for activity on your account.",
          "You must be old enough to enter a binding contract, or have a parent or guardian’s consent.",
          "We may suspend an account that is used to share paid access, scrape the question bank, or disrupt the service.",
        ],
      },
      {
        heading: "Free and paid access",
        paragraphs: [
          "The free demo does not require payment. Full Classroom access requires a one-time purchase: 10 days, 30 days, or access until a chosen exam date within 100 days.",
          "Paid plans do not renew automatically. Access ends at the end of the purchased period.",
          "Prices are shown in Norwegian kroner and include the checkout amount charged by Stripe.",
        ],
      },
      {
        heading: "No exam-result guarantee",
        paragraphs: [
          "KlarForNorge does not guarantee that you will pass an official exam. Results depend on your preparation, the official test, and rules outside our control.",
          "Any earlier marketing line that promised free access until you pass is withdrawn. It is not part of these terms.",
        ],
      },
      {
        heading: "Acceptable use",
        paragraphs: [
          "You may use the content for your own exam preparation. You may not copy, resell, or publish the lessons or question bank.",
          "You may not try to bypass the paywall, share login details, or reverse engineer the service except where the law allows it.",
        ],
      },
      {
        heading: "Withdrawal and refunds",
        paragraphs: [
          "Consumers in Norway and the EEA have a 14-day right of withdrawal for distance contracts. For digital Classroom access, that right can end once delivery starts, if you gave express prior consent and acknowledged the loss of the right.",
          "Checkout asks for that consent before payment. Details are on the refunds page.",
        ],
      },
      {
        heading: "Liability",
        paragraphs: [
          "The service is provided as a study aid. To the extent the law allows, we are not liable for exam results, lost study time, or indirect loss.",
          "Nothing in these terms limits rights you have as a consumer under Norwegian law.",
        ],
      },
      {
        heading: "Changes and contact",
        paragraphs: [
          "We may update these terms. The date at the top shows the current version. Continued use after an update means you accept the new terms, unless the law requires a different process.",
          "Questions about these terms can be sent through the contact page.",
        ],
      },
      {
        heading: "Governing law",
        paragraphs: [
          "These terms are governed by Norwegian law. Consumer disputes can be brought before the Norwegian Consumer Authority / Consumer Disputes Commission where those bodies have competence, or before the ordinary courts.",
        ],
      },
    ],
  },
  no: {
    title: "Vilkår for bruk",
    description: "Reglene for å bruke KlarForNorge og kjøpe Classroom-tilgang.",
    updatedLabel: "Sist oppdatert",
    updated: "21. desember 2026",
    intro:
      "Disse vilkårene gjelder når du bruker KlarForNorge, oppretter konto eller kjøper tilgang. Ved å bruke tjenesten godtar du dem.",
    sections: [
      {
        heading: "Tjenesten",
        paragraphs: [
          "KlarForNorge er et øvingsverktøy for samfunnskunnskapsprøven og statsborgerprøven. Tjenesten har gratis demo, temaleksjoner, øvingsspørsmål og mock-prøver.",
          "Tjenesten er uavhengig. Den er ikke tilknyttet Kompetanse Norge, HK-dir eller noen offentlig prøvemyndighet. Øvingsspørsmålene er eget lærestoff, ikke offisielle prøvesett.",
          "Vi jobber for at leksjonene skal være korrekte, men prøveregler og offentlige fakta kan endre seg. Sjekk alltid offisielle kilder før prøvedagen.",
        ],
      },
      {
        heading: "Konto",
        paragraphs: [
          "Du må oppgi en gyldig e-postadresse og holde passordet privat. Du er ansvarlig for aktivitet på kontoen.",
          "Du må være gammel nok til å inngå en bindende avtale, eller ha samtykke fra forelder eller verge.",
          "Vi kan stenge en konto som brukes til å dele betalt tilgang, hente ut spørsmålsbanken eller forstyrre tjenesten.",
        ],
      },
      {
        heading: "Gratis og betalt tilgang",
        paragraphs: [
          "Den gratis demoen krever ikke betaling. Full Classroom-tilgang krever et engangskjøp: 10 dager, 30 dager, eller tilgang frem til en valgt prøvedato innen 100 dager.",
          "Betalte planer fornyes ikke automatisk. Tilgangen slutter når den kjøpte perioden er over.",
          "Prisene vises i norske kroner og er beløpet som belastes i Stripe.",
        ],
      },
      {
        heading: "Ingen garanti for prøveresultat",
        paragraphs: [
          "KlarForNorge garanterer ikke at du består en offisiell prøve. Resultatet avhenger av egen innsats, den offisielle prøven og regler vi ikke styrer.",
          "Eventuell tidligere markedsføring om gratis tilgang til du består, er trukket tilbake. Den er ikke en del av disse vilkårene.",
        ],
      },
      {
        heading: "Akseptabel bruk",
        paragraphs: [
          "Du kan bruke innholdet til egen prøveforberedelse. Du kan ikke kopiere, videreselge eller publisere leksjonene eller spørsmålsbanken.",
          "Du kan ikke forsøke å omgå betalingsmuren, dele innlogging eller omvendt utvikle tjenesten, med mindre loven gir rett til det.",
        ],
      },
      {
        heading: "Angrerett og refusjon",
        paragraphs: [
          "Forbrukere i Norge og EØS har 14 dagers angrerett ved fjernsalg. For digital Classroom-tilgang kan angreretten falle bort når leveringen starter, hvis du på forhånd uttrykkelig har samtykket og erkjent at angreretten da går tapt.",
          "Kassen ber om dette samtykket før betaling. Detaljene står på refusjonssiden.",
        ],
      },
      {
        heading: "Ansvar",
        paragraphs: [
          "Tjenesten er et studiehjelpemiddel. Så langt loven tillater det, er vi ikke ansvarlige for prøveresultat, tapt studietid eller indirekte tap.",
          "Ingenting i disse vilkårene begrenser rettigheter du har som forbruker etter norsk rett.",
        ],
      },
      {
        heading: "Endringer og kontakt",
        paragraphs: [
          "Vi kan oppdatere vilkårene. Datoen øverst viser gjeldende versjon. Fortsatt bruk etter en oppdatering betyr at du godtar de nye vilkårene, med mindre loven krever en annen fremgangsmåte.",
          "Spørsmål om vilkårene kan sendes via kontaktsiden.",
        ],
      },
      {
        heading: "Lovvalg",
        paragraphs: [
          "Vilkårene følger norsk rett. Forbrukertvister kan bringes inn for Forbrukertilsynet / Forbrukerklageutvalget der disse har kompetanse, eller for de alminnelige domstolene.",
        ],
      },
    ],
  },
};

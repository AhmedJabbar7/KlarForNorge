import type { LegalDocument } from "./types";

const UPDATED = "21 December 2026";
const UPDATED_NO = "21. desember 2026";

export const privacyByLocale: Record<"no" | "en", LegalDocument> = {
  en: {
    title: "Privacy Policy",
    description:
      "How KlarForNorge collects, uses, and protects personal data.",
    updatedLabel: "Last updated",
    updated: UPDATED,
    intro:
      "This policy explains how KlarForNorge processes personal data when you visit the site, create an account, or buy Classroom access. It is written for users in Norway and the EEA.",
    sections: [
      {
        heading: "Who is responsible",
        paragraphs: [
          "The data controller is the operator of the KlarForNorge service. A registered company name, organisation number, and postal address will be published on this page before public launch.",
          "Until a dedicated support inbox is published, use the contact page for privacy requests. If a support email is listed there, you can also write to that address.",
        ],
      },
      {
        heading: "What we collect",
        paragraphs: [
          "Account data: name, email address, password hash (stored by our authentication provider), preferred language, selected exam, and optional exam date.",
          "Learning data: topic progress, practice scores, and mock-exam attempts, including answers you submit.",
          "Payment data: plan, access period, Stripe customer ID, and checkout session ID. Card numbers are entered on Stripe’s checkout page. We do not store full card details.",
          "Technical data: session cookies needed to keep you signed in, and a language preference used to show Norwegian or English.",
        ],
      },
      {
        heading: "Why we use the data",
        paragraphs: [
          "We use account and learning data to provide the service, save your progress, and unlock paid Classroom access. Legal basis: performance of a contract.",
          "We use payment data to take payment, grant access, prevent duplicate charges, and handle billing questions. Legal basis: performance of a contract and legal obligations for bookkeeping.",
          "We use technical data to keep the site secure and remember your language. Legal basis: legitimate interest in operating a secure bilingual service, and contract where the cookie is needed to provide a feature you asked for.",
          "We do not sell personal data, and we do not use it for third-party advertising.",
        ],
      },
      {
        heading: "Who we share it with",
        paragraphs: [
          "Supabase provides authentication and the database. The project is hosted in Stockholm (eu-north-1). Supabase acts as a processor for account and learning data.",
          "Stripe processes payments and the customer billing portal. Stripe may act as a processor for payment handling and as an independent controller for fraud prevention and legal duties. See Stripe’s privacy notice.",
          "We may disclose data if the law requires it, or to protect the service against abuse.",
        ],
      },
      {
        heading: "International transfers",
        paragraphs: [
          "We aim to keep account and learning data in the EEA through the Stockholm database region. Stripe may process payment data outside the EEA. Where that happens, transfers rely on recognised safeguards such as the EU Standard Contractual Clauses or an adequacy decision.",
        ],
      },
      {
        heading: "How long we keep data",
        paragraphs: [
          "Account and learning data are kept while your account exists. You can ask us to delete the account.",
          "Payment and entitlement records are kept as long as needed for access control, refunds, and bookkeeping rules.",
          "Auth session cookies last for the signed-in session and are refreshed while you use the site.",
        ],
      },
      {
        heading: "Your rights",
        paragraphs: [
          "You can ask for access, correction, deletion, restriction, or a copy of your data. You can also object to processing based on legitimate interest.",
          "You can lodge a complaint with Datatilsynet, the Norwegian Data Protection Authority.",
          "Providing an email address and password is required to create an account. Payment details are required to buy Classroom access. Without them we cannot provide those features.",
        ],
      },
      {
        heading: "Cookies",
        paragraphs: [
          "We use cookies and similar storage that are needed for sign-in and language. We do not currently use analytics or advertising cookies. See the cookie policy for details.",
        ],
      },
      {
        heading: "Children",
        paragraphs: [
          "KlarForNorge is meant for people preparing for adult exams. It is not directed at children under 16. If you believe a child has created an account, contact us and we will delete it.",
        ],
      },
    ],
  },
  no: {
    title: "Personvernerklæring",
    description:
      "Slik samler KlarForNorge inn, bruker og beskytter personopplysninger.",
    updatedLabel: "Sist oppdatert",
    updated: UPDATED_NO,
    intro:
      "Denne erklæringen forklarer hvordan KlarForNorge behandler personopplysninger når du besøker nettstedet, oppretter en konto eller kjøper tilgang til Classroom. Den gjelder brukere i Norge og EØS.",
    sections: [
      {
        heading: "Hvem som er ansvarlig",
        paragraphs: [
          "Behandlingsansvarlig er den som driver tjenesten KlarForNorge. Registrert foretaksnavn, organisasjonsnummer og postadresse publiseres på denne siden før offentlig lansering.",
          "Inntil en egen support-innboks er publisert, bruker du kontaktsiden for personvernhenvendelser. Hvis en support-e-post står der, kan du også skrive til den adressen.",
        ],
      },
      {
        heading: "Hva vi samler inn",
        paragraphs: [
          "Kontodata: navn, e-postadresse, passordhash (lagret hos autentiseringsleverandøren), foretrukket språk, valgt prøve og eventuell prøvedato.",
          "Læringsdata: fremgang på temaer, øvingsresultater og forsøk på mock-prøver, inkludert svar du sender inn.",
          "Betalingsdata: plan, tilgangsperiode, Stripe-kunde-ID og checkout-økt-ID. Kortnummer tastes inn på Stripes betalingsside. Vi lagrer ikke fullstendige kortopplysninger.",
          "Tekniske data: øktinformasjonskapsler som holder deg innlogget, og et språkvalg som viser norsk eller engelsk.",
        ],
      },
      {
        heading: "Hvorfor vi bruker opplysningene",
        paragraphs: [
          "Vi bruker konto- og læringsdata for å levere tjenesten, lagre fremgangen din og låse opp betalt Classroom-tilgang. Rettslig grunnlag: avtale.",
          "Vi bruker betalingsdata for å ta betalt, gi tilgang, hindre dobbeltbelastning og håndtere betalingsspørsmål. Rettslig grunnlag: avtale og rettslige plikter om bokføring.",
          "Vi bruker tekniske data for å holde nettstedet sikkert og huske språket ditt. Rettslig grunnlag: berettiget interesse i å drive en sikker tospråklig tjeneste, og avtale når informasjonskapselen trengs for en funksjon du har bedt om.",
          "Vi selger ikke personopplysninger, og vi bruker dem ikke til tredjepartsannonsering.",
        ],
      },
      {
        heading: "Hvem vi deler med",
        paragraphs: [
          "Supabase leverer innlogging og database. Prosjektet er hostet i Stockholm (eu-north-1). Supabase er databehandler for konto- og læringsdata.",
          "Stripe behandler betalinger og kundeportalen. Stripe kan være databehandler for betaling og selvstendig behandlingsansvarlig for svindelkontroll og lovpålagte plikter. Se Stripes personvernerklæring.",
          "Vi kan utlevere opplysninger hvis loven krever det, eller for å beskytte tjenesten mot misbruk.",
        ],
      },
      {
        heading: "Overføring ut av EØS",
        paragraphs: [
          "Vi tar sikte på å lagre konto- og læringsdata i EØS gjennom databaseregionen i Stockholm. Stripe kan behandle betalingsdata utenfor EØS. Da skjer overføringen med anerkjente garantier, for eksempel EUs standard personvernbestemmelser eller en adekvansbeslutning.",
        ],
      },
      {
        heading: "Hvor lenge vi lagrer",
        paragraphs: [
          "Konto- og læringsdata lagres så lenge kontoen finnes. Du kan be oss slette kontoen.",
          "Betalings- og tilgangsregistreringer lagres så lenge det trengs for tilgangsstyring, refusjon og bokføringsregler.",
          "Innloggingskapsler varer i den innloggede økten og fornyes mens du bruker nettstedet.",
        ],
      },
      {
        heading: "Dine rettigheter",
        paragraphs: [
          "Du kan be om innsyn, retting, sletting, begrensning eller en kopi av opplysningene dine. Du kan også protestere mot behandling som bygger på berettiget interesse.",
          "Du kan klage til Datatilsynet.",
          "E-postadresse og passord er nødvendig for å opprette konto. Betalingsopplysninger er nødvendig for å kjøpe Classroom-tilgang. Uten dette kan vi ikke levere de funksjonene.",
        ],
      },
      {
        heading: "Informasjonskapsler",
        paragraphs: [
          "Vi bruker informasjonskapsler og lignende lagring som trengs for innlogging og språk. Vi bruker foreløpig ikke analyse- eller annonsekapsler. Se retningslinjene for informasjonskapsler.",
        ],
      },
      {
        heading: "Barn",
        paragraphs: [
          "KlarForNorge er laget for personer som øver til prøver for voksne. Tjenesten er ikke rettet mot barn under 16 år. Hvis du tror et barn har opprettet en konto, kontakt oss, så sletter vi den.",
        ],
      },
    ],
  },
};

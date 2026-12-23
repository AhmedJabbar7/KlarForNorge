import type { LegalDocument } from "./types";

export const refundsByLocale: Record<"no" | "en", LegalDocument> = {
  en: {
    title: "Refunds and withdrawal",
    description:
      "How cancellation, withdrawal, and refunds work for KlarForNorge purchases.",
    updatedLabel: "Last updated",
    updated: "21 December 2026",
    intro:
      "This page explains the 14-day right of withdrawal, when it can end for digital Classroom access, and how to ask for a refund.",
    sections: [
      {
        heading: "One-time plans",
        paragraphs: [
          "Classroom access is sold as a one-time payment. Plans do not renew, so there is no subscription to cancel.",
          "When the access period ends, Classroom locks again. You can buy a new plan if you still need practice time.",
        ],
      },
      {
        heading: "14-day right of withdrawal",
        paragraphs: [
          "If you are a consumer, you normally have 14 days to withdraw from a distance purchase, counted from the day the contract was made.",
          "To withdraw, send a clear message through the contact page before the 14 days end. Include the email on the account and the approximate purchase time.",
        ],
      },
      {
        heading: "Digital access and early start",
        paragraphs: [
          "Classroom is digital content delivered online. Under the Norwegian Cancellation Act, the right of withdrawal can end once delivery has started, if all of these are true: you had to pay, you expressly agreed that delivery could start before the 14 days ended, you acknowledged that the withdrawal right would then be lost, and we confirmed the purchase.",
          "Checkout asks for that consent before you pay. After payment, Classroom unlocks. If you gave consent, you cannot withdraw merely because you started using the paid content.",
          "If consent was not collected, the 14-day right remains available even if you opened Classroom.",
        ],
      },
      {
        heading: "When we still refund",
        paragraphs: [
          "We refund if you withdraw in time and the digital-content exception does not apply.",
          "We refund if a technical fault on our side prevented access for a substantial part of the paid period and we could not restore it.",
          "We refund duplicate charges for the same checkout.",
          "Statutory consumer rights still apply if the service is not as described.",
        ],
      },
      {
        heading: "How refunds are paid",
        paragraphs: [
          "Approved refunds go back to the original payment method through Stripe. We aim to start the refund within 14 days after we accept the request.",
          "When a refund is completed, paid Classroom access for that purchase ends.",
        ],
      },
    ],
  },
  no: {
    title: "Refusjon og angrerett",
    description:
      "Slik fungerer avbestilling, angrerett og refusjon for kjøp hos KlarForNorge.",
    updatedLabel: "Sist oppdatert",
    updated: "21. desember 2026",
    intro:
      "Denne siden forklarer 14 dagers angrerett, når den kan falle bort for digital Classroom-tilgang, og hvordan du ber om refusjon.",
    sections: [
      {
        heading: "Engangsplaner",
        paragraphs: [
          "Classroom-tilgang selges som engangsbetaling. Planene fornyes ikke, så det finnes ikke et abonnement å si opp.",
          "Når tilgangsperioden er over, låses Classroom igjen. Du kan kjøpe en ny plan hvis du fortsatt trenger øvingstid.",
        ],
      },
      {
        heading: "14 dagers angrerett",
        paragraphs: [
          "Er du forbruker, har du vanligvis 14 dager på å gå fra et fjernkjøp, regnet fra dagen avtalen ble inngått.",
          "For å bruke angreretten sender du en tydelig melding via kontaktsiden før de 14 dagene er ute. Oppgi e-posten på kontoen og omtrentlig kjøpstidspunkt.",
        ],
      },
      {
        heading: "Digital tilgang og tidlig oppstart",
        paragraphs: [
          "Classroom er digitalt innhold som leveres på nett. Etter angrerettloven kan angreretten falle bort når leveringen har startet, hvis alt dette stemmer: du måtte betale, du samtykket uttrykkelig til at levering kunne starte før de 14 dagene var ute, du erkjente at angreretten da går tapt, og vi bekreftet kjøpet.",
          "Kassen ber om dette samtykket før du betaler. Etter betaling låses Classroom opp. Hvis du ga samtykke, kan du ikke gå fra kjøpet bare fordi du har begynt å bruke det betalte innholdet.",
          "Hvis samtykke ikke ble hentet inn, gjelder angreretten i 14 dager selv om du har åpnet Classroom.",
        ],
      },
      {
        heading: "Når vi likevel refunderer",
        paragraphs: [
          "Vi refunderer hvis du bruker angreretten i tide og unntaket for digitalt innhold ikke gjelder.",
          "Vi refunderer hvis en teknisk feil hos oss hindret tilgang i en vesentlig del av den betalte perioden, og vi ikke klarte å gjenopprette den.",
          "Vi refunderer dobbeltbelastning for samme kasseøkt.",
          "Lovbestemte forbrukerrettigheter gjelder fortsatt hvis tjenesten ikke er som beskrevet.",
        ],
      },
      {
        heading: "Hvordan refusjon utbetales",
        paragraphs: [
          "Godkjente refusjoner går tilbake til den opprinnelige betalingsmåten via Stripe. Vi tar sikte på å starte refusjonen innen 14 dager etter at vi har godtatt kravet.",
          "Når refusjonen er gjennomført, slutter betalt Classroom-tilgang for det kjøpet.",
        ],
      },
    ],
  },
};

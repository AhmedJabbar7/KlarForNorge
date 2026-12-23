import type { Metadata } from "next";
import { setRequestLocale } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import { getSupportEmail } from "@/lib/support";

type Props = {
  params: Promise<{ locale: string }>;
};

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { locale } = await params;
  const isEn = locale === "en";
  return {
    title: isEn ? "Contact · KlarForNorge" : "Kontakt · KlarForNorge",
    description: isEn
      ? "How to reach KlarForNorge about accounts, billing, privacy, and refunds."
      : "Slik når du KlarForNorge om konto, betaling, personvern og refusjon.",
    alternates: {
      canonical: `/${locale}/contact`,
      languages: { no: "/no/contact", en: "/en/contact" },
    },
  };
}

export default async function ContactPage({ params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);
  const isEn = locale === "en";
  const supportEmail = getSupportEmail();

  return (
    <article className="mx-auto w-full max-w-3xl px-4 py-12 sm:px-6">
      <h1 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
        {isEn ? "Contact" : "Kontakt"}
      </h1>
      <p className="mt-3 text-lg font-semibold text-[var(--ink-muted)]">
        {isEn
          ? "Use the channel that matches your question. We do not offer a public contact form yet."
          : "Bruk kanalen som passer spørsmålet ditt. Vi har ikke et offentlig kontaktskjema ennå."}
      </p>

      <div className="mt-10 space-y-4">
        <section className="card border-b-4">
          <h2 className="text-xl font-extrabold text-[var(--ink)]">
            {isEn ? "Account and password" : "Konto og passord"}
          </h2>
          <p className="mt-2 font-semibold text-[var(--ink-muted)]">
            {isEn
              ? "Reset a forgotten password from the login page. You can also sign in and open Classroom or billing."
              : "Tilbakestill glemt passord fra innloggingssiden. Du kan også logge inn og åpne Classroom eller betaling."}
          </p>
          <Link
            href="/forgot-password"
            className="mt-4 inline-block font-extrabold text-[var(--blue)] hover:underline"
          >
            {isEn ? "Forgot password" : "Glemt passord"}
          </Link>
        </section>

        <section className="card border-b-4">
          <h2 className="text-xl font-extrabold text-[var(--ink)]">
            {isEn ? "Billing" : "Betaling"}
          </h2>
          <p className="mt-2 font-semibold text-[var(--ink-muted)]">
            {isEn
              ? "After a purchase, open billing to see your access date or the Stripe customer portal."
              : "Etter kjøp kan du åpne betalingssiden for å se sluttdato eller Stripes kundeportal."}
          </p>
          <Link
            href="/billing"
            className="mt-4 inline-block font-extrabold text-[var(--blue)] hover:underline"
          >
            {isEn ? "Open billing" : "Åpne betaling"}
          </Link>
        </section>

        <section className="card border-b-4">
          <h2 className="text-xl font-extrabold text-[var(--ink)]">
            {isEn ? "Privacy, refunds, and other requests" : "Personvern, refusjon og andre spørsmål"}
          </h2>
          {supportEmail ? (
            <p className="mt-2 font-semibold text-[var(--ink-muted)]">
              {isEn ? "Write to " : "Skriv til "}
              <a
                href={`mailto:${supportEmail}`}
                className="font-extrabold text-[var(--blue)] hover:underline"
              >
                {supportEmail}
              </a>
              {isEn
                ? ". Include the email on your account if you have one."
                : ". Oppgi e-posten på kontoen hvis du har en."}
            </p>
          ) : (
            <p className="mt-2 font-semibold text-[var(--ink-muted)]">
              {isEn
                ? "A public support email will be published here before launch. Until then, privacy and refund requests cannot be sent through a dedicated inbox on this site."
                : "En offentlig support-e-post publiseres her før lansering. Inntil da kan personvern- og refusjonskrav ikke sendes til en egen innboks på dette nettstedet."}
            </p>
          )}
          <p className="mt-3 font-semibold text-[var(--ink-muted)]">
            {isEn ? "Read the " : "Les "}
            <Link href="/privacy" className="font-extrabold text-[var(--blue)] hover:underline">
              {isEn ? "privacy policy" : "personvernerklæringen"}
            </Link>
            {isEn ? " and " : " og "}
            <Link href="/refunds" className="font-extrabold text-[var(--blue)] hover:underline">
              {isEn ? "refund rules" : "refusjonsreglene"}
            </Link>
            .
          </p>
        </section>
      </div>
    </article>
  );
}

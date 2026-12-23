import type { LegalDocument } from "@/content/legal";

export function LegalDocumentView({ document }: { document: LegalDocument }) {
  return (
    <article className="mx-auto w-full max-w-3xl px-4 py-12 sm:px-6">
      <h1 className="text-3xl font-extrabold tracking-tight text-[var(--blue)] sm:text-4xl">
        {document.title}
      </h1>
      <p className="mt-2 text-sm font-bold text-[var(--ink-muted)]">
        {document.updatedLabel}: {document.updated}
      </p>
      <p className="mt-6 text-lg font-semibold leading-relaxed text-[var(--ink)]">
        {document.intro}
      </p>
      <div className="mt-10 space-y-8">
        {document.sections.map((section) => (
          <section key={section.heading}>
            <h2 className="text-xl font-extrabold text-[var(--ink)]">
              {section.heading}
            </h2>
            <div className="mt-3 space-y-3">
              {section.paragraphs.map((paragraph) => (
                <p
                  key={paragraph}
                  className="font-semibold leading-relaxed text-[var(--ink-muted)]"
                >
                  {paragraph}
                </p>
              ))}
            </div>
          </section>
        ))}
      </div>
    </article>
  );
}

# KlarForNorge

Practice app for Norway’s **Social Studies** (samfunnskunnskapsprøven) and **Citizenship** (statsborgerprøven) exams.

## Phase 1 — Landing page

Nordic-minimal, Duolingo-inspired landing with:

- Bilingual UI (`/no`, `/en`) via `next-intl`
- Cute Viking mascot (SVG + concept art in `docs/brand/`)
- Interactive 4-question free mini quiz as the main CTA hook
- Exam info, features, how-it-works, signup placeholder

### Run locally

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) (redirects to `/no`).

### Stack

- Next.js (App Router) + TypeScript
- Tailwind CSS v4
- next-intl

### Useful paths

| Path | Purpose |
| --- | --- |
| `src/app/[locale]/page.tsx` | Landing page |
| `messages/no.json` / `messages/en.json` | Copy + quiz questions |
| `src/components/VikingMascot.tsx` | Mascot SVG |
| `docs/brand/` | Brand palette + mascot concepts |
| `Planning docs/PRODUCT_BRIEF.md` | Product brief |
| `docs/spec/` | Machine-readable specs |

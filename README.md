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
- Supabase (Postgres + Auth) — see [supabase/README.md](supabase/README.md)

### Database (Supabase)

1. Create a project in **eu-north-1 (Stockholm)**.
2. Copy `.env.example` → `.env.local` and fill API keys (+ Stripe for payments).
3. Apply `supabase/migrations/0001_init.sql`, `0002_rls.sql`, `0003_grants.sql`, then `0004_entitlements_checkout_unique.sql`.
4. Seed content: `npm run db:seed`
5. Create a user in Authentication, then promote: `update profiles set role = 'admin' where id = '…';`
6. Log in on the site with that **email + password**.

Payments (Stripe): see [docs/STRIPE_PAYWALL.md](docs/STRIPE_PAYWALL.md).  
Goal checklist: [docs/GOAL_MONETIZABLE_BETA.md](docs/GOAL_MONETIZABLE_BETA.md) — run `npm run setup:stripe`.

Full Supabase steps: [supabase/README.md](supabase/README.md) and [docs/SUPABASE_ENV_SETUP.md](docs/SUPABASE_ENV_SETUP.md).

### Useful paths

| Path | Purpose |
| --- | --- |
| `src/app/[locale]/page.tsx` | Landing page |
| `messages/no.json` / `messages/en.json` | Copy + quiz questions |
| `src/components/VikingMascot.tsx` | Cute viking mascot avatar |
| `src/lib/supabase/` | Browser / server / admin Supabase clients |
| `supabase/migrations/` | Postgres schema + RLS |
| `scripts/db/seed-content.ts` | Upsert `content/*.json` into Supabase |
| `docs/brand/` | Brand palette + mascot concepts |
| `Planning docs/PRODUCT_BRIEF.md` | Product brief |
| `docs/spec/` | Machine-readable specs |

# KlarForNorge — Product Brief (v1)

## 1) Purpose & Target Users
- **Purpose**: Help immigrants pass Norway’s Social Studies and Citizenship tests quickly and confidently via exam‑aligned practice, mock exams, and clear explanations in Norwegian and English.
- **Primary users**: Immigrants preparing for Social Studies and Citizenship tests (first‑time takers and re‑takers).
- **Success criteria (6–9 months)**: 500–1,000 paying users; MRR 100–200k NOK; free→paid ≥12–20%; ≥3 sessions/week; ≥80% self‑reported pass rate.

## 2) MVP Scope
- **Exams**: Social Studies, Citizenship (only).
- **UI languages**: Norwegian (Bokmål) and English; seamless language switch.
- **Freemium**: 1 demo mock exam with 15 questions. Paywall unlocks full question bank, all mocks, explanations, and study plan.
- **Must‑have features**:
  - Auth, onboarding, exam selector.
  - Diagnostic quiz → personalized study plan.
  - Question bank with explanations and cited sources.
  - 3 full mock exams per test (6 total): timed + review modes.
  - Readiness score, progress tracking, bookmarks/favorites.
  - Payments: monthly + 3‑month bundle; self‑serve cancel/renew; receipts.
  - Basic CMS to manage questions/lessons/tags/difficulty; content analytics.
  - SEO pages (NO/EN): Home, Exam Guides, Sample Questions, FAQ, Pricing.
- **Out of scope (MVP)**: Norskprøven; institutional features (schools/NGOs); native apps; live tutoring; teacher dashboards; invoicing; essay/oral evaluation tools.

## 3) Content
- **Syllabus mapping**: Align items and lessons with official exam objectives/categories.
- **Launch targets**: ~400–600 vetted questions total; 6 mocks (3 per exam); 30–50 micro‑lessons.
- **Process**: Writer → reviewer → bilingual proof → item analysis (post‑launch) → revise/retire.
- **Citations**: Each explanation links to authoritative sources (NO/EN) where applicable.
- **Style & tone**: Clear, simple, exam‑focused; avoid jargon; concise examples.

## 4) User Flows
- **Flow A (Free user)**: Landing → signup → diagnostic → study plan → demo mock → paywall → checkout.
- **Flow B (Subscriber)**: Dashboard → mock exam → review wrong answers → targeted lessons/quiz → next mock → readiness improves.
- **Edge cases**: Password reset, language switch at any time, cancel/refund policy page, email verification.

## 5) Pricing
- **Monthly**: Recommended NOK 199 (confirm).
- **3‑month bundle**: Recommended NOK 549 (499–599 range; confirm).
- **Trial policy**: Free demos only (no credit card required). Refunds per standard consumer policy.

## 6) Non‑Functional Requirements
- **Mobile‑first**; responsive UI; PWA acceptable.
- **Accessibility**: WCAG 2.1 AA basics (contrast, keyboard nav, labels, focus states).
- **Performance**: Core Web Vitals — LCP < 2.5s, INP < 200ms, CLS < 0.1 on mid‑range mobile.
- **Reliability**: ≥99.5% uptime target; basic error tracking and logging.

## 7) Analytics & KPIs
- **Events**: page_view, sign_up, language_change, start_diagnostic, finish_diagnostic, start_mock, finish_mock, view_explanation, add_bookmark, checkout_start, purchase, cancel_subscription.
- **KPIs**: Free→paid conversion, sessions/week, mocks/user, readiness progression, refund rate, MRR, churn, NPS.

## 8) SEO
- **Priority keywords (NO/EN)**: "statsborgerprøven", "samfunnskunnskap prøve", "citizenship test Norway", "social studies test Norway", "practice test".
- **Pages**: Home, Exam Guides (Social Studies, Citizenship), Sample Questions, Pricing, FAQ, Contact/Support, Privacy/Terms.
- **On‑page**: Localized titles/meta, schema (FAQ/HowTo), internal links, fast mobile performance.

## 9) Brand
- **Name**: KlarForNorge.
- **Domain**: TBD.
- **Voice**: Friendly, clear, practical, encouraging; avoid slang.
- **Visuals**: Simple, high‑contrast, mobile‑friendly; trust signals (testimonials post‑beta).

## 10) Tech Preferences (recommended)
- **Frontend**: Next.js (App Router) + TypeScript; Tailwind CSS; i18n via next‑intl or next‑i18next.
- **Backend**: Next.js API routes or lightweight Node service.
- **Database**: Postgres (e.g., Supabase) with row‑level security for user data.
- **Auth**: NextAuth or Supabase Auth; email/password + magic link.
- **Payments**: Stripe (subscriptions + one‑time bundles); Stripe Customer Portal.
- **CMS**: In‑app admin for questions/lessons; optionally Sanity later.
- **Hosting/CI**: Vercel (frontend/API); Supabase (DB/storage); GitHub Actions optional.
- **Analytics**: Plausible or GA4; error tracking via Sentry.
- **Email**: Resend (transactional), simple onboarding sequence.

## 11) Timeline (8 weeks, lean)
- **W1 — Foundations**: Syllabus mapping; content templates; wireframes; NO/EN copy baseline.
- **W2 — Platform skeleton**: Auth, onboarding, CMS scaffolding, question model, i18n toggle.
- **W3–W4 — Core content**: ≥250 questions; 2 mocks/exam; explanations with sources; progress + readiness.
- **W5 — Monetization & SEO**: Freemium gating; pricing; Stripe; receipts; NO/EN SEO pages; analytics events.
- **W6 — Polish & QA**: Mobile UX, accessibility, performance; finalize 3rd mock/exam; bug fixes.
- **W7 — Beta (50–100 users)**: Observe activation, free→paid, weak items; add 100–200 questions; refine explanations.
- **W8 — Launch**: Public release; email onboarding; simple referral; pricing/positioning tweaks if needed.

## 12) Risks & Mitigations
- **Policy changes**: Track official updates; versioned content; rapid update workflow.
- **Content quality**: Expert review, item analysis; retire low‑performing items.
- **Churn after passing**: Promote 3‑month bundles; maintain value via more mocks/explanations.
- **SEO competition**: Content hubs in NO/EN; sample questions; fast site; internal linking.

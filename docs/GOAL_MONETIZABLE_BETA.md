# Goal: Monetizable freemium beta

Objective: Stripe Checkout for the three plans, webhook → entitlements, Customer Portal / expiry path, server `is_paid` classroom gate, password reset, Pricing CTAs, docs + checklist.

## Evidence status

| Requirement | Code | Live proof |
| --- | --- | --- |
| (1) Checkout + webhook entitlements | Done | `npm run test:checkout` creates real `cs_test_…` for all 3 plans; `npm run test:webhook` grants via signed `checkout.session.completed`. **One hosted Checkout payment with `stripe listen` still recommended** |
| (2) Portal / expiry | Done (`/billing` + portal API) | Expiry copy in UI; portal needs a paid customer |
| (3) Server `is_paid` gate | Done | `test:entitlement` + `test:webhook` |
| (4) Password reset | Done | Needs Auth redirect URL + email once |
| (5) Pricing → checkout | Done | Checkout API proven with secret key |
| (6) Docs + checklist | Done | `verify:paywall` exit 0 |

### Verified 2026-09-16

```text
0004 unique index: OK
verify:paywall: ALL GREEN (incl. Stripe env)
test:checkout: days_10 / days_30 / exam_package → cs_test_… sessions
test:webhook: all 3 plans → entitlement + is_paid; 0004 blocks duplicates
```

### Final manual step (hosted payment)

1. Terminal A: `stripe listen --forward-to localhost:3000/api/stripe/webhook`  
   → put the printed `whsec_…` into `.env.local` as `STRIPE_WEBHOOK_SECRET` (restart `npm run dev` after).
2. Terminal B: `npm run dev`
3. Log in as a **non-admin** user → Pricing → pay with `4242 4242 4242 4242`
4. Confirm `entitlements` row + `/classroom` unlocked


## Commands

```bash
npm run setup:stripe
npm run verify:paywall
npm run test:plans
```

## Blockers

1. Add to `.env.local`:
   - `NEXT_PUBLIC_APP_URL=http://localhost:3000`
   - `STRIPE_SECRET_KEY`
   - `STRIPE_WEBHOOK_SECRET`
2. `stripe login` then `stripe listen --forward-to localhost:3000/api/stripe/webhook`
3. Run SQL `0004_entitlements_checkout_unique.sql` if not applied
4. Complete checklist in `docs/STRIPE_PAYWALL.md`

Do **not** mark this goal complete until a real test Checkout creates an `entitlements` row and classroom unlocks for that user.

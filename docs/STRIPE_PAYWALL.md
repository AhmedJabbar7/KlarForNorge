# Monetizable beta — Stripe + paywall

## Env vars

Copy [`.env.example`](../.env.example) → `.env.local`:

| Variable | Purpose |
| --- | --- |
| `NEXT_PUBLIC_SUPABASE_URL` | Supabase project URL |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Browser / SSR auth |
| `SUPABASE_SERVICE_ROLE_KEY` | Webhook entitlement writes |
| `NEXT_PUBLIC_APP_URL` | `http://localhost:3000` locally; production origin in deploy |
| `STRIPE_SECRET_KEY` | Stripe secret (`sk_test_…` for test mode) |
| `STRIPE_WEBHOOK_SECRET` | From Stripe CLI or Dashboard webhook endpoint |

## Stripe setup

1. Create a [Stripe](https://dashboard.stripe.com) account (test mode).
2. Copy **Secret key** into `.env.local`.
3. Local webhooks:

```bash
stripe listen --forward-to localhost:3000/api/stripe/webhook
```

Copy the `whsec_…` into `STRIPE_WEBHOOK_SECRET`.

4. Dashboard → **Settings → Billing → Customer portal**: enable at least invoice history / payment methods (one-time plans do not auto-renew).

5. Production: add endpoint `https://YOUR_DOMAIN/api/stripe/webhook` for `checkout.session.completed`.

## Supabase Auth URLs

Authentication → URL Configuration:

- Site URL: `http://localhost:3000` (or production)
- Redirect URLs include:
  - `http://localhost:3000/auth/callback`
  - `http://localhost:3000/*/auth/callback` is not needed — callback is unlocalized at `/auth/callback`
  - `http://localhost:3000/**` if you use wildcard patterns in newer dashboards

Password reset uses:  
`/auth/callback?next=/{locale}/reset-password`

Checkout also requires the buyer to confirm immediate Classroom delivery, which is stored on the Stripe session as `immediate_access_consent=true`.

## SQL (if not applied)

Run `supabase/migrations/0004_entitlements_checkout_unique.sql` so duplicate webhook deliveries don’t double-grant.

## Test checklist

| # | Step | Expected |
| --- | --- | --- |
| 1 | Logged-out user opens `/no/classroom` | Redirect to login |
| 2 | Logged-in free user (no entitlement, not admin) opens classroom | Paywall (not classroom content) |
| 3 | Admin user (`profiles.role = admin`) opens classroom | Full access |
| 4 | Pricing CTA while logged out | Redirect to login, then can checkout after login |
| 5 | Pricing CTA while logged in → Stripe test card `4242…` | Success page; webhook inserts `entitlements` row |
| 6 | After payment, classroom | Unlocked until `access_until` |
| 7 | “Manage billing” on success or `/billing` | Stripe Customer Portal (if customer exists); page shows `access_until` |
| 8 | Forgot password → email link → new password | Can sign in with new password |
| 9 | Offline plan math | `npm run test:plans` passes |

## Plans

| Plan id | Price (NOK) | Access |
| --- | --- | --- |
| `days_10` | 269 | 10 days from purchase |
| `days_30` | 389 | 30 days from purchase |
| `exam_package` | 499 | Through selected exam date (≤100 days out) |

## Offline / CI checks

```bash
npm run test:plans
npm run test:entitlement
npm run test:webhook
npx tsx scripts/ensure-0004.ts
npm run verify:paywall
npm run setup:stripe
```

| Script | What it proves |
| --- | --- |
| `test:entitlement` | Temp free user: unpaid → grant → paid → revoke |
| `test:webhook` | Signed `checkout.session.completed` for all three plans → `access_until` + `is_paid` |
| `test:checkout` | Real Stripe Checkout sessions for all three plans (test mode; sessions expired after) |
| `ensure-0004` | Unique checkout session index present (prints SQL if not) |
| `verify:paywall` | Files + admin `is_paid` + 0004 + Stripe env. Exit `0` = ready for hosted test payment |

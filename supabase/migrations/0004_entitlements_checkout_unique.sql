-- Idempotent Stripe checkout grants
create unique index if not exists entitlements_checkout_session_uidx
  on public.entitlements (stripe_checkout_session_id)
  where stripe_checkout_session_id is not null;

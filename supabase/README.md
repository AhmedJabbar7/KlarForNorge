# Supabase setup (KlarForNorge)

Postgres + Auth for users, entitlements, progress, and exam content.

## 1. Create a project

1. Open [Supabase Dashboard](https://supabase.com/dashboard) → **New project**.
2. Region: **eu-north-1 (Stockholm)**.
3. Save the database password somewhere safe.

## 2. Apply migrations

### Option A — SQL Editor (fastest)

1. Dashboard → **SQL** → New query.
2. Paste and run [`migrations/0001_init.sql`](migrations/0001_init.sql).
3. Paste and run [`migrations/0002_rls.sql`](migrations/0002_rls.sql).

### Option B — Supabase CLI

```bash
npx supabase login
npx supabase link --project-ref YOUR_PROJECT_REF
npx supabase db push
```

## 3. Environment variables

Copy [`.env.example`](../.env.example) to `.env.local` and fill from **Project Settings → API**:

| Variable | Where |
| --- | --- |
| `NEXT_PUBLIC_SUPABASE_URL` | Project URL |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | `anon` `public` key |
| `SUPABASE_SERVICE_ROLE_KEY` | `service_role` key (server / seed only) |

Never commit `.env.local` or expose the service role key to the browser.

## 4. Seed content

Compile questions (optional if JSON is already up to date), then upsert into Postgres:

```bash
npm run build:questions   # optional
npm run db:seed
```

Expects ~13 topics, ~1300 questions, 8 mocks. The script fails if a mock references a missing question id.

## 5. Promote an admin

1. Dashboard → **Authentication** → create a user (email/password).
2. SQL Editor:

```sql
update public.profiles
set role = 'admin'
where id = '<auth-user-uuid>';
```

Admins pass `is_paid()` without an entitlement row.

## 6. Smoke checks

```sql
select count(*) from public.topics;      -- 13
select count(*) from public.questions;   -- ~1300
select count(*) from public.mocks;       -- 8

select public.is_paid('<user-uuid>');    -- true for admin

-- As anon (use Table Editor or API): published questions readable;
-- entitlements not readable without auth.
```

## Auth notes

- Enable **Email** provider under Authentication → Providers.
- Profile rows are created by trigger `on_auth_user_created` when a user signs up.
- Classroom auth wiring (`AuthForm` → Supabase) is a follow-up; this folder only defines the database and clients.

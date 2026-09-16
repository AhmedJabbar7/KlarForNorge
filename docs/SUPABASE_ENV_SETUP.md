# Supabase keys — 2-minute setup

You only need to paste **2 keys** into `.env.local`. The project URL is already filled in.

## Step 1 — Open the keys page

1. Go to [supabase.com/dashboard](https://supabase.com/dashboard)
2. Open project **KlarForNorge**
3. Left sidebar: **Settings** (gear) → **API Keys**
4. Click tab: **Legacy anon, service_role API keys**

## Step 2 — Copy key #1 (anon)

- Find **anon** **public**
- Click **Copy**
- Open `.env.local` in your project folder
- Replace `PASTE_ANON_KEY_HERE` with what you copied (one long string starting with `eyJ`)

## Step 3 — Copy key #2 (service_role)

- Find **service_role** **secret**
- Click **Reveal**, then **Copy**
- Replace `PASTE_SERVICE_ROLE_KEY_HERE` in `.env.local`
- **Never** share this key or commit `.env.local`

## Important: Project URL must be exact

The URL hostname must match your Supabase project. A typo causes `TypeError: fetch failed`.

1. Supabase → **Settings** → **API Keys**
2. At the top, copy **Project URL** (e.g. `https://abcdefgh.supabase.co`)
3. Paste over the whole `NEXT_PUBLIC_SUPABASE_URL=` line in `.env.local`
4. Save (`Ctrl+S`)

The ref in the URL must be the same project where you copied the anon/service keys.

## Step 4 — Seed the database

In PowerShell, in the project folder:

```powershell
npm run db:seed
```

Success looks like:

```
Done. topics=13 questions=1300 mocks=8
```

## What each line means

| Line in `.env.local` | Plain English |
| --- | --- |
| `NEXT_PUBLIC_SUPABASE_URL` | Where your database lives (already set) |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Safe key for the website in the browser |
| `SUPABASE_SERVICE_ROLE_KEY` | Secret key for seed script only (server) |

## If Legacy tab is missing

Use **Publishable** key → `NEXT_PUBLIC_SUPABASE_ANON_KEY`  
Use **Secret** key (eye icon) → `SUPABASE_SERVICE_ROLE_KEY`

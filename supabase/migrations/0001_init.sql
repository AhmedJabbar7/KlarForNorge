-- KlarForNorge schema v1
-- Content IDs are text (match content/*.json). User-owned rows use uuid.

-- ---------------------------------------------------------------------------
-- Helpers
-- ---------------------------------------------------------------------------

create extension if not exists "pgcrypto";

create or replace function public.set_updated_at()
returns trigger
language plpgsql
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

-- ---------------------------------------------------------------------------
-- profiles (1:1 with auth.users)
-- ---------------------------------------------------------------------------

create table public.profiles (
  id uuid primary key references auth.users (id) on delete cascade,
  display_name text,
  locale text not null default 'no'
    check (locale in ('no', 'en')),
  role text not null default 'user'
    check (role in ('user', 'admin')),
  exam_id text not null default 'social-studies'
    check (exam_id in ('social-studies', 'citizenship')),
  exam_date date,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create trigger profiles_set_updated_at
  before update on public.profiles
  for each row execute function public.set_updated_at();

-- Non-admins cannot change their own role (even if an update policy allows the row)
create or replace function public.protect_profile_role()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if new.role is distinct from old.role then
    -- auth.uid() is null for SQL editor / service_role — allow those paths
    if auth.uid() is not null and not exists (
      select 1 from public.profiles p
      where p.id = auth.uid() and p.role = 'admin'
    ) then
      raise exception 'Only admins can change profile role';
    end if;
  end if;
  return new;
end;
$$;

create trigger profiles_protect_role
  before update on public.profiles
  for each row execute function public.protect_profile_role();

create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  insert into public.profiles (id, display_name, locale)
  values (
    new.id,
    coalesce(new.raw_user_meta_data ->> 'display_name', new.raw_user_meta_data ->> 'name'),
    coalesce(new.raw_user_meta_data ->> 'locale', 'no')
  );
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ---------------------------------------------------------------------------
-- entitlements (time-limited access)
-- ---------------------------------------------------------------------------

create table public.entitlements (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles (id) on delete cascade,
  plan text not null
    check (plan in ('days_10', 'days_30', 'exam_package', 'comp')),
  stripe_customer_id text,
  stripe_checkout_session_id text,
  starts_at timestamptz not null default now(),
  access_until timestamptz not null,
  created_at timestamptz not null default now(),
  constraint entitlements_access_after_start check (access_until > starts_at)
);

create index entitlements_user_access_idx
  on public.entitlements (user_id, access_until desc);

create index entitlements_stripe_customer_idx
  on public.entitlements (stripe_customer_id)
  where stripe_customer_id is not null;

-- Paid = admin role OR any entitlement still valid
create or replace function public.is_paid(uid uuid)
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select
    exists (
      select 1 from public.profiles p
      where p.id = uid and p.role = 'admin'
    )
    or exists (
      select 1 from public.entitlements e
      where e.user_id = uid and e.access_until > now()
    );
$$;

grant execute on function public.is_paid(uuid) to anon, authenticated;

-- ---------------------------------------------------------------------------
-- topics
-- ---------------------------------------------------------------------------

create table public.topics (
  id text primary key,
  category_id text not null,
  title jsonb not null,
  summary jsonb not null,
  body_markdown jsonb not null,
  official_url text not null default '',
  sources jsonb not null default '[]'::jsonb,
  last_verified date,
  status text not null default 'published'
    check (status in ('draft', 'published')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create trigger topics_set_updated_at
  before update on public.topics
  for each row execute function public.set_updated_at();

create index topics_category_idx on public.topics (category_id);
create index topics_status_idx on public.topics (status);

-- ---------------------------------------------------------------------------
-- questions
-- ---------------------------------------------------------------------------

create table public.questions (
  id text primary key,
  topic_id text not null references public.topics (id) on delete restrict,
  stem jsonb not null,
  options jsonb not null,
  correct_option_id text not null,
  explanation jsonb not null,
  status text not null default 'published'
    check (status in ('draft', 'published', 'retired')),
  updated_at timestamptz not null default now(),
  created_at timestamptz not null default now()
);

create trigger questions_set_updated_at
  before update on public.questions
  for each row execute function public.set_updated_at();

create index questions_topic_idx on public.questions (topic_id);
create index questions_status_idx on public.questions (status);

-- ---------------------------------------------------------------------------
-- mocks
-- ---------------------------------------------------------------------------

create table public.mocks (
  id text primary key,
  exam text not null
    check (exam in ('social-studies', 'citizenship')),
  title jsonb not null,
  is_demo boolean not null default false,
  duration_minutes integer not null check (duration_minutes > 0),
  passing_score integer not null check (passing_score >= 0 and passing_score <= 100),
  question_ids text[] not null,
  status text not null default 'published'
    check (status in ('draft', 'published')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint mocks_question_ids_nonempty check (cardinality(question_ids) > 0)
);

create trigger mocks_set_updated_at
  before update on public.mocks
  for each row execute function public.set_updated_at();

create index mocks_exam_idx on public.mocks (exam);
create index mocks_demo_idx on public.mocks (is_demo) where is_demo = true;
create index mocks_status_idx on public.mocks (status);

-- ---------------------------------------------------------------------------
-- progress
-- ---------------------------------------------------------------------------

create table public.topic_progress (
  user_id uuid not null references public.profiles (id) on delete cascade,
  topic_id text not null references public.topics (id) on delete cascade,
  status text not null default 'not_started'
    check (status in ('not_started', 'in_progress', 'done')),
  updated_at timestamptz not null default now(),
  primary key (user_id, topic_id)
);

create trigger topic_progress_set_updated_at
  before update on public.topic_progress
  for each row execute function public.set_updated_at();

create table public.practice_stats (
  user_id uuid not null references public.profiles (id) on delete cascade,
  topic_id text not null references public.topics (id) on delete cascade,
  answered integer not null default 0 check (answered >= 0),
  correct integer not null default 0 check (correct >= 0),
  updated_at timestamptz not null default now(),
  primary key (user_id, topic_id),
  constraint practice_stats_correct_lte_answered check (correct <= answered)
);

create trigger practice_stats_set_updated_at
  before update on public.practice_stats
  for each row execute function public.set_updated_at();

create table public.mock_attempts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles (id) on delete cascade,
  mock_id text not null references public.mocks (id) on delete cascade,
  score integer not null check (score >= 0 and score <= 100),
  correct_count integer not null check (correct_count >= 0),
  total_questions integer not null check (total_questions > 0),
  answers jsonb not null default '{}'::jsonb,
  completed_at timestamptz not null default now()
);

create index mock_attempts_user_completed_idx
  on public.mock_attempts (user_id, completed_at desc);

create index mock_attempts_mock_idx on public.mock_attempts (mock_id);

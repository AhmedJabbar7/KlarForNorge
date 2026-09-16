-- KlarForNorge RLS policies
-- Content: anon + authenticated can read published; admin can write all.
-- Profiles: own row select/update (role protected).
-- Entitlements: own select only; writes via service role.
-- Progress: own CRUD only.

-- ---------------------------------------------------------------------------
-- Helpers
-- ---------------------------------------------------------------------------

create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select exists (
    select 1 from public.profiles p
    where p.id = auth.uid() and p.role = 'admin'
  );
$$;

grant execute on function public.is_admin() to anon, authenticated;

-- ---------------------------------------------------------------------------
-- Enable RLS
-- ---------------------------------------------------------------------------

alter table public.profiles enable row level security;
alter table public.entitlements enable row level security;
alter table public.topics enable row level security;
alter table public.questions enable row level security;
alter table public.mocks enable row level security;
alter table public.topic_progress enable row level security;
alter table public.practice_stats enable row level security;
alter table public.mock_attempts enable row level security;

-- ---------------------------------------------------------------------------
-- profiles
-- ---------------------------------------------------------------------------

create policy "profiles_select_own"
  on public.profiles for select
  to authenticated
  using (id = auth.uid() or public.is_admin());

create policy "profiles_update_own"
  on public.profiles for update
  to authenticated
  using (id = auth.uid())
  with check (id = auth.uid());

-- Admins can update any profile (including role promotion)
create policy "profiles_admin_update"
  on public.profiles for update
  to authenticated
  using (public.is_admin())
  with check (public.is_admin());

-- ---------------------------------------------------------------------------
-- entitlements (no client inserts/updates/deletes)
-- ---------------------------------------------------------------------------

create policy "entitlements_select_own"
  on public.entitlements for select
  to authenticated
  using (user_id = auth.uid() or public.is_admin());

-- ---------------------------------------------------------------------------
-- topics
-- ---------------------------------------------------------------------------

create policy "topics_select_published"
  on public.topics for select
  to anon, authenticated
  using (status = 'published' or public.is_admin());

create policy "topics_admin_insert"
  on public.topics for insert
  to authenticated
  with check (public.is_admin());

create policy "topics_admin_update"
  on public.topics for update
  to authenticated
  using (public.is_admin())
  with check (public.is_admin());

create policy "topics_admin_delete"
  on public.topics for delete
  to authenticated
  using (public.is_admin());

-- ---------------------------------------------------------------------------
-- questions
-- ---------------------------------------------------------------------------

create policy "questions_select_published"
  on public.questions for select
  to anon, authenticated
  using (status = 'published' or public.is_admin());

create policy "questions_admin_insert"
  on public.questions for insert
  to authenticated
  with check (public.is_admin());

create policy "questions_admin_update"
  on public.questions for update
  to authenticated
  using (public.is_admin())
  with check (public.is_admin());

create policy "questions_admin_delete"
  on public.questions for delete
  to authenticated
  using (public.is_admin());

-- ---------------------------------------------------------------------------
-- mocks
-- ---------------------------------------------------------------------------

create policy "mocks_select_published"
  on public.mocks for select
  to anon, authenticated
  using (status = 'published' or public.is_admin());

create policy "mocks_admin_insert"
  on public.mocks for insert
  to authenticated
  with check (public.is_admin());

create policy "mocks_admin_update"
  on public.mocks for update
  to authenticated
  using (public.is_admin())
  with check (public.is_admin());

create policy "mocks_admin_delete"
  on public.mocks for delete
  to authenticated
  using (public.is_admin());

-- ---------------------------------------------------------------------------
-- topic_progress
-- ---------------------------------------------------------------------------

create policy "topic_progress_select_own"
  on public.topic_progress for select
  to authenticated
  using (user_id = auth.uid() or public.is_admin());

create policy "topic_progress_insert_own"
  on public.topic_progress for insert
  to authenticated
  with check (user_id = auth.uid());

create policy "topic_progress_update_own"
  on public.topic_progress for update
  to authenticated
  using (user_id = auth.uid())
  with check (user_id = auth.uid());

create policy "topic_progress_delete_own"
  on public.topic_progress for delete
  to authenticated
  using (user_id = auth.uid());

-- ---------------------------------------------------------------------------
-- practice_stats
-- ---------------------------------------------------------------------------

create policy "practice_stats_select_own"
  on public.practice_stats for select
  to authenticated
  using (user_id = auth.uid() or public.is_admin());

create policy "practice_stats_insert_own"
  on public.practice_stats for insert
  to authenticated
  with check (user_id = auth.uid());

create policy "practice_stats_update_own"
  on public.practice_stats for update
  to authenticated
  using (user_id = auth.uid())
  with check (user_id = auth.uid());

create policy "practice_stats_delete_own"
  on public.practice_stats for delete
  to authenticated
  using (user_id = auth.uid());

-- ---------------------------------------------------------------------------
-- mock_attempts
-- ---------------------------------------------------------------------------

create policy "mock_attempts_select_own"
  on public.mock_attempts for select
  to authenticated
  using (user_id = auth.uid() or public.is_admin());

create policy "mock_attempts_insert_own"
  on public.mock_attempts for insert
  to authenticated
  with check (user_id = auth.uid());

create policy "mock_attempts_update_own"
  on public.mock_attempts for update
  to authenticated
  using (user_id = auth.uid())
  with check (user_id = auth.uid());

create policy "mock_attempts_delete_own"
  on public.mock_attempts for delete
  to authenticated
  using (user_id = auth.uid());

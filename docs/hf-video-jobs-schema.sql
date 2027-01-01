-- Proposed schema for the Hugging Face video adapter.
-- Review and apply only as a Supabase migration after the adapter is implemented.
-- This file is documentation, not an applied production migration.

create table if not exists public.video_generation_jobs (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  provider text not null default 'huggingface-zerogpu',
  provider_job_id text,
  status text not null default 'queued'
    check (status in ('queued', 'running', 'completed', 'failed')),
  prompt text not null,
  video_id uuid references public.videos(id) on delete set null,
  storage_path text,
  error_code text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  completed_at timestamptz,
  constraint video_generation_jobs_completed_has_video
    check (status <> 'completed' or storage_path is not null)
);

create unique index if not exists video_generation_jobs_provider_job_uidx
  on public.video_generation_jobs (provider, provider_job_id)
  where provider_job_id is not null;

create index if not exists video_generation_jobs_owner_created_idx
  on public.video_generation_jobs (user_id, created_at desc);

alter table public.video_generation_jobs enable row level security;

-- Only the Edge Function's service-role client may read or mutate job rows.
-- Browser clients must use authenticated Edge Function routes that verify ownership.
revoke all on table public.video_generation_jobs from anon, authenticated;
grant all on table public.video_generation_jobs to service_role;

comment on table public.video_generation_jobs is
  'Private server-managed job records. Never expose provider job IDs directly to browser clients.';

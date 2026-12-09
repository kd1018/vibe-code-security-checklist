-- Fixture: deliberately flawed migrations for static RLS checks.
create table public.profiles (id uuid primary key, name text);
alter table public.profiles enable row level security;
create policy "own profile" on public.profiles for select to authenticated using (auth.uid() = id);

create table public.invoices (id uuid primary key, owner uuid, total numeric);
-- invoices: RLS never enabled

create table public.notes (id uuid primary key, owner uuid, body text);
alter table public.notes enable row level security;
create policy "anyone writes" on public.notes for all to anon using (true) with check (true);

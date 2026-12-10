-- The reader's bazaar account id (SSO claim arith_user_id, since 2026-12-10).
-- A Google account on Arithland may have no mobile number, so the id is the
-- primary key for a reader; phone stays as a fallback and is kept up to date.
alter table users add column if not exists arith_user_id bigint unique;
alter table users drop constraint if exists users_identity_check;
alter table users add constraint users_identity_check
  check (email is not null or phone is not null or arith_user_id is not null);

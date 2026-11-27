-- The reader's Arithland ID (bazaar username), shown with their photo and
-- name in the account row of the catalog and every book page.
alter table users add column if not exists username text;

\pset format unaligned
\pset tuples_only on
select data from book_settings s where book_id='23515b47-d774-4326-8f19-2f66425418a0';
\echo ===
select filename,byte_size,storage_path from assets where book_id='23515b47-d774-4326-8f19-2f66425418a0' and deleted_at is null;

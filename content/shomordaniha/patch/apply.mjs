// node apply.mjs PATCH.json ASSET_DIR [ASSET_DIR ...] [--apply]      (inside the container mbooks_api, from /app; see RUNBOOK.md)
// Without --apply it only says what it would do. With it, everything happens in one transaction: either all of it or nothing.
// Safe to repeat: what is already done is left alone. Every changed block gets a copy in block_history first, as the studio does.
import { randomUUID } from 'node:crypto'; import { copyFileSync, mkdirSync, readFileSync, readdirSync, statSync, unlinkSync } from 'node:fs'; import { extname, join, resolve } from 'node:path'; import { pathToFileURL } from 'node:url';
const args = process.argv.slice(2), go = args.includes('--apply'), [file, ...dirs] = args.filter((a) => a !== '--apply'), P = JSON.parse(readFileSync(file, 'utf8'));
const { pool } = await import(pathToFileURL(resolve(process.env.MBOOKS_DIST || 'dist', 'db/pool.js'))); const c = await pool.connect(), copied = [];
const count = (s, t) => s.split(t).length - 1, TYPE = { '.svg': 'image/svg+xml', '.jpg': 'image/jpeg' };
// jsonb does not keep the order of keys
const canon = (v) => JSON.stringify(v, (k, x) => (x && typeof x === 'object' && !Array.isArray(x) ? Object.fromEntries(Object.entries(x).sort(([a], [b]) => (a < b ? -1 : 1))) : x));
let code = 0;
try {
  await c.query('begin'); if (!go) await c.query('set transaction read only');
  const book = (await c.query('select id, created_by from books where slug = $1 and deleted_at is null', [P.slug])).rows[0]; if (!book) throw new Error('no book ' + P.slug);
  const rows = (await c.query('select id, fields from blocks where book_id = $1 and deleted_at is null' + (go ? ' for update' : ''), [book.id])).rows, B = new Map(rows.map((r) => [r.id, r.fields])), changed = new Set(), wrong = []; let done = 0;
  const get = (id) => { const f = B.get(id); if (!f) wrong.push(`block ${id} does not exist`); return f; };
  for (const e of P.replace) { const f = get(e.id); if (!f) continue; const s = String(f[e.field] ?? ''), n = count(s, e.old);
    if (n === e.times && !(e.new.includes(e.old) && count(s, e.new))) { f[e.field] = s.split(e.old).join(e.new); changed.add(e.id); } else if (!n && count(s, e.new) >= e.times || n && e.new.includes(e.old) && count(s, e.new) === e.times) done++; else wrong.push(`block ${e.id}, ${e.field}: the old text occurs ${n} times: ${e.old}`); }
  for (const e of P.set) { const f = get(e.id); if (!f) continue; if (f[e.field] === e.value) done++; else { f[e.field] = e.value; changed.add(e.id); } }
  const have = new Set((await c.query('select filename from assets where book_id = $1 and deleted_at is null', [book.id])).rows.map((r) => r.filename));
  const files = dirs.flatMap((d) => readdirSync(d).filter((f) => TYPE[extname(f)]).map((f) => join(d, f))), fresh = files.filter((f) => !have.has(f.split('/').pop()));
  const st = (await c.query('select data from book_settings where book_id = $1', [book.id])).rows[0].data, keys = Object.keys(P.settings).filter((k) => canon(st[k]) !== canon(P.settings[k]));
  for (const k of keys) if (Array.isArray(st[k]) && st[k].length) wrong.push(`the book already has a ${k} of its own with ${st[k].length} entries`);
  console.log(`${changed.size} blocks to change, ${done} items already in place, ${fresh.length} of ${files.length} pictures to add, settings to set: ${keys.join(', ') || 'none'}`);
  if (wrong.length) throw new Error('nothing was changed:\n  ' + wrong.join('\n  '));
  if (go) {
    for (const id of changed) {
      await c.query('insert into block_history (book_id, block_id, section, type, "order", fields, voice, style, version, changed_by) select book_id, id, section, type, "order", fields, voice, style, version, $2 from blocks where book_id = $1 and id = $3', [book.id, book.created_by, id]);
      await c.query('update blocks set fields = $1, version = version + 1, updated_by = $2, updated_at = now() where book_id = $3 and id = $4', [JSON.stringify(B.get(id)), book.created_by, book.id, id]); }
    const dir = join(process.env.MBOOKS_DATA_DIR ?? '/data/mbooks', 'books', book.id, 'assets'); mkdirSync(dir, { recursive: true });
    for (const f of fresh) { const id = randomUUID(), to = join(dir, id + extname(f)); copyFileSync(f, to); copied.push(to);
      await c.query('insert into assets (id, book_id, filename, content_type, byte_size, storage_path, uploaded_by) values ($1, $2, $3, $4, $5, $6, $7)', [id, book.id, f.split('/').pop(), TYPE[extname(f)], statSync(f).size, to, book.created_by]); }
    if (keys.length) await c.query('update book_settings set data = data || $1::jsonb, version = version + 1 where book_id = $2', [JSON.stringify(Object.fromEntries(keys.map((k) => [k, P.settings[k]]))), book.id]);
    await c.query('commit'); console.log('done; now publish the book'); } else { await c.query('rollback'); console.log('dry run: nothing was changed'); }
} catch (e) { await c.query('rollback').catch(() => {}); for (const f of copied) try { unlinkSync(f); } catch {} console.error(e.message); code = 1; }
c.release(); await pool.end(); process.exit(code);

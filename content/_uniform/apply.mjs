// node apply.mjs PATCH.json PICTURE_DIR [PICTURE_DIR ...] [--apply]      (inside the container mbooks_api, from /app; see RUNBOOK.md)
// Without --apply it only says what it would do. With it, everything happens in one transaction: either all of it or nothing.
// Safe to repeat: what is already done is left alone. Every changed block gets a copy in block_history first, as the studio does.
// PATCH = {slug,
//   replace:  [{id, field, old, new, times}],          the text `old`, found exactly `times` times, becomes `new`
//   set:      [{id, field, value, was}],               `was` (null: absent or empty) is the value the patch was written for; anything else there stops the patch
//   insert:   [{after, id, type, fields}],             a new block directly behind the block `after`, in the same section
//   pictures: [file name, ...],                        taken from the picture folders, only these
//   settings: {key: value}}                            a list that the book already has is never overwritten
import { randomUUID } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync, unlinkSync } from 'node:fs';
import { extname, join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2), go = args.includes('--apply'), [file, ...dirs] = args.filter((a) => a !== '--apply');
const P = { replace: [], set: [], insert: [], pictures: [], settings: {}, ...JSON.parse(readFileSync(file, 'utf8')) };
const { pool } = await import(pathToFileURL(resolve(process.env.MBOOKS_DIST || 'dist', 'db/pool.js')));
const c = await pool.connect(), copied = [];
const TYPE = { '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png' };
const count = (s, t) => s.split(t).length - 1, empty = (v) => v === undefined || v === null || v === '';
// jsonb does not keep the order of keys
const canon = (v) => JSON.stringify(v, (k, x) => (x && typeof x === 'object' && !Array.isArray(x) ? Object.fromEntries(Object.entries(x).sort(([a], [b]) => (a < b ? -1 : 1))) : x));
let code = 0;
try {
  await c.query('begin');
  if (!go) await c.query('set transaction read only');
  const book = (await c.query('select id, created_by from books where slug = $1 and deleted_at is null', [P.slug])).rows[0];
  if (!book) throw new Error('no book ' + P.slug);
  // deleted blocks too: their ids are taken
  const rows = (await c.query('select id, section, type, "order", fields, deleted_at from blocks where book_id = $1' + (go ? ' for update' : ''), [book.id])).rows;
  const all = new Map(rows.map((r) => [r.id, { ...r, order: Number(r.order) }])), changed = new Set(), moved = new Set(), fresh = [], wrong = [];
  let done = 0;
  const live = (id) => { const b = all.get(id); return b && !b.deleted_at ? b : null; };
  const get = (id) => { const b = live(id); if (!b) wrong.push(`block ${id} does not exist`); return b?.fields; };

  for (const e of P.replace) {
    const f = get(e.id); if (!f) continue;
    const s = String(f[e.field] ?? ''), n = count(s, e.old), m = e.new ? count(s, e.new) : 0;
    if (n === e.times && !(e.new && e.new.includes(e.old) && m)) { f[e.field] = s.split(e.old).join(e.new); changed.add(e.id); }
    else if (!n && (!e.new || m >= e.times) || n && e.new.includes(e.old) && m === e.times) done++;
    else wrong.push(`block ${e.id}, ${e.field}: the old text occurs ${n} times: ${e.old}`);
  }
  for (const e of P.set) {
    const f = get(e.id); if (!f) continue;
    if (canon(f[e.field]) === canon(e.value)) done++;
    else if ('was' in e && !(empty(e.was) ? empty(f[e.field]) : canon(f[e.field]) === canon(e.was))) wrong.push(`block ${e.id}, ${e.field}: expected ${JSON.stringify(e.was)}, found ${JSON.stringify(f[e.field])}`);
    else { f[e.field] = e.value; changed.add(e.id); }
  }
  for (const e of P.insert) {
    const old = all.get(e.id), at = live(e.after);
    if (old) { if (!old.deleted_at && old.type === e.type && canon(old.fields) === canon(e.fields)) done++; else wrong.push(`the id ${e.id} is taken by another block`); continue; }
    if (!at) { wrong.push(`block ${e.after} does not exist, ${e.id} cannot follow it`); continue; }
    const sec = [...all.values()].filter((b) => b.section === at.section && !b.deleted_at).sort((a, b) => a.order - b.order), i = sec.indexOf(at), next = sec[i + 1];
    let order = next ? Math.floor((at.order + next.order) / 2) : at.order + 10;
    if (order <= at.order) { // no room between the two: the rest of the section moves on by 10
      for (const b of sec.slice(i + 1)) { b.order += 10; if (!b.isNew) moved.add(b.id); }
      order = at.order + 5;
    }
    const b = { id: e.id, section: at.section, type: e.type, order, fields: e.fields, isNew: true };
    all.set(e.id, b); fresh.push(b);
  }
  const have = new Set((await c.query('select filename from assets where book_id = $1 and deleted_at is null', [book.id])).rows.map((r) => r.filename));
  const add = P.pictures.filter((f) => !have.has(f)).map((f) => { const p = dirs.map((d) => join(d, f)).find(existsSync); if (!p || !TYPE[extname(f)]) wrong.push('no picture ' + f); return p; });
  const st = (await c.query('select data from book_settings where book_id = $1', [book.id])).rows[0].data;
  const keys = Object.keys(P.settings).filter((k) => canon(st[k]) !== canon(P.settings[k]));
  for (const k of keys) if (Array.isArray(st[k]) && st[k].length) wrong.push(`the book already has a ${k} of its own with ${st[k].length} entries`);
  console.log(`${P.slug}: ${changed.size} blocks to change, ${fresh.length} to insert, ${moved.size} to renumber, ${done} items already in place, ${add.length} of ${P.pictures.length} pictures to add, settings to set: ${keys.join(', ') || 'none'}`);
  if (wrong.length) throw new Error('nothing was changed:\n  ' + wrong.join('\n  '));
  if (go) {
    for (const id of new Set([...changed, ...moved])) {
      const b = all.get(id);
      await c.query('insert into block_history (book_id, block_id, section, type, "order", fields, voice, style, version, changed_by) select book_id, id, section, type, "order", fields, voice, style, version, $2 from blocks where book_id = $1 and id = $3', [book.id, book.created_by, id]);
      await c.query('update blocks set fields = $1, "order" = $5, version = version + 1, updated_by = $2, updated_at = now() where book_id = $3 and id = $4', [JSON.stringify(b.fields), book.created_by, book.id, id, b.order]);
    }
    for (const b of fresh) await c.query('insert into blocks (book_id, id, section, type, "order", fields, updated_by) values ($1, $2, $3, $4, $5, $6, $7)', [book.id, b.id, b.section, b.type, b.order, JSON.stringify(b.fields), book.created_by]);
    const dir = join(process.env.MBOOKS_DATA_DIR ?? '/data/mbooks', 'books', book.id, 'assets'); mkdirSync(dir, { recursive: true });
    for (const f of add) {
      const id = randomUUID(), to = join(dir, id + extname(f)); copyFileSync(f, to); copied.push(to);
      await c.query('insert into assets (id, book_id, filename, content_type, byte_size, storage_path, uploaded_by) values ($1, $2, $3, $4, $5, $6, $7)', [id, book.id, f.split('/').pop(), TYPE[extname(f)], statSync(f).size, to, book.created_by]);
    }
    if (keys.length) await c.query('update book_settings set data = data || $1::jsonb, version = version + 1 where book_id = $2', [JSON.stringify(Object.fromEntries(keys.map((k) => [k, P.settings[k]]))), book.id]);
    await c.query('commit'); console.log('done; now publish the book');
  } else { await c.query('rollback'); console.log('dry run: nothing was changed'); }
} catch (e) {
  await c.query('rollback').catch(() => {});
  for (const f of copied) try { unlinkSync(f); } catch {}
  console.error(e.message); code = 1;
}
c.release(); await pool.end(); process.exit(code);

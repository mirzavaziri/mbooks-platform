// local preview only: answers the renderer's queries from a studio export folder (EXPORT env)
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
const D = process.env.EXPORT;
const rd = (d) => readdirSync(join(D, d)).map((f) => JSON.parse(readFileSync(join(D, d, f), 'utf8')));
const settings = JSON.parse(readFileSync(join(D, 'settings', 'book.json'), 'utf8'));
const assets = [];
for (const d of ['assets', 'covers', 'fonts']) for (const f of readdirSync(join(D, d))) assets.push({ id: d + '/' + f, filename: f });
// fonts: settings name the asset base name; resolveAsset(local:<base>) finds them by filename
export const pool = {
  async query(sql, params) {
    if (/from books/.test(sql)) return { rows: [{ id: 'b', slug: process.env.SLUG, type: process.env.TYPE || 'textbook-en', title: settings.title }] };
    if (/from book_settings/.test(sql)) return { rows: [{ data: settings }] };
    if (/from sections/.test(sql)) return { rows: rd('sections').sort((a, b) => a.order - b.order) };
    if (/from blocks/.test(sql)) return { rows: rd('blocks').sort((a, b) => a.order - b.order) };
    if (/from assets where book_id/.test(sql)) return { rows: assets };
    if (/from assets where id/.test(sql)) return { rows: assets.filter((a) => a.id === params[0]) };
    throw new Error('unexpected query ' + sql);
  },
  async end() {},
};
export async function withClient(fn) { return fn(pool); }

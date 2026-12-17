// node preview.mjs EXPORT_DIR OUT.html : renders an export folder with the platform's own renderer, without a database.
import fs from 'fs'; import path from 'path';
process.env.DATABASE_URL ||= 'postgres://nobody@127.0.0.1:1/none';
const api = process.env.API_DIST || '/root/mbooks-platform/api/dist/'; // API_DIST: another build of the renderer (with / at the end)
const { pool } = await import(api + 'db/pool.js');
const [dir, out] = process.argv.slice(2);
const read = (d) => fs.readdirSync(path.join(dir, d)).map((f) => ({ id: f.slice(0, -5), ...JSON.parse(fs.readFileSync(path.join(dir, d, f), 'utf8')) })).sort((a, b) => a.order - b.order);
// pictures, fonts and cover that post_export.py put beside the blocks (none without it): shown from where they are
const pics = ['figures', 'fonts', 'covers'].flatMap((d) => (fs.existsSync(path.join(dir, d)) ? fs.readdirSync(path.join(dir, d)).map((f) => path.resolve(dir, d, f)) : []));
const uid = (i) => '00000000-0000-4000-8000-' + String(i).padStart(12, '0');
pool.query = async (q) => ({ rows:
  /from books/.test(q) ? [{ id: 'x', slug: 'x', type: 'textbook-en', title: 'x' }] :
  /from book_settings/.test(q) ? [{ data: JSON.parse(fs.readFileSync(path.join(dir, 'settings/book.json'), 'utf8')) }] :
  /from assets where book_id/.test(q) ? pics.map((f, i) => ({ id: uid(i), filename: path.basename(f) })) :
  /from sections/.test(q) ? read('sections') : /from blocks/.test(q) ? read('blocks') : [] });
const { renderBookToHtml } = await import(api + 'publish/render.js');
const r = await renderBookToHtml('x'); 
pics.forEach((f, i) => { r.html = r.html.replaceAll('/_blob/' + uid(i), 'file://' + f); });
fs.writeFileSync(out, r.html);
const refs = r.warnings.filter((w) => /reference/.test(w));
console.log('warnings:', r.warnings.length ? r.warnings : 'none', '\npage', r.html.length, 'chars');
process.exit(r.warnings.length ? 1 : 0);

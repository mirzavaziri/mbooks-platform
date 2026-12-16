import { renderBookToHtml } from './dist/publish/render.js';
import { writeFileSync } from 'node:fs';
const r = await renderBookToHtml('b');
const html = r.html.split('/_blob/').join('file://' + process.env.EXPORT + '/');
writeFileSync(process.argv[2], html);
console.log('warnings', r.warnings.length, r.warnings.slice(0, 5), 'bytes', html.length);

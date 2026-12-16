// node test-ch1.cjs PAGE.html : plays the six labs of chapter 1 and compares what they say with the numbers of the book.
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => {
  const br = await chromium.launch({ executablePath: exe }), pg = await br.newPage(); await pg.goto('file://' + process.argv[2]); let bad = 0;
  const L = (id) => pg.locator('#lab-' + id), msg = (id) => L(id).locator('[data-k=msg]').textContent();
  const set = async (id, k, v) => { const i = L(id).locator(`[data-k=${k}]`); await i.fill(v); await i.dispatchEvent('change'); };
  const ok = (n, c, x) => { if (!c) bad++; console.log(c ? 'ok   ' : 'WRONG', n, x || ''); };
  let m = await msg('c1-01-025'); ok('coins', /^15 equilateral/.test(m) && !/one-coloured: 0/.test(m), m);
  await set('c1-01-025', 'rows', '3'); ok('coins, 3 rows', /^5 equi/.test(await msg('c1-01-025')));
  const g = L('c1-01-025').locator('g[data-i="0"]'), b0 = await g.textContent(); await g.locator('circle').click(); ok('a coin turns over', b0 !== await g.textContent());
  for (const how of ['rec', 'itr']) { await L('c1-02-026').locator('select').selectOption(how); await set('c1-02-026', 'n', '4'); for (let i = 0; i < 15; i++) await L('c1-02-026').locator('[data-k=next]').click(); m = await msg('c1-02-026'); ok('hanoi ' + how, /Move 15 of 15/.test(m) && /All the rings/.test(m), await L('c1-02-026').locator('[data-k=list]').textContent()); }
  for (let i = 0; i < 7; i++) await L('c1-02-043').locator('[data-k=next]').click(); m = await L('c1-02-043').locator('[data-k=list]').textContent(); ok('room', m.replace(/\s+/g, ' ') === '∅ 000 → 1 100 → 12 110 → 2 010 → 23 011 → 123 111 → 13 101 → 3 001', await msg('c1-02-043'));
  const jos = async (n, q) => { await set('c1-02-068', 'n', n); await set('c1-02-068', 'q', q); const b = L('c1-02-068').locator('[data-k=next]'); while (await b.isEnabled()) await b.click(); return msg('c1-02-068'); };
  m = await jos('13', '2'); ok('josephus 13', /number 11\./.test(m) && await L('c1-02-068').locator('[data-k=list]').textContent() === '2, 4, 6, 8, 10, 12, 1, 5, 9, 13, 7, 3', m); m = await jos('41', '3'); ok('josephus 41,3', /number 31\./.test(m), m);
  const bowls = async (s) => { await set('c1-03-021', 'in', s); await L('c1-03-021').locator('button').click(); await pg.waitForFunction(() => !/Searching/.test(document.querySelector('#lab-c1-03-021 [data-k=msg]').textContent)); return msg('c1-03-021'); };
  m = await bowls('1 7 0 5 2 6 0 1'); ok('bowls', /has 8 moves/.test(m), m); m = await bowls('1 2 3'); ok('bowls 1 2 3', /^Impossible/.test(m), m); m = await bowls('1 2 0 0 0'); ok('bowls 1 2 0 0 0', /^Impossible/.test(m)); m = await bowls('1 x'); ok('bowls, bad input', /Please enter/.test(m));
  for (const [n, t] of [['3', 5], ['4', 11], ['8', 171]]) { await set('c1-04-025', 'n', n); m = await msg('c1-04-025'); ok('tetris ' + n, m.includes(`= ${t} ways`) && m.includes(`= ${t}.`) && await L('c1-04-025').locator('[data-k=all] svg').count() === t, m); }
  await br.close(); process.exit(bad ? 1 : 0);
})();

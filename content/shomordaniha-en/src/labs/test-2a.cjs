// node test-2a.cjs PAGE.html : plays the lab of Section 2.3 (Khayyam's triangle) and compares it with the numbers of the book.
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => {
  const br = await chromium.launch({ executablePath: exe }), pg = await br.newPage(); await pg.goto('file://' + process.argv[2]); let bad = 0;
  const L = pg.locator('#lab-c2-03-015'), msg = () => L.locator('[data-k=msg]').textContent(), key = () => L.locator('[data-k=key]').textContent();
  const set = async (k, v) => { const i = L.locator(`[data-k=${k}]`); await i.fill(v); await i.dispatchEvent('change'); };
  const ok = (n, c, x) => { if (!c) bad++; console.log(c ? 'ok   ' : 'WRONG', n, x || ''); };
  const C = (n, k) => { let c = 1n; for (let i = 1n; i <= BigInt(k); i++) c = c * (BigInt(n) - i + 1n) / i; return c; };
  const cells = await L.locator('g[data-i]').evaluateAll((g) => g.map((x) => [x.dataset.i, x.textContent]));
  ok('eight rows, 36 cells, all binomial coefficients', cells.length === 36 && cells.every(([i, t]) => { const [n, k] = i.split(','); return C(n, k) === BigInt(t); }));
  await L.locator('g[data-i="6,3"]').click(); let m = await msg();
  ok('20 = 10 + 10', /20 = 10 \+ 10/.test(m), m); ok('two parents light up', (await L.locator('g.up').evaluateAll((g) => g.map((x) => x.dataset.i).join(' '))) === '5,2 5,3' && await L.locator('g.on').count() === 1);
  await L.locator('g[data-i="6,0"]').click(); ok('an end of a row', /ends of every row/.test(await msg()) && await L.locator('g.up').count() === 0);
  await L.locator('select').selectOption('mod'); await set('n', '16'); await set('m', '2'); m = await key(); ok('m = 2, 16 rows: 81 odd numbers', m.includes('55 of the 136'), m);
  for (const [n, q] of [[27, 3], [64, 2], [20, 12]]) { await set('n', '' + n); await set('m', '' + q); let z = 0; for (let a = 0; a < n; a++) for (let b = 0; b <= a; b++) if (C(a, b) % BigInt(q) === 0n) z++; m = await key(); ok(`${n} rows, m = ${q}`, m.includes(`${z} of the ${n * (n + 1) / 2}`), m); }
  await set('n', '64'); await L.locator('g[data-i="63,31"]').click({ timeout: 8000 }).catch((e) => console.log(String(e).slice(0, 900))); m = await msg(); ok('a number beyond 2^53', m.includes('' + C(63, 31)), m);
  await set('n', '99'); ok('limited to 64 rows', await L.locator('[data-k=n]').inputValue() === '64'); await set('n', ''); ok('empty box', await L.locator('g[data-i]').count() === 1);
  await br.close(); process.exit(bad ? 1 : 0);
})();

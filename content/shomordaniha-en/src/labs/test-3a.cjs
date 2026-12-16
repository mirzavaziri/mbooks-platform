// node test-3a.cjs PAGE.html : plays the labs of Sections 3.1 and 3.3 and compares them with counts made here. W=390 for phone width.
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => {
  const br = await chromium.launch({ executablePath: exe }), pg = await br.newPage({ viewport: { width: +(process.env.W || 900), height: 900 } }); let bad = 0;
  await pg.goto('file://' + process.argv[2]);
  const ok = (n, c, x) => { if (!c) bad++; console.log(c ? 'ok   ' : 'WRONG', n, x || ''); };
  const fits = async (L) => L.evaluate((l) => { const R = l.getBoundingClientRect(); return [...l.querySelectorAll('*')].every((e) => { const r = e.getBoundingClientRect(); return !r.width || (r.left >= R.left - 1 && r.right <= R.right + 1); }); });
  // text inside the picture: nothing outside the drawing, no two labels on top of each other
  const clear = async (L) => L.evaluate((l) => { const s = l.querySelector('svg[data-k]'), R = s.getBoundingClientRect(), t = [...s.querySelectorAll('text')].map((e) => e.getBoundingClientRect());
    return t.every((r, i) => r.left >= R.left - 1 && r.right <= R.right + 1 && r.bottom <= R.bottom + 1 && t.every((q, j) => j <= i || q.right <= r.left || r.right <= q.left || q.bottom <= r.top + 2 || r.bottom <= q.top + 2)); });
  // inclusion and exclusion
  const A = pg.locator('#lab-c3-01-020'), part = async (k) => A.locator(`[data-k=${k}]`).textContent();
  const set = async (k, v) => { const i = A.locator(`[data-k=${k}]`); await i.fill(String(v)); await i.dispatchEvent('change'); };
  const first = await part('msg'); ok('opens with 60; 2, 3, 5: 44 and 16', /: 44\./.test(first) && /: 16\./.test(first), first);
  for (const [N, a, b, c] of [[60, 2, 3, 5], [30, 2, 3, 5], [100, 4, 6, 10], [50, 7, 7, 7], [999, 1, 12, 18], [10, 11, 12, 13], [10000000, 2, 3, 5], [10000000, 9999991, 9999973, 9999971]]) {
    await set('n', N); await set('a', a); await set('b', b); await set('c', c);
    const r = { A: 0, B: 0, C: 0, AB: 0, AC: 0, BC: 0, ABC: 0, none: 0 };
    for (let x = 1; x <= N; x++) r[(x % a ? '' : 'A') + (x % b ? '' : 'B') + (x % c ? '' : 'C') || 'none']++;
    const g = await A.locator('[data-r]').evaluateAll((t) => Object.fromEntries(t.map((e) => [e.dataset.r, +e.textContent]))), U = N - r.none, t = await part('terms'), m = await part('msg');
    ok(`N=${N}; ${a}, ${b}, ${c}: union ${U}`, Object.keys(r).every((k) => r[k] === g[k]) && t.includes(`= ${U} ✓`) && t.trim().endsWith(`(so far ${U})`) && m.includes(`${U}.`) && m.includes(`${r.none}.`));
    ok('   fits, labels clear', await fits(A) && await clear(A)); }
  await set('n', ''); await set('a', '0'); ok('empty and zero', await A.locator('[data-k=n]').inputValue() === '1' && await A.locator('[data-k=a]').inputValue() === '1' && (await part('terms')).includes('✓'));
  // necklaces
  const K = pg.locator('#lab-c3-03-054'), kp = async (k) => K.locator(`[data-k=${k}]`).textContent();
  const count = (m, k) => { const o = {}; for (let x = 0; x < k ** m; x++) { const s = x.toString(k).padStart(m, '0'); let b = s; for (let i = 1; i < m; i++) { const t = s.slice(i) + s.slice(0, i); if (t < b) b = t; } o[b] = (o[b] || 0) + 1; } return o; };
  for (const [m, k] of [[6, 2], [3, 2], [4, 2], [5, 3], [6, 3], [7, 3], [8, 2], [10, 2], [12, 2], [9, 3], [12, 3]]) {
    const t0 = Date.now(); await K.locator('[data-k=m]').selectOption(String(m)); await K.locator('[data-k=k]').selectOption(String(k)); const dt = Date.now() - t0;
    const g = await K.locator('[data-w]').evaluateAll((s) => Object.fromEntries(s.map((e) => [e.dataset.w, +e.dataset.c]))), f = await kp('formula'), msg = await kp('msg');
    const n = m === 12 && k === 3 ? 44368 : Object.keys(count(m, k)).length, same = n > 400 ? Object.keys(g).length === 0 && /too many/.test(msg) : JSON.stringify(Object.entries(g).sort()) === JSON.stringify(Object.entries(count(m, k)).sort());
    ok(`m=${m}, k=${k}: ${n} necklaces (${dt} ms)`, msg.startsWith(`${n} different`) && f.includes(`= ${n} ✓`) && same && await fits(K)); }
  if (process.argv[3]) { await set('n', 60); await set('a', 2); await K.locator('[data-k=m]').selectOption('6'); await K.locator('[data-k=k]').selectOption('2'); await A.screenshot({ path: process.argv[3] + '/ie.png' }); await K.screenshot({ path: process.argv[3] + '/neck.png' }); }
  await br.close(); process.exit(bad ? 1 : 0);
})();

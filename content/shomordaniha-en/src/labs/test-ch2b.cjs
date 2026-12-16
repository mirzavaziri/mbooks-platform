// node test-ch2b.cjs PAGE.html [SHOTS_DIR] : plays the two labs of section 2.4 and compares what they say with the numbers of the book.
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => {
  const br = await chromium.launch({ executablePath: exe }), pg = await br.newPage({ viewport: { width: +(process.env.W || 900), height: 900 } }); await pg.goto('file://' + process.argv[2]); let bad = 0;
  const A = pg.locator('#lab-c2-04-054'), B = pg.locator('#lab-c2-04-089'), t = (L, k) => L.locator(`[data-k=${k}]`).textContent();
  const set = async (L, k, v) => { const i = L.locator(`[data-k=${k}]`); await i.fill(v); await i.dispatchEvent('change'); };
  const ok = (n, c, x) => { if (!c) bad++; console.log(c ? 'ok   ' : 'WRONG', n, x || ''); };
  // the sentence about the permutation against the picture (chairs in order, the person on each)
  const D = [1, 0]; let f = 1; for (let n = 2; n < 13; n++) D.push((n - 1) * (D[n - 1] + D[n - 2]));
  for (const n of [1, 2, 6, 7, 9, 12]) {
    await set(A, 'n', String(n)); f = 1; for (let i = 2; i <= n; i++) f *= i; let good = true, m;
    for (let r = 0; r < 12; r++) {
      await A.locator('[data-k=one]').click(); m = await t(A, 'msg'); const x = (await A.locator('svg[data-k] text').allTextContents()).map(Number), at = {};
      for (let i = 0; i < x.length; i += 2) at[x[i]] = x[i + 1];            // person -> chair
      const fx = Object.keys(at).filter((p) => +p === at[p]).length, map = {};
      for (const c of m.match(/\(([\d ]+)\)/g) || []) { const v = c.slice(1, -1).split(' ').map(Number); v.forEach((a, i) => { map[a] = v[(i + 1) % v.length]; }); }
      good = good && Object.keys(at).length === n && Object.keys(at).every((p) => (map[p] || +p) === at[p]) && fx === await A.locator('[data-fixed]').count() && (fx === 0) === /a derangement!/.test(m);
    }
    const s = await t(A, 'stat'); ok('chairs n=' + n, good && s.includes('is ' + (D[n] / f).toFixed(4)) && /out of 13 /.test(s), m + ' ' + s);
  }
  await set(A, 'n', '8'); for (let i = 0; i < 50; i++) await A.locator('[data-k=many]').click(); const s = await t(A, 'stat'); const q = +s.match(/\(([\d.]+)\)/)[1]; ok('5000 times, near 1/e', /out of 5001/.test(s) && Math.abs(q - 0.3679) < 0.035, s);
  for (const [n, k, low, c] of [[13, 5, 1, 495], [13, 4, 1, 220], [13, 5, 0, 2380], [4, 4, 0, 35], [4, 4, 1, 1], [5, 3, 1, 6], [1, 1, 0, 1], [2, 4, 1, 0]]) {
    await set(B, 'n', String(n)); await set(B, 'k', String(k)); await B.locator('select').selectOption(String(low));
    if (c > 1) await B.locator('[data-k=end]').click(); const m = await t(B, 'msg'), l = (await t(B, 'list')).split(',  ').filter(Boolean);
    const sound = l.every((x) => { const v = x.split('+').map(Number); return v.length === k && v.reduce((a, b) => a + b) === n && v.every((y) => y >= low); });
    ok(`balls ${n} ${k} ${low}`, m.includes(`= ${c}.`) && l.length === c && new Set(l).size === c && sound && (!c || (await B.locator('svg circle').count() === n && await B.locator('[data-w]').count() === k - 1)), m);
  }
  await set(B, 'n', '4'); await set(B, 'k', '3'); await B.locator('select').selectOption('1'); await B.locator('[data-k=next]').click(); ok('next', /Arrangement 2: 4 = 1 \+ 2 \+ 1/.test(await t(B, 'msg')));
  await B.locator('[data-k=prev]').click(); await B.locator('[data-k=play]').click(); await pg.waitForTimeout(1600); ok('play', /Arrangement 3: .*3 arrangements in all/.test(await t(B, 'msg')) && await t(B, 'play') === 'Play');
  if (process.argv[3]) { await set(A, 'n', '9'); await set(B, 'n', '13'); await set(B, 'k', '5'); await A.screenshot({ path: process.argv[3] + '/a.png' }); await B.screenshot({ path: process.argv[3] + '/b.png' }); }
  await br.close(); process.exit(bad ? 1 : 0);
})();

// node test-3b.cjs PAGE.html [SHOTS_DIR] : plays the lab of Section 3.4 (the eight questions) and compares it with counts made here. W=390 for phone width.
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => {
  const br = await chromium.launch({ executablePath: exe }), pg = await br.newPage({ viewport: { width: +(process.env.W || 900), height: 900 } }); let bad = 0; const errs = []; pg.on('pageerror', (e) => errs.push(String(e)));
  await pg.route('**/vendor/mathjax-tex-svg.js', (r) => r.fulfill({ path: '/root/mbooks-platform/studio/vendor/mathjax-tex-svg.js', contentType: 'text/javascript' }));
  await pg.goto('file://' + process.argv[2]); const A = pg.locator('#lab-c3-04-042');
  await pg.waitForFunction(() => document.querySelectorAll('#lab-c3-04-042 td mjx-container').length === 8, null, { timeout: 90000 }).catch(() => {});
  const ok = (n, c, x) => { if (!c) bad++; console.log(c ? 'ok   ' : 'WRONG', n, x || ''); };
  ok('eight formulas typeset', await A.locator('td mjx-container').count() === 8 && await A.locator('mjx-merror, [data-mjx-error]').count() === 0);
  const fits = () => A.evaluate((l) => { const R = l.getBoundingClientRect(), o = []; for (const e of l.querySelectorAll('table, td *, th, .out, .mono, input, button')) { const r = e.getBoundingClientRect(), b = (e.closest('td,th') || l).getBoundingClientRect(); if (r.width && (r.left < b.left - 1 || r.right > b.right + 1 || r.right > R.right + 1)) o.push(e.tagName); if (e.matches('.mono,[data-q]') && e.scrollWidth > e.clientWidth + 1) o.push('wide'); } return o; });
  const set = async (k, v) => { const i = A.locator(`[data-k=${k}]`); await i.fill(String(v)); await i.dispatchEvent('change'); };
  const part = (k) => A.locator(`[data-k=${k}]`).textContent(), cells = async () => A.locator('[data-q]').allTextContents();
  // recursion by the last ball, the last box or the largest part: not the methods of the widget
  const memo = (f) => { const m = {}; return (...a) => m[a] ??= f(...a); };
  const S = memo((r, n) => r === 0 || n === 0 ? BigInt(r === n) : S(r - 1, n - 1) + BigInt(n) * S(r - 1, n));
  const K = memo((r, n, lo) => n === 0 ? BigInt(r === 0) : r < 0 ? 0n : K(r - lo, n - 1, lo) + (r > lo ? K2(r, n, lo) : 0n)); const K2 = (r, n, lo) => { let s = 0n; for (let x = lo + 1; x <= r; x++) s += K(r - x, n - 1, lo); return s; };
  const Q = memo((r, n, top) => n === 0 ? BigInt(r === 0) : r < n || top < 1 ? 0n : Q(r, n, top - 1) + (top <= r ? Q(r - top, n - 1, top) : 0n));
  const fact = (n) => n < 2 ? 1n : BigInt(n) * fact(n - 1);
  for (const [r, n] of [[8, 4], [6, 3], [1, 1], [3, 5], [1, 30], [60, 1], [16, 2], [17, 2], [12, 5], [20, 7], [30, 30], [60, 30]]) {
    const t0 = Date.now(); await set('r', r); await set('n', n); const dt = Date.now() - t0; let s = 0n; for (let k = 1; k <= n; k++) s += S(r, k);
    let any = 0n; for (let k = 0; k <= n; k++) any += Q(r, k, r);
    const want = [fact(n) * S(r, n), BigInt(n) ** BigInt(r), S(r, n), s, K(r, n, 1), K(r, n, 0), Q(r, n, r), any], small = n ** r <= 100000, got = await cells(), msg = await part('msg'), ps = await part('parts');
    const list = r < n ? [] : ps.split(':  ')[1].replace(',  …', '').split(',  '), good = list.every((p) => { const a = p.split('+').map(Number); return a.length === n && a.reduce((x, y) => x + y, 0) === r && a.every((x, i) => x > 0 && (!i || x <= a[i - 1])); }) && new Set(list).size === list.length && list.length === Number(want[6] > 12n ? 12n : want[6]) && (ps.includes('…') === want[6] > 12n);
    const f = await fits();
    const right = got.every((g, i) => g === want[i] + (small ? ' ✓' : '')) && good && (small ? /built and sorted/ : /formulas alone/).test(msg) ;
    ok(`r=${r}, n=${n} (${dt} ms)`, right && !f.length, (right ? '' : `${got} / ${want} list ${good} `) + f.join() + ' ' + ps.slice(0, 70)); }
  await set('r', ''); await set('n', '99'); ok('limits', await A.locator('[data-k=r]').inputValue() === '1' && await A.locator('[data-k=n]').inputValue() === '30');
  if (process.argv[3]) { await A.screenshot({ path: process.argv[3] + '/eight-edge.png' }); await set('r', 60); await A.screenshot({ path: process.argv[3] + '/eight-big.png' }); await set('r', 8); await set('n', 4); await A.screenshot({ path: process.argv[3] + '/eight.png' }); }
  ok('no script errors', !errs.length, errs.join()); await br.close(); process.exit(bad ? 1 : 0);
})();

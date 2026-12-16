// node test-4a.cjs PAGE.html [SHOTS_DIR] : plays the labs of Sections 4.2 and 4.3 and compares them with objects built here. W=390 for phone width.
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => {
  const br = await chromium.launch({ executablePath: exe }), pg = await br.newPage({ viewport: { width: +(process.env.W || 900), height: 900 } }); let bad = 0;
  const errs = []; pg.on('pageerror', (e) => errs.push(String(e)));
  await pg.goto('file://' + process.argv[2]);
  const ok = (n, c, x) => { if (!c) bad++; console.log(c ? 'ok   ' : 'WRONG', n, c ? '' : x || ''); };
  // everything inside the lab, except what lies in a box that scrolls by itself
  const fits = async (L) => L.evaluate((l) => { const R = l.getBoundingClientRect(); return [...l.querySelectorAll('*')].every((e) => { const r = e.getBoundingClientRect(); return !r.width || e.closest('[data-k=box]') && !e.matches('[data-k=box]') || (r.left >= R.left - 1 && r.right <= R.right + 1); }); });
  const perms = (a) => a.length < 2 ? [a] : a.flatMap((x, i) => perms(a.slice(0, i).concat(a.slice(i + 1))).map((p) => [x, ...p]));
  const uniq = (a) => [...new Set(a)], asc = (p) => [...p].filter((x, i) => i && x > p[i - 1]).length;
  const sign = (p) => [...p].map((x, i) => (i ? (x > p[i - 1] ? '↑' : x < p[i - 1] ? '↓' : '') : '') + x).join('');
  // Eulerian numbers
  const E = pg.locator('#lab-c4-02-024'), et = (k) => E.locator(`[data-k=${k}]`).textContent(), list = () => E.locator('[data-k=list] span').allTextContents();
  ok('opens with the cell 4, 1: 3 × 1 + 2 × 4 = 11', /3 × 1 \+ 2 × 4 = 11\..*4! = 24\./.test(await et('msg')) && (await list()).length === 11, await et('msg'));
  const good = (p) => [...new Set(p)].every((n) => [...p.slice(p.indexOf(n), p.lastIndexOf(n))].every((x) => x >= n));
  for (const o of [1, 2]) {
    await E.locator('[data-k=o]').selectOption(String(o));
    for (const R of o === 1 ? [4, 5, 6] : [4]) {
      await E.locator('[data-k=r]').selectOption(String(R)); let all = true;
      for (let r = 1; r <= R; r++) {
        const P = uniq(perms([...'123456'.slice(0, r)].flatMap((x) => o === 1 ? [x] : [x, x])).map((p) => p.join(''))).filter((p) => o === 1 || good(p));
        for (let n = 0; n < r; n++) { await E.locator(`[data-cell="${r} ${n}"]`).click(); const want = P.filter((p) => asc(p) === n).map(sign).sort();
          const c = await E.locator(`[data-cell="${r} ${n}"] text`).textContent(), m = await et('msg');
          if (+c !== want.length || JSON.stringify((await list()).sort()) !== JSON.stringify(want) || (r > 1 && !(m.includes(`= ${want.length}. The sum`) && m.includes(`= ${P.length}.`)))) { all = false; console.log(o, r, n, c, want.length, m); } } }
      ok(`order ${o}, ${R} rows: every cell lists its own permutations`, all && await fits(E)); }
  }
  const rows = async () => { const o = {}; for (const [k, v] of await E.locator('[data-cell]').evaluateAll((g) => g.map((e) => [e.dataset.cell, +e.querySelector('text').textContent]))) (o[k.split(' ')[0]] = o[k.split(' ')[0]] || []).push(v); return o; };
  await E.locator('[data-k=r]').selectOption('9'); const s2 = await rows(); await E.locator('[data-cell="5 2"]').click(); const l5 = await list();
  ok('second order, row 5: 1 52 328 444 120; 328 listed', String(s2[5]) === '1,52,328,444,120' && l5.length === 328 && new Set(l5).size === 328);
  ok('second order: row sums 1·3·5···', Object.keys(s2).every((r) => { let f = 1; for (let i = 1; i < 2 * r; i += 2) f *= i; return s2[r].reduce((a, b) => a + b) === f; }));
  await E.locator('[data-cell="9 4"]').click(); ok('a large cell: no list, and a reason', (await list()).length === 0 && /only for r up to 5/.test(await et('head')) && await fits(E));
  const geo = async () => E.evaluate((l) => [...l.querySelectorAll('[data-cell]')].every((g) => { const t = g.querySelector('text').getBoundingClientRect(), r = g.querySelector('rect').getBoundingClientRect(); return t.left >= r.left && t.right <= r.right && t.height >= 10; }));
  ok('second order, 9 rows: numbers inside their cells and legible', await geo());
  await E.locator('[data-k=o]').selectOption('1'); const s1 = await rows();
  ok('first order: sums r!, symmetric', Object.keys(s1).every((r) => { let f = 1; for (let i = 2; i <= r; i++) f *= i; return s1[r].reduce((a, b) => a + b) === f && String(s1[r]) === String([...s1[r]].reverse()); }) && await geo());
  await E.locator('[data-k=r]').selectOption('4'); ok('fewer rows: a cell that is gone is let go', /^Row 4, 0 ascents: .*= 1\./.test(await et('msg')), await et('msg'));
  await E.locator('[data-k=r]').selectOption('6'); ok('six rows need no scrolling', await E.locator('[data-k=box]').evaluate((b) => b.scrollWidth <= b.clientWidth + 1)); await E.locator('[data-cell="4 1"]').focus(); await pg.keyboard.press('Enter'); ok('works from the keyboard', (await list()).length === 11);
  // Catalan numbers
  const K = pg.locator('#lab-c4-03-027'), ct = (k) => K.locator(`[data-k=${k}]`).textContent(), cat = [1, 1, 2, 5, 14, 42, 132];
  const cross = (x, y) => x[0] < y[0] && y[0] < x[1] && x[1] < y[1] || y[0] < x[0] && x[0] < y[1] && y[1] < x[1];
  for (let n = 1; n <= 6; n++) { await K.locator('[data-k=n]').selectOption(String(n)); const seen = [{}, {}, {}, {}]; let all = true;
    for (let j = 0; j < cat[n]; j++) {
      const w = await ct('word'), p = await ct('paren'), mv = (await ct('moves')).split(' '), out = await ct('outp');
      const d = (await K.locator('[data-d]').evaluateAll((g) => g.map((e) => e.dataset.d))), root = (await K.locator('[data-root]').getAttribute('data-root')).split(' ').map(Number);
      const f = [...w].reduce((s, x, i) => (s.h += x === '1' ? 1 : -1, s.h === 0 && s.f < 0 && (s.f = i), s), { h: 0, f: -1 }).f, A = (f - 1) / 2;       // A = length of the inner part / 2
      const bal = /^[01]+$/.test(w) && w.length === 2 * n && [...w].every((x, i) => 2 * (w.slice(0, i + 1).split('1').length - 1) >= i + 1);
      // brackets -> diagonals, independently: a bracket round a_i ... a_k is the diagonal i-(k+1)
      const st = [], D = []; let last = 0; for (const tk of p.match(/a\d|\(|\)/g)) if (tk === '(') st.push(last + 1); else if (tk === ')') D.push(`${st.pop()}-${last + 1}`); else last = +tk[1];
      // moves -> output
      const tun = [], o2 = []; let nx = n, legal = true; for (const m of mv) { if (m.endsWith('↓')) { legal = legal && +m[0] === nx; tun.push(nx--); } else { const c = tun.pop(); legal = legal && +m[0] === c; o2.unshift(c); } }
      const E4 = out.split(', ').map(Number), pts = await K.locator('[data-k=path] line').evaluateAll((l, n) => l.slice(-2 * n).map((e) => Math.abs(e.x2.baseVal.value - e.x1.baseVal.value) > 1 ? '1' : '0').join(''), n);
      const good4 = bal && last === n + 1 && JSON.stringify(D.sort()) === JSON.stringify([...d].sort()) && d.length === n - 1 && d.every((x, a) => d.every((y, b) => b <= a || !cross(x.split('-').map(Number), y.split('-').map(Number))))
        && legal && String(o2) === String(E4) && mv.map((m) => m.endsWith('↓') ? 1 : 0).join('') === w && pts === w
        && root[0] === 1 && root[2] === n + 2 && root[1] === A + 2 && E4.length - 1 - E4.indexOf(n) === A && (p.split(' × ')[0].match(/a/g).length === A + 1);
      if (!good4) { all = false; console.log(n, j, w, p, d, mv, out, root); }
      [w, p, String(d), out].forEach((x, i) => { seen[i][x] = 1; }); await K.locator('[data-k=next]').click(); }
    const back = /^Object 1 of/.test(await ct('msg')); await K.locator('[data-k=prev]').click();
    ok(`n = ${n}: ${cat[n]} objects, all different, the four guises agree`, all && back && (await ct('msg')).startsWith(`Object ${cat[n]} of ${cat[n]} `) && seen.every((s) => Object.keys(s).length === cat[n]) && await fits(K)); }
  ok('no two labels of the polygon on top of each other', await K.evaluate((l) => { const t = [...l.querySelectorAll('[data-k=poly] text')].map((e) => e.getBoundingClientRect()); return t.every((r, i) => t.every((q, j) => j <= i || q.right <= r.left || r.right <= q.left || q.bottom <= r.top + 2 || r.bottom <= q.top + 2)); }));
  await K.locator('[data-k=n]').selectOption('4'); const m0 = await ct('msg'); await K.locator('[data-k=rand]').click(); ok('Random moves to another object', m0 !== await ct('msg'));
  if (process.argv[3]) { for (let i = 0; i < 3; i++) await K.locator('[data-k=next]').click(); await E.screenshot({ path: process.argv[3] + '/euler.png' }); await K.screenshot({ path: process.argv[3] + '/catalan.png' }); await E.locator('[data-k=r]').selectOption('9'); await E.locator('[data-k=o]').selectOption('2'); await E.screenshot({ path: process.argv[3] + '/euler9.png' }); }
  console.log('script errors:', errs.length ? errs : 'none', '| WRONG:', bad); await br.close(); process.exit(bad || errs.length ? 1 : 0);
})();

// node test-page.cjs PAGE.html [SHOTS_DIR] : opens the preview in headless Chromium and checks labs, answer boxes and math.
// For the whole book use split.py first. It fails (exit 1) on a page wider than the window, a wrong answer, a script error, any formula with an error, or when the typesetting does not finish in time (T seconds, 420).
const { chromium } = require('/root/review-s1/node_modules/playwright-core'); const fs = require('fs');
(async () => {
  const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).sort().map((d) => '/root/.cache/ms-playwright/' + d).map((d) => fs.readdirSync(d).filter((x) => /linux/.test(x)).map((x) => d + '/' + x)[0]).map((d) => d + '/' + fs.readdirSync(d).filter((x) => /^(chrome-)?headless.shell$/.test(x))[0]).pop();
  const br = await chromium.launch({ executablePath: exe }); const pg = await br.newPage({ viewport: { width: +(process.env.W || 900), height: 900 } });
  const errs = []; pg.on('pageerror', (e) => errs.push(String(e)));
  await pg.route('**/vendor/mathjax-tex-svg.js', (r) => r.fulfill({ path: '/root/mbooks-platform/studio/vendor/mathjax-tex-svg.js', contentType: 'text/javascript' }));
  const T = 1000 * (process.env.T || 420); pg.setDefaultTimeout(T);
  await pg.goto('file://' + process.argv[2], { waitUntil: 'domcontentloaded' });
  // wait until the whole page is typeset, then open the folded parts (solutions of examples are typeset only when opened)
  const typeset = await pg.waitForFunction(() => window.MathJax && MathJax.startup && MathJax.startup.promise, null, { timeout: T }).then(() => Promise.race([pg.evaluate(() => MathJax.startup.promise.then(() => true)), new Promise((s) => setTimeout(() => s(false), T))])).catch(() => false);
  if (typeset) { await pg.evaluate(async () => { document.querySelectorAll('details').forEach((d) => { d.open = true; }); await new Promise((s) => setTimeout(s, 500)); }); await pg.waitForFunction(() => [...document.querySelectorAll('details.late-math')].every((d) => !/\\\(|\\\[/.test(d.textContent)), null, { timeout: T }).catch(() => {}); }
  const r = await pg.evaluate(() => {
    const o = { answers: 0, wrong: [], labs: document.querySelectorAll('.lab').length, empty: [], glossary: document.querySelectorAll('.gls, [data-key]').length };
    document.querySelectorAll('form.check').forEach((f) => { f.querySelector('input').value = atob(f.dataset.a); f.requestSubmit(); o.answers++;
      const t = f.querySelector('output').textContent; if (!t.includes(f.querySelector('output').dataset.ok)) o.wrong.push(f.parentElement.id + ' ' + t); });
    document.querySelectorAll('.lab').forEach((l) => { if (!l.querySelector('script')) o.empty.push(l.querySelector('h3').textContent); });
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); o.raw = [];
    while (w.nextNode()) { const n = w.currentNode; if (!n.parentElement.closest('script,style,pre,code,.katex,mjx-container,annotation') && /\$|\\\(|\\[a-zA-Z]+\{|\*\*/.test(n.textContent)) o.raw.push(n.textContent.trim().slice(0, 70)) && (o.raw = o.raw.slice(0, 20)); }
    const bad = new Map(); document.querySelectorAll('mjx-merror, [data-mjx-error], [data-mml-node="merror"], mjx-container [fill="red"]').forEach((e) => { const c = e.closest('mjx-container') || e, b = e.closest('[id]'); bad.set(c, (b ? b.id : '?') + ': ' + (e.dataset.mjxError || e.textContent || 'unknown command').slice(0, 80)); });
    o.matherr = bad.size; o.matherrs = [...bad.values()].slice(0, 40); o.math = document.querySelectorAll('.katex, mjx-container').length; o.width = document.documentElement.scrollWidth; return o; });
  // use every control of every lab once
  for (const l of await pg.$$('.lab[id]')) {
    const id = await l.getAttribute('id');
    if (process.argv[3]) await l.screenshot({ path: process.argv[3] + '/' + id + '.png' });
    for (const b of await l.$$('button')) if (await b.evaluate((x) => x.isConnected && !x.disabled && !!x.offsetParent)) { await b.click({ timeout: 5000 }).catch(() => b.evaluate((x) => { if (x.isConnected) throw new Error('button cannot be pressed'); })); await pg.waitForTimeout(120); }
    for (const i of await l.$$('input[type=number]')) { if (!(await i.isVisible())) continue; for (const v of ['1', '5', '99', '']) { await i.fill(v); await i.dispatchEvent('change'); } }
    for (const s of await l.$$('select')) await s.selectOption({ index: 1 });
    await pg.waitForTimeout(300); const m = await l.$('.out'); console.log(id, '|', m && (await m.textContent()));
  }
  console.log(JSON.stringify(r, null, 1)); console.log('script errors:', errs.length ? errs : 'none'); await br.close(); const fail = [errs.length && 'script errors', r.wrong.length && 'wrong answers', r.matherr && r.matherr + ' math errors', !typeset && 'typesetting not finished', !r.math && /class="math /.test(fs.readFileSync(process.argv[2], 'utf8')) && 'no formulas', r.width > +(process.env.W || 900) && 'page wider than the window (' + r.width + ')'].filter(Boolean); console.log(fail.length ? 'FAILED: ' + fail.join(', ') : 'PASSED'); process.exit(fail.length ? 1 : 0);
})();

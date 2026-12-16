// node outline.cjs DIR : every DIR/*.svg becomes DIR/*.pdf of the same size (one page), with Chromium
const { chromium } = require(process.env.PW || '/root/review-s1/node_modules/playwright-core'); const fs = require('fs'); const D = process.argv[2];
const exe = fs.readdirSync('/root/.cache/ms-playwright').filter((d) => /^chromium_headless_shell/.test(d)).map((d) => `/root/.cache/ms-playwright/${d}/chrome-headless-shell-linux64/chrome-headless-shell`).pop();
(async () => { const b = await chromium.launch({ executablePath: exe }); const p = await b.newPage();
  for (const f of fs.readdirSync(D).filter((x) => x.endsWith('.svg'))) { const s = fs.readFileSync(`${D}/${f}`, 'utf8'); const [, w, h] = s.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    await p.setContent(`<style>@page{margin:0}body{margin:0}svg{display:block;width:${w}px;height:${h}px}</style>${s}`); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: `${D}/${f.replace('.svg', '.pdf')}`, width: w + 'px', height: h + 'px', printBackground: true, pageRanges: '1' }); }
  await b.close(); })();

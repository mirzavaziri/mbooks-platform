# Repair of «شمردنی‌ها را بشمار!»: how to put it on the live site

Nothing of this has been done yet. `SRV` = `ssh -p 19022 -i ~/.ssh/arvan_deploy ubuntu@127.0.0.1`.

| Folder | Contents |
|---|---|
| `figures/` | `fa/`, `en/`: the 23 figures. `outline.sh` draws them again from `make_figs.py` |
| `portraits/` | 27 portraits; `portraits.json` has source, author, licence and the credit line in both languages; `raw/` the originals |
| `labs/` | the 15 Persian widgets (`X.body.html` is the source, `make.py` adds the shell), `test.cjs` |
| `patch/` | `errata.json` (54 corrections and 25 repaired formulas, to apply), `errata-author.json` (6 proposals for 5 blocks, changes of meaning, NOT in the patch), `patch.json` (everything for the database), `apply.mjs`, `for-the-author.md` |
| `preview/` | `index.html` the whole page, `s-<section>.html` one section each, `shots/` pictures |

## 0. Before
1. Dump the live book again (read only), because the author may have edited it since 2026-12-16. Write it as `DUMP.json` = `{slug, data, sections, blocks, assets}`.
2. `python3 patch/errata.py DUMP.json` must say `0 that do not fit`. Then `python3 labs/make.py DUMP.json` and `python3 patch/build.py DUMP.json`.
3. Backup on the server: `docker exec mbooks_postgres pg_dump -U mbooks mbooks | gzip > ~/mbooks-before-shomordaniha.sql.gz`, and a copy of every `~/EducationMarket/mbooks/<slug>/index.html` that will be published again.

## 1. The renderer (blocks.ts, inline.ts, page.ts, render.ts)
1. Here: `cd /root/mbooks-platform/api && npx tsc && node --import tsx --test test/*.test.ts` (17 tests).
2. Ship `api/dist` as in the memory note on mbooks (image `FROM` the present one + `COPY dist ./dist`, new tag, `docker compose up -d --no-build api`). No new packages, no migration.

## 2. The book
```
tar czf /tmp/shom.tgz --exclude=portraits/raw -C content/shomordaniha patch/patch.json patch/other-edition.json patch/apply.mjs figures/fa portraits
scp it; on the server: mkdir shom && tar xzf shom.tgz -C shom && docker cp shom mbooks_api:/tmp/shom
docker exec -w /app mbooks_api node /tmp/shom/patch/apply.mjs /tmp/shom/patch/patch.json /tmp/shom/figures/fa /tmp/shom/portraits            # only reports
docker exec -w /app mbooks_api node /tmp/shom/patch/apply.mjs /tmp/shom/patch/patch.json /tmp/shom/figures/fa /tmp/shom/portraits --apply    # one transaction
docker exec mbooks_api node dist/publish-cli.js shomordaniha
```
The report must say `102 blocks to change, 0 items already in place, 50 of 50 pictures to add, settings to set: glossary`. If an old text no longer fits, nothing is changed.

## 3. The other books
Publish again the books that gain from the renderer: `tabiee-bash logic-sets-numbers-fa logic-sets-numbers-en counting-in-graphs`, and at leisure the 14 novels and others in which one to three emphasised sentences with a formula still show asterisks. For all other books the page does not change.

## 4. Look
On the live page, on a phone: figure 1.3, the first «حل», the lab «سکه‌های مثلثی», a glossary word, an Eulerian number in 4.2 (red error text today), the portrait of Lucas with its credit line.

## Back
`block_history` holds every changed block; or put the saved `index.html` back, which undoes the visible change at once.

## 5. The English edition (`shomordaniha-en`)
The text is joined (1289 blocks, 15 widgets, glossary). Everything below runs here; nothing has been imported.

**Build and test** (the new renderer must be in `api/dist`, step 1; before that put `API_DIST=DIR/` in front of `preview.mjs`)
```
cd /root/mbooks-platform/content/shomordaniha-en
python3 src/tools/build_export.py OUT && python3 post_export.py OUT       # blocks, then credit lines, figures, portraits, fonts, cover, settings
node src/tools/preview.mjs OUT OUT.html                                   # must say: warnings: none
python3 src/tools/split.py OUT.html SEC                                   # one page per section
for w in 900 390; do for f in SEC/s-*.html; do echo "$w $f"; W=$w timeout 400 node src/tools/test-page.cjs $f | tail -1; done; done   # every line must say PASSED
```
The test waits until the page is typeset, opens every solution, fills in every answer, presses every control of every lab, and fails on one formula error, a script error, or a page wider than the window. The whole book in one page does not get through in 15 minutes on this machine, hence `split.py`. One browser at a time.

**Pictures.** `post_export.py` takes all 23 from `figures/en/`. These differ from the Persian ones in words or digits: `bell4` (1 block ... 4 blocks), `train-tunnel` (waiting, tunnel, output), `necklace` (turned over), `tetrominoes` (square, straight, skew, T, L), and the numbers or direction in `triang`, `coins-proof`, `cycles`, `hanoi`, `josephus`, `khayyam`, `pizza`, `powerset`, `squares`, `stars`, `tetris`, `venn`, `cube`. No file in `figures/en/` holds a Persian letter. Never import `figures/fa` into the English book.

**Cover.** `shomordaniha-en/cover/` has a proposal in the library's own style (`make.py`), since the printed cover has Persian lettering. It needs the author's approval.

**Import** as `content/single-digit-puzzles-en/import.sh` does, with the slug `shomordaniha-en`, type `textbook-en`, the owner of `shomordaniha`, and one option more: `--assets $D/figures`. Decide the visibility first: the Persian book is public but asks for sign-in; `post_export.py` sets no `open`, so the English one would behave the same. The title «Count the Countables!» still needs the author's word.

**The link between the two editions.** New optional setting `otherEdition: {url, title}` of a book; the page then shows one line under the name of the library («English edition: Count the Countables!» / «نسخهٔ فارسی: شمردنی‌ها را بشمار!»). Books without the setting do not change. The English export has it already. For the Persian book, only AFTER the English page answers:
```
docker exec -w /app mbooks_api node /tmp/shom/patch/apply.mjs /tmp/shom/patch/other-edition.json            # must say: settings to set: otherEdition
docker exec -w /app mbooks_api node /tmp/shom/patch/apply.mjs /tmp/shom/patch/other-edition.json --apply
docker exec mbooks_api node dist/publish-cli.js shomordaniha
```
Then, in EducationMarket, one entry on the English shelf of `homepage/src/lib/library.js`, the slug in `COVERS`, and the thumbnail `covers/shomordaniha-en.webp`.

**Tested on 2026-12-16** with the new renderer: every one of the 33 sections PASSED at 390 px. At 900 px chapters 1 to 3 passed as whole chapters, chapter 4, the front matter and the references by sections. Preview: `shomordaniha-en/preview/`.

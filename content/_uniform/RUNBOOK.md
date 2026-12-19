# Uniform margins of the textbooks: how to put it on the live site

Nothing of this has been done yet. `SRV` = `ssh -p 19022 -i ~/.ssh/arvan_deploy ubuntu@127.0.0.1`.

| File | Contents |
|---|---|
| `<slug>/patch.json` | one patch per book (21 books), written by `build.py` from `texts.py` (all words, years, captions) |
| `portraits/` | the pictures `uni-*.jpg`; `portraits.json` has source, author, licence and the credit line in both languages |
| `apply.mjs` | the patch tool; the format is described at its top. New: `insert`, `was`, only the pictures that the patch names |
| `make_portraits.py`, `fetched.json` | crops and credits; needs the downloaded originals, which are not kept here |

## 0. Before
1. The patches were written for the dump of 2026-12-19. A field that somebody has changed since stops the patch of that book (nothing is changed then). In that case dump again (read only), run `python3 build.py DUMPDIR`, and read `DUMPDIR/report.txt`: it lists every note without picture.
2. Backup: `docker exec mbooks_postgres pg_dump -U mbooks mbooks | gzip > ~/mbooks-before-uniform.sql.gz`, and a copy of `~/EducationMarket/mbooks/<slug>/index.html` of the books below.

## 1. The renderer first
`api/src/publish/blocks.ts` (commit bc091d3) prints the credit of a picture in a history note. Without it the pictures of the history notes would appear with no credit. `cd api && npx tsc`, then ship `api/dist` as usual. No migration.

## 2. The books
Here:
```
cd /root/mbooks-platform && tar czf /tmp/uniform.tgz -C content _uniform && scp -P 19022 -i ~/.ssh/arvan_deploy /tmp/uniform.tgz ubuntu@127.0.0.1:
```
On the server:
```
tar xzf uniform.tgz && docker cp _uniform mbooks_api:/tmp/_uniform
BOOKS="shomordaniha shomordaniha-en tabiee-bash tabiee-bash-en olympiad-tricks olympiad-tricks-en logic-sets-numbers-fa logic-sets-numbers-en behtar-biamooz behtar-biamooz-en single-digit-puzzles single-digit-puzzles-en logic-root logic-root-en lmsl-m-f-1-fa lmsl-m-f-1-en lmsl-m-f-2-fa lmsl-m-f-2-en lmsl-m-s-1-fa lmsl-m-s-1-en counting-in-graphs"
for b in $BOOKS; do docker exec -w /app mbooks_api node /tmp/_uniform/apply.mjs /tmp/_uniform/$b/patch.json /tmp/_uniform/portraits || echo "STOP $b"; done            # only reports
for b in $BOOKS; do docker exec -w /app mbooks_api node /tmp/_uniform/apply.mjs /tmp/_uniform/$b/patch.json /tmp/_uniform/portraits --apply || echo "STOP $b"; done    # one transaction per book
for b in $BOOKS; do [ $b = counting-in-graphs ] || docker exec mbooks_api node dist/publish-cli.js $b; done
```
Repeating is safe: a second run must say `0 blocks to change, 0 to insert`. `counting-in-graphs` is private and the owner is editing it: leave its publication to him.

## 3. Look
On a phone: `logic-sets-numbers-fa` 1.1 (Frege) and 2.1 (Russell, Cantor), `tabiee-bash` 1.2 (the page of Karaji), `shomordaniha` 4.1 (genji-ko), `behtar-biamooz` any history note (the credit is now the small line, not the last sentence of the text).

## Back
`block_history` holds every changed block; the inserted blocks are those of `logic-sets-numbers-*` whose ids begin with `m-`. Or put the saved `index.html` back, which undoes the visible change at once.

#!/bin/bash
# build.sh OUT : checks everything, joins src/, converts it and adds the portraits. OUT is then ready for import-book.js and check/preview.mjs
set -e; cd "$(dirname "$0")"; OUT=${1:?OUT}
cat src/ch*.md src/zz-back.md > sakhtar-ra-besaz.md
for f in check/ch[0-9]*.py; do python3 "$f"; done; python3 check/text.py
for f in figures/make*.py; do python3 "$f"; done; python3 labs/make.py >/dev/null; python3 portraits/make_portraits.py
node ../../api/dist/convert-author-md.js --in sakhtar-ra-besaz.md --out "$OUT" --title "ساختار را بساز!" --subtitle "آنالیز ترکیبی" --authors "مجید میرزاوزیری" --labs labs
python3 post_export.py "$OUT"

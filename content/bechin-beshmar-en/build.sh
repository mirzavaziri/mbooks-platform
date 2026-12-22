#!/bin/bash
# build.sh OUT : "Arrange and Count!": recomputes the mathematics (the Persian check programs), makes figures, labs and the portraits list, converts. OUT is then ready for import-book.js, check/preview.mjs and check/compare.py
set -e; cd "$(dirname "$0")"; OUT=${1:?OUT}; T=$(mktemp)
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do python3 ../bechin-beshmar/check/ch$i.py >/dev/null; done
python3 check/text.py
python3 portraits/make_people.py; python3 figures/make.py; python3 labs/make.py
python3 build.py "$T"
node ../../api/dist/convert-author-md.js --in "$T" --out "$OUT" --title "Arrange and Count!" --subtitle "Combinatorics and Its Applications" --authors "Madjid Mirzavaziri" --labs labs
rm "$T"; python3 post_export.py "$OUT"
mkdir -p "$OUT/pictures"; cp figures/*.svg portraits/*.jpg "$OUT/pictures/"

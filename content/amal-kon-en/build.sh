#!/bin/bash
# build.sh OUT : "Take Action!": checks the sources, makes figures, labs and portraits list, converts. OUT is then ready for import-book.js and check/preview.mjs
set -e; cd "$(dirname "$0")"; OUT=${1:?OUT}; T=$(mktemp)
python3 portraits/make_people.py; python3 figures/make.py; python3 labs/make.py
python3 build.py "$T"
node ../../api/dist/convert-author-md.js --in "$T" --out "$OUT" --title "Take Action!" --subtitle "A First Course in Groups" --authors "Madjid Mirzavaziri" --labs labs
rm "$T"; python3 post_export.py "$OUT"
mkdir -p "$OUT/pictures"; cp figures/*.svg portraits/*.jpg "$OUT/pictures/"

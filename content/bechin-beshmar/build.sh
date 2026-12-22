#!/bin/bash
# build.sh OUT : checks everything, joins src/, converts it and adds the portraits. OUT is then ready for import-book.js and check/preview.mjs
set -e; cd "$(dirname "$0")"; OUT=${1:?OUT}
cat src/ch*.md src/zz-back.md > bechin-beshmar.md
python3 check/ch1.py; python3 check/ch2.py; python3 check/ch3.py; python3 check/ch4.py; python3 check/ch5.py; python3 check/ch6.py; python3 check/ch7.py; python3 check/ch8.py; python3 check/ch9.py; python3 check/ch10.py; python3 check/ch11.py; python3 check/ch12.py; python3 check/text.py
python3 figures/make.py; python3 figures/make2.py; python3 figures/make3.py; python3 figures/make4.py; python3 figures/make5.py; python3 figures/make6.py; python3 figures/make7.py; python3 labs/make.py >/dev/null; python3 portraits/make_portraits.py
node ../../api/dist/convert-author-md.js --in bechin-beshmar.md --out "$OUT" --title "بچین و بشمار!" --subtitle "ترکیبیات و کاربردها" --authors "مجید میرزاوزیری" --labs labs
python3 post_export.py "$OUT"

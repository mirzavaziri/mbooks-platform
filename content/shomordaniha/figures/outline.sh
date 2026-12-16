#!/bin/bash
# outline.sh : draws the 23 figures (make_figs.py), turns the lettering into outlines, and writes fa/ and en/. Needs python3, Chromium (playwright) and pdftocairo.
set -e
H="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"
python3 "$H/make_figs.py" "$T"
for l in fa en; do
  timeout 120 node "$H/outline.cjs" "$T/$l"; mkdir -p "$H/$l"
  for p in "$T/$l"/*.pdf; do n="$(basename "$p" .pdf)"; pdftocairo -svg "$p" "$T/o.svg"; python3 "$H/finish.py" "$T/o.svg" "$T/$l/$n.svg" "$H/$l/$n.svg"; done
done
rm -r "$T"; du -sh "$H/fa" "$H/en"

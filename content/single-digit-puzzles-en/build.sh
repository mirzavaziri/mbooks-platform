# local build: author md -> export folder -> single-digit-puzzles-en-up.tgz (for import.sh on Arvan)
set -e
cd "$(dirname "$0")"
s=single-digit-puzzles-en; W=/tmp/sdp-en-build
python3 ../single-digit-puzzles/to-author-md.py $s.md > $s.author.md
rm -rf $W && mkdir -p $W
node ../../api/dist/convert-author-md.js --in $s.author.md --out $W/$s --title "Single-Digit Puzzles" --authors "Madjid Mirzavaziri"
python3 post_export.py $W/$s
tar -C $W -czf $s-up.tgz $s
echo built $s-up.tgz

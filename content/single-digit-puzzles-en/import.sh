# runs ON ARVAN as: bash /tmp/sdp-en-import.sh   (export in /tmp/single-digit-puzzles-en-up.tgz)
# imports single-digit-puzzles-en (textbook-en; public and open like the other English editions),
# sets the cover in the page and publishes. Owner e-mail is read from the DB (owner of
# single-digit-puzzles) and never printed.
set -e
s=single-digit-puzzles-en; TS=$(date +%Y%m%d%H%M)
cd /tmp && rm -rf sdp-en-up && mkdir sdp-en-up && tar -C sdp-en-up -xzf $s-up.tgz
docker exec mbooks_api rm -rf /tmp/sdp-en-up; docker cp /tmp/sdp-en-up mbooks_api:/tmp/sdp-en-up
docker cp ~/mbooks-platform/importer/setcover.cjs mbooks_api:/app/sdp-en-setcover.cjs
Q='const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});'
EMAIL=$(docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("select u.email from books b join users u on u.id=b.created_by where b.slug=$1",["single-digit-puzzles"]);process.stdout.write(r.rows[0].email);await c.end()})')
[ -n "$EMAIL" ] || { echo no-owner; exit 1; }
[ -f ~/EducationMarket/mbooks/$s/index.html ] && cp ~/EducationMarket/mbooks/$s/index.html ~/mbooks-backup-$s-$TS.html || true
D=/tmp/sdp-en-up/$s
docker exec mbooks_api node dist/import-book.js --slug $s --type textbook-en --data $D --owner-email "$EMAIL" --fonts $D/fonts --covers $D/covers 2>&1 | grep -v -i "@" | tail -8
docker exec mbooks_api node sdp-en-setcover.cjs $s $D/covers/$s-cover-v1.jpg inpage
docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("update books set visibility=$1 where slug=$2 returning slug,visibility,type",["public",process.argv[1]]);console.log(r.rows);const t=await c.query("select data->>$1 as open, data->>$2 as inpage, data->>$3 as lang from book_settings bs join books b on b.id=bs.book_id where b.slug=$4",["open","coverInPage","lang",process.argv[1]]);console.log(t.rows);await c.end()})' "$s"
docker exec mbooks_api rm -f /app/sdp-en-setcover.cjs
docker exec mbooks_api node dist/publish-cli.js $s 2>&1 | tail -3
ls -la ~/EducationMarket/mbooks/$s
curl -s -o /dev/null -w "open check (expect 200): %{http_code}\n" https://mbooks.arith.land/$s/

# runs ON ARVAN as: bash /tmp/scm-en-import.sh   (export in /tmp/scm-en-up.tgz)
# imports sherlos-comic-en (textbook-en, so panels fill the column; public and open like
# sherlos-comic-fa), sets the cover in the page, previews, publishes. Owner e-mail is read from
# the DB (owner of sherlos-fa) and never printed.
set -e
s=sherlos-comic-en; TS=$(date +%Y%m%d%H%M)
cd /tmp && rm -rf scm-en-up && mkdir scm-en-up && tar -C scm-en-up -xzf scm-en-up.tgz
docker exec mbooks_api rm -rf /tmp/scm-en-up; docker cp /tmp/scm-en-up mbooks_api:/tmp/scm-en-up
docker cp ~/mbooks-platform/importer/setcover.cjs mbooks_api:/app/scm-en-setcover.cjs
Q='const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});'
EMAIL=$(docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("select u.email from books b join users u on u.id=b.created_by where b.slug=$1",["sherlos-fa"]);process.stdout.write(r.rows[0].email);await c.end()})')
[ -n "$EMAIL" ] || { echo no-owner; exit 1; }
[ -f ~/EducationMarket/mbooks/$s/index.html ] && cp ~/EducationMarket/mbooks/$s/index.html ~/mbooks-backup-$s-$TS.html || true
D=/tmp/scm-en-up/$s
docker exec mbooks_api node dist/import-book.js --slug $s --type textbook-en --data $D --owner-email "$EMAIL" --fonts $D/fonts --covers $D/covers --assets $D/assets 2>&1 | grep -v -i "@" | tail -8
docker exec mbooks_api node scm-en-setcover.cjs $s $D/covers/$s-cover-v1.jpg inpage
docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("update books set visibility=$1 where slug=$2 returning slug,visibility,type",["public",process.argv[1]]);console.log(r.rows);await c.end()})' "$s"
docker exec mbooks_api rm -f /app/scm-en-setcover.cjs
docker exec mbooks_api node dist/publish-cli.js $s 2>&1 | tail -3
ls -la ~/EducationMarket/mbooks/$s
curl -s -o /dev/null -w "open check (expect 200): %{http_code}\n" https://mbooks.arith.land/$s/

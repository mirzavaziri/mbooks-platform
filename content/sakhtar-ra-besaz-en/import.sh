# runs ON ARVAN as: bash /tmp/sak-en-import.sh   (export in /tmp/sakhtar-ra-besaz-en-up.tgz); public, asks for sign-in like the Persian book. Made on Germany with: ./build.sh /tmp/x/sakhtar-ra-besaz-en && tar -C /tmp/x -czf sakhtar-ra-besaz-en-up.tgz sakhtar-ra-besaz-en
set -e
s=sakhtar-ra-besaz-en
cd /tmp && rm -rf sak-en-up && mkdir sak-en-up && tar -C sak-en-up -xzf $s-up.tgz
docker exec mbooks_api rm -rf /tmp/sak-en-up; docker cp -q /tmp/sak-en-up mbooks_api:/tmp/sak-en-up
docker cp -q ~/mbooks-platform/importer/setcover.cjs mbooks_api:/app/sak-en-setcover.cjs
Q='const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});'
EMAIL=$(docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("select u.email from books b join users u on u.id=b.created_by where b.slug=$1",["sakhtar-ra-besaz"]);process.stdout.write(r.rows[0].email);await c.end()})')
[ -n "$EMAIL" ] || { echo no-owner; exit 1; }
D=/tmp/sak-en-up/$s
docker exec mbooks_api node dist/import-book.js --slug $s --type textbook-en --data $D --owner-email "$EMAIL" --fonts $D/fonts --covers $D/covers --assets $D/pictures 2>&1 | grep -v "@" | tail -8
docker exec mbooks_api node sak-en-setcover.cjs $s $D/covers/$s-cover-v1.jpg inpage
docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("update books set visibility=$1 where slug=$2 returning slug,visibility,type",["public",process.argv[1]]);console.log(r.rows);const t=await c.query("select b.slug, data->>$1 as open, data->>$2 as inpage, data->>$3 as lang, data->>$4 as crawlers from book_settings bs join books b on b.id=bs.book_id where b.slug in ($5,$6)",["open","coverInPage","lang","crawlers",process.argv[1],"sakhtar-ra-besaz"]);console.log(t.rows);await c.end()})' "$s"
docker exec mbooks_api rm -f /app/sak-en-setcover.cjs
docker exec mbooks_api node dist/publish-cli.js $s 2>&1 | tail -3

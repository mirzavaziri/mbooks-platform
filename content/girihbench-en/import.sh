# runs on Arvan: bash /tmp/girih-en-import.sh   (data in /tmp/girih-en-up.tgz)
set -e
s=girihbench-en
cd /tmp && rm -rf girih-en-up && mkdir girih-en-up && tar -C girih-en-up -xzf girih-en-up.tgz
docker exec mbooks_api rm -rf /tmp/girih-en-up; docker cp /tmp/girih-en-up mbooks_api:/tmp/girih-en-up
docker cp ~/mbooks-platform/importer/setcover.cjs mbooks_api:/app/girih-setcover.cjs
EMAIL=$(docker exec mbooks_api node -e '
const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});c.connect().then(async()=>{const r=await c.query("select u.email from books b join users u on u.id=b.created_by where b.slug=$1",["girihbench"]);process.stdout.write(r.rows[0].email);await c.end()})')
[ -n "$EMAIL" ] || { echo no-owner; exit 1; }
[ -f ~/EducationMarket/mbooks/$s/index.html ] && cp ~/EducationMarket/mbooks/$s/index.html ~/mbooks-backup-$s-$(date +%Y%m%d%H%M).html || true
docker exec mbooks_api node dist/import-book.js --slug $s --type textbook-en --data /tmp/girih-en-up/$s --owner-email "$EMAIL" --fonts /tmp/girih-en-up/$s/fonts --covers /tmp/girih-en-up/$s/covers 2>&1 | grep -v -i "@" | tail -8
docker exec mbooks_api node girih-setcover.cjs $s /tmp/girih-en-up/$s/covers/$s-cover-v1.jpg inpage
docker exec mbooks_api node -e '
const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});c.connect().then(async()=>{const r=await c.query("update books set visibility=$1 where slug=$2 returning slug,visibility,type",["public",process.argv[1]]);console.log(r.rows);const s=await c.query("select data->>$1 as open, data->>$2 as inpage, data->>$4 as crawlers, data->>$5 as lang from book_settings bs join books b on b.id=bs.book_id where b.slug=$3",["open","coverInPage",process.argv[1],"crawlers","lang"]);console.log(s.rows);await c.end()})' "$s"
docker exec mbooks_api node dist/publish-cli.js $s 2>&1 | tail -3
docker exec mbooks_api rm -f /app/girih-setcover.cjs

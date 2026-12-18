# runs on Arvan: bash /tmp/pupils-import.sh   (data in /tmp/pupils-up.tgz)
set -e
s=arithland-manifesto-pupils
cd /tmp && rm -rf pupils-up && mkdir pupils-up && tar -C pupils-up -xzf pupils-up.tgz
docker exec mbooks_api rm -rf /tmp/pupils-up; docker cp /tmp/pupils-up mbooks_api:/tmp/pupils-up
docker cp ~/mbooks-platform/importer/setcover.cjs mbooks_api:/app/pupils-setcover.cjs
q() { docker exec mbooks_api node -e '
const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});c.connect().then(async()=>{const r=await c.query(process.argv[1],[process.argv[2]]);process.stdout.write(String(Object.values(r.rows[0]||{})[0]||""));await c.end()})' "$1" "$2"; }
EMAIL=$(q "select u.email from books b join users u on u.id=b.created_by where b.slug=\$1" behtar-biamooz)
TYPE=$(q "select type from books where slug=\$1" behtar-biamooz)
[ -n "$EMAIL" ] || { echo no-owner; exit 1; }
echo "type=$TYPE"
[ -f ~/EducationMarket/mbooks/$s/index.html ] && cp ~/EducationMarket/mbooks/$s/index.html ~/mbooks-backup-$s-$(date +%Y%m%d%H%M).html || true
docker exec mbooks_api node dist/import-book.js --slug $s --type "$TYPE" --data /tmp/pupils-up/$s --owner-email "$EMAIL" --fonts /tmp/pupils-up/$s/fonts --covers /tmp/pupils-up/$s/covers 2>&1 | grep -v -i "@" | tail -8
docker exec mbooks_api node pupils-setcover.cjs $s /tmp/pupils-up/$s/covers/$s-cover-v1.jpg inpage
docker exec mbooks_api node -e '
const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});c.connect().then(async()=>{const r=await c.query("update books set visibility=$1 where slug=$2 returning slug,visibility,type",["public",process.argv[1]]);console.log(r.rows);const s=await c.query("select data->>$1 as open, data->>$2 as inpage, data->>$4 as lang from book_settings bs join books b on b.id=bs.book_id where b.slug=$3",["open","coverInPage",process.argv[1],"lang"]);console.log(s.rows);await c.end()})' "$s"
docker exec mbooks_api node dist/publish-cli.js $s 2>&1 | tail -3
docker exec mbooks_api rm -f /app/pupils-setcover.cjs

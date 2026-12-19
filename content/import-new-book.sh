# runs ON ARVAN: bash /tmp/nb-import.sh SLUG OWNER_SLUG   (/tmp/SLUG-up.tgz holds SLUG/{blocks,sections,settings,pictures,covers}); public; sign-in unless the settings say open
set -e
s=$1; o=$2
cd /tmp && rm -rf nb-up-$s && mkdir nb-up-$s && tar -C nb-up-$s -xzf $s-up.tgz
sudo docker exec mbooks_api rm -rf /tmp/nb-up-$s; sudo docker cp -q /tmp/nb-up-$s mbooks_api:/tmp/nb-up-$s
sudo docker cp -q ~/mbooks-platform/importer/setcover.cjs mbooks_api:/app/nb-setcover.cjs
Q='const {Client}=require("pg");const c=new Client({connectionString:process.env.DATABASE_URL});'
EMAIL=$(sudo docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("select u.email from books b join users u on u.id=b.created_by where b.slug=$1",[process.argv[1]]);process.stdout.write(r.rows[0].email);await c.end()})' $o)
[ -n "$EMAIL" ] || { echo no-owner; exit 1; }
D=/tmp/nb-up-$s/$s
sudo docker exec mbooks_api node dist/import-book.js --slug $s --type textbook-fa --data $D --owner-email "$EMAIL" --assets $D/pictures 2>&1 | grep -v "@" | tail -8
sudo docker exec mbooks_api node nb-setcover.cjs $s $D/covers/$s-cover-v1.jpg inpage
sudo docker exec mbooks_api node -e "$Q"'c.connect().then(async()=>{const r=await c.query("update books set visibility=$1 where slug=$2 returning slug,visibility,type",["public",process.argv[1]]);console.log(r.rows);await c.end()})' "$s"
sudo docker exec mbooks_api rm -f /app/nb-setcover.cjs
sudo docker exec mbooks_api node dist/publish-cli.js $s 2>&1 | tail -3

// node setcover.js <slug> <image file> [inpage]  — adds the image as a book asset (unique filename) and sets it as the cover
const {Client}=require('pg');const fs=require('fs');const path=require('path');const crypto=require('crypto');
const [slug,file,inpage]=process.argv.slice(2);
const DATA=process.env.MBOOKS_DATA_DIR||'/data/mbooks';
(async()=>{const c=new Client({connectionString:process.env.DATABASE_URL});await c.connect();
const b=(await c.query('select id,created_by from books where slug=$1',[slug])).rows[0]; if(!b) throw new Error('no book '+slug);
const fn=path.basename(file);
let id=(await c.query('select id from assets where book_id=$1 and filename=$2 and deleted_at is null limit 1',[b.id,fn])).rows[0]?.id;
if(!id){id=crypto.randomUUID();const dir=path.join(DATA,'books',b.id,'assets');fs.mkdirSync(dir,{recursive:true});const dest=path.join(dir,id+'.jpg');fs.copyFileSync(file,dest);
await c.query('insert into assets (id,book_id,filename,content_type,byte_size,storage_path,uploaded_by) values ($1,$2,$3,$4,$5,$6,$7)',[id,b.id,fn,'image/jpeg',fs.statSync(file).size,dest,b.created_by]);}
const s=(await c.query('select data from book_settings where book_id=$1',[b.id])).rows[0].data;
const old=s.cover; s.cover=id; if(inpage==='inpage') s.coverInPage=true;
await c.query('update book_settings set data=$1 where book_id=$2',[s,b.id]);
console.log(slug,'cover',old||'-','->',id);await c.end();})().catch(e=>{console.error(e.message);process.exit(1)});

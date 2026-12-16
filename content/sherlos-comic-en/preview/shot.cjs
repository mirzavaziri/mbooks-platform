const {chromium}=require('/root/.npm/_npx/e41f203b7505f1fb/node_modules/playwright');
(async()=>{const b=await chromium.launch();
for (const [vw,vh,tag] of [[1300,1500,'desktop'],[390,844,'phone']]){
const p=await b.newPage({viewport:{width:vw,height:vh}});
const bad=[];p.on('requestfailed',r=>{if(!r.url().includes('mathjax'))bad.push(r.url())});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1500);
await p.screenshot({path:`shots/${tag}-1-cover.png`});
for (const [id,n] of [['sec-s01','2-ep0'],['scm-01-p4-lettered','3-ep1-bubbles'],['sec-s04','4-ep3'],['scm-03-p2-lettered','5-ep3-p2'],['scm-07-06a','6-ep7-end']]){
 await p.evaluate(i=>{(document.getElementById(i)||[...document.images].find(m=>m.src.includes(i))).scrollIntoView()},id);await p.waitForTimeout(400);await p.screenshot({path:`shots/${tag}-${n}.png`});}
const imgs=await p.evaluate(()=>[...document.images].filter(i=>!i.complete||i.naturalWidth==0).map(i=>i.src));
const fonts=await p.evaluate(async()=>{await document.fonts.ready;return [...document.fonts].map(f=>f.family+' '+f.weight+' '+f.style+' '+f.status)});
console.log(tag,'broken imgs',imgs.length,'failed req',bad.length,bad.slice(0,3),fonts.join(' | '));
await p.close();}
await b.close();})();

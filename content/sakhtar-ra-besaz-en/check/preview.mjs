import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
const D='/root/mbooks-platform/api/dist/publish/', C='/root/mbooks-platform/content/sakhtar-ra-besaz-en/', F='/root/review-s1/hmq-en/mbooks/fonts/';
const {renderBlock}=await import(D+'blocks.js'),{renderPage}=await import(D+'page.js'),{renderInline}=await import(D+'inline.js'),{buildNumbering,localDigits}=await import(D+'numbering.js');
const X=process.argv[2];
const settings=JSON.parse(readFileSync(X+'/settings/book.json'));
const sections=readdirSync(X+'/sections').map(f=>JSON.parse(readFileSync(X+'/sections/'+f))).sort((a,b)=>a.order-b.order);
const by=new Map(); for(const f of readdirSync(X+'/blocks')){const b=JSON.parse(readFileSync(X+'/blocks/'+f)); if(!by.has(b.section))by.set(b.section,[]); by.get(b.section).push(b)}
for(const l of by.values()) l.sort((a,b)=>a.order-b.order);
const b64=(p,t)=>`data:${t};base64,`+readFileSync(p).toString('base64');
const resolveAsset=r=>{const n=r.replace(/^local:/,'').replace(/\.svg$/,''),s=C+'figures/'+n+'.svg'; return {url:existsSync(s)?b64(s,'image/svg+xml'):b64(C+'portraits/'+n+'.jpg','image/jpeg')}};
const numbering=buildNumbering(sections,by,'en',undefined), glossary=new Map((settings.glossary??[]).map(g=>[g.key,g]));
const ctx={numbering,glossary,unresolvedRefs:new Set(),resolveAsset,fnNext:{n:0}};
let last='',parts=[],toc='<ul>';
for(const s of sections){ if(process.argv[4]&&!new RegExp(process.argv[4]).test(s.chapter))continue; if(s.chapter!==last){parts.push(`<h1 class="chapter">${renderInline(s.chapter,ctx)}</h1>`);last=s.chapter}
 const t=(s.num?localDigits(s.num,'en')+' ':'')+renderInline(s.title,ctx); toc+=`<li><a href="#sec-${s.id}">${t}</a></li>`;
 if(s.num)parts.push(`<h2 class="section" id="sec-${s.id}">${t}</h2>`);
 for(const b of by.get(s.id)??[])parts.push(renderBlock(b,{ctx,lang:'en',resolveAsset})) }
let h=renderPage({lang:'en',direction:'ltr',title:settings.title,subtitle:settings.subtitle,authors:settings.authors,affiliation:settings.affiliation,align:settings.align,fonts:settings.fonts.map(f=>({...f,family:f.name,url:b64(F+f.asset+'.woff2','font/woff2')})),bodyFont:'EB Garamond'},toc+'</ul>',parts.join('\n'),'');
h=h.replace(/\/vendor\/fonts\/([\w-]+\.woff2)/g,(m,f)=>{try{return b64(F+f,'font/woff2')}catch{return m}});
const mj=readFileSync('/root/mbooks-platform/studio/vendor/mathjax-tex-svg.js','utf8').replace(/<\/script/gi,'<\\/script');
{const a='(function(){var s=document.createElement("script");s.src="/vendor/mathjax-tex-svg.js";s.async=true;document.head.appendChild(s);})();'; if(!h.includes(a))throw 1; h=h.replace(a,''); const k=h.lastIndexOf('</body>'); h=h.slice(0,k)+'<script>'+mj+'</script>'+h.slice(k)}
writeFileSync(process.argv[3],h);
console.log(h.length,'unresolved',[...ctx.unresolvedRefs],'left',[...new Set(h.match(/(?:src|href)="\/[^"]*"/g)??[])]);

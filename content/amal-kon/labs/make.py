#!/usr/bin/env python3
"""make.py : puts the shared shell (heading, style, group library, Persian digits) around each X.body.html -> X.html. Title and opening text come from the book itself."""
import glob,os,re
D=os.path.dirname(os.path.abspath(__file__)); S=''.join(open(f).read()+'\n' for f in sorted(glob.glob(D+'/../src/*.md')))
src=open(os.path.join(D,'..','..','shomordaniha','labs','make.py')).read(); obs=re.search(r"<script>\n\(function\(\)\{\{var r=.*?</script>",src,re.S).group(0).replace('{{','{').replace('}}','}')
css=re.search(r'<style>\n(.*?)</style>',src,re.S).group(1).replace('{{','{').replace('}}','}')+'''#{ID} .tw{overflow-x:auto;direction:ltr;margin:.6rem 0}
#{ID} table.ct{border-collapse:separate;border-spacing:2px;width:auto;margin:0 auto;direction:ltr;font-size:.86rem}
#{ID} table.ct th,#{ID} table.ct td{padding:.2rem .35rem;border:0;text-align:center;min-width:1.7em;white-space:nowrap;letter-spacing:0}
#{ID} table.ct td{color:#1f2a44;border-radius:3px}
#{ID} table.big{font-size:1.15rem}
#{ID} button.cell{background:transparent;color:#1f2a44;border:0;width:2.6em;height:2.2em;padding:0}
#{ID} .set{direction:ltr;unicode-bidi:isolate}
#{ID} .chip{display:inline-block;color:#1f2a44;border-radius:5px;padding:.05rem .45rem;margin:.15rem}
#{ID} .two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1rem}
#{ID} .two>div{min-width:0}
#{ID} label{max-width:100%;min-width:0}
#{ID} select{max-width:min(100%,17rem)}
#{ID} .inf{padding-inline-start:1.2rem;font-size:.95rem}
'''
for f in sorted(glob.glob(D+'/*.body.html')):
    i=os.path.basename(f)[:-10]; m=re.search(r'^::: آزمایشگاه #'+i+r' «(.*?)»\n(.*?)\n:::',S,re.M|re.S); b=open(f).read().strip().replace('LAB_ID',i)
    lib=open(D+'/groups.js').read() if 'G.' in b else next(l for l in open(D+'/groups.js') if l.startswith('var PAL')) if 'PAL' in b else ''
    b=b.replace('<script>(function(){','<script>(function(){'+lib,1)
    open(f'{D}/{i}.html','w').write(f'<div class="lab" id="{i}">\n<div class="lab-head"><span class="lab-kicker">آزمایشگاه تعاملی</span><h3>{m[1]}</h3></div>\n<style>\n{css.replace("{ID}",i)}</style>\n<p>{m[2]}</p>\n<div data-lab-body>\n{b}\n</div>\n{obs.replace("{ID}",i)}\n</div>\n'); print(i,os.path.getsize(f'{D}/{i}.html'))

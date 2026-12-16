#!/usr/bin/env python3
"""make.py SHOM.json [OUT] : puts the common shell (heading, style) around each lab body of the Persian edition: X.body.html -> X.html.
X = block id of the lab; the title and the opening text are those of the block itself (SHOM.json = a dump of the live book), so they live in one place only.
The digits that the scripts write are turned into Persian digits by the small observer at the end, whatever the script prints."""
import sys, glob, os, re, json
D = os.path.dirname(os.path.abspath(__file__)); B = {b['id']: b['fields'] for b in json.load(open(sys.argv[1]))['blocks'] if b['type'] == 'lab'}
for f in sorted(glob.glob(D + '/*.body.html')):
    i = os.path.basename(f)[:-10]; ID = 'lab-' + i; t = B[i]; esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
    intro = re.sub(r'\$([^$]+)\$', r'\\(\1\\)', esc(t['body']))
    open(f'{D}/{i}.html', 'w').write(f'''<div class="lab" id="{ID}">
<div class="lab-head"><span class="lab-kicker">آزمایشگاه تعاملی</span><h3>{esc(t['title'])}</h3></div>
<style>
#{ID} [hidden]{{display:none!important}}
#{ID} .row{{display:flex;flex-wrap:wrap;gap:.5rem .9rem;align-items:center;margin:.5rem 0}}
#{ID} button{{font:inherit;padding:.25rem .8rem;border:1px solid var(--clay);border-radius:4px;background:var(--clay);color:#fff;cursor:pointer}}
#{ID} button:disabled{{opacity:.45;cursor:default}}
#{ID} input,#{ID} select{{font:inherit;padding:.2rem .4rem;border:1px solid var(--rule);border-radius:3px;background:var(--paper,#fff);color:var(--ink)}}
#{ID} input.num{{width:4.5em;direction:ltr}}
#{ID} svg[data-k]{{width:100%;max-width:560px;height:auto;display:block;margin:.6rem auto;touch-action:manipulation;direction:ltr}}
#{ID} svg[data-k] text{{font-family:inherit;fill:var(--ink)}}
#{ID} .out{{margin:.4rem 0}}
#{ID} .mono{{direction:ltr;text-align:left;font-size:.9rem;max-height:15rem;overflow:auto;line-height:1.8;word-spacing:.35em;overflow-wrap:anywhere}}
</style>
<p>{intro}</p>
<div data-lab-body>
{open(f).read().replace('LAB_ID', ID).strip()}
</div>
<script>
(function(){{var r=document.querySelector("#{ID} [data-lab-body]");if(!r)return;var F="۰۱۲۳۴۵۶۷۸۹";
function c(s){{return s.replace(/[0-9]/g,function(d){{return F[+d];}});}}
function walk(n){{if(n.nodeType===3){{if(/[0-9]/.test(n.data))n.data=c(n.data);return;}}if(n.nodeType!==1||/^(script|style|mjx-container)$/i.test(n.nodeName)||n.hasAttribute("data-tex"))return;
var a=n.getAttribute("aria-label");if(a&&/[0-9]/.test(a))n.setAttribute("aria-label",c(a));for(var k=n.firstChild;k;k=k.nextSibling)walk(k);}}
walk(r);new MutationObserver(function(l){{l.forEach(function(m){{var t=m.target.closest?m.target:m.target.parentElement;if(!t||t.closest("mjx-container,[data-tex]"))return;if(m.type==="characterData")walk(m.target);else m.addedNodes.forEach(walk);}});}}).observe(r,{{childList:true,characterData:true,subtree:true}});}})();
</script>
</div>
'''); print(i, os.path.getsize(f'{D}/{i}.html'))

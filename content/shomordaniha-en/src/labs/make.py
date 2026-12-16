#!/usr/bin/env python3
"""Puts the common shell (heading, style, helpers) around each lab body in this folder: X.body.html -> X.html.
X = block id of the lab. Title and opening text come from en/en-PART.md, so they live in one place only."""
import sys, glob, os, re
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../tools')
from ccmd import *
txt = {}
for f in glob.glob(SRC + '/en/en-*.md'):
    for b in parse(open(f).read())['blocks']:
        if b['type'] == 'lab': txt[b['id']] = b['fields']
for f in sorted(glob.glob(D + '/*.body.html')):
    i = os.path.basename(f)[:-10]; ID = 'lab-' + i; t = txt[i]; esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
    intro = re.sub(r'\$([^$]+)\$', r'\\(\1\\)', esc(t['body']))
    out = f'''<div class="lab" id="{ID}">
<div class="lab-head"><span class="lab-kicker">Interactive lab</span><h3>{esc(t['title'])}</h3></div>
<style>
#{ID} [hidden]{{display:none!important}}
#{ID} .row{{display:flex;flex-wrap:wrap;gap:.5rem .9rem;align-items:center;margin:.5rem 0}}
#{ID} button{{font:inherit;padding:.25rem .8rem;border:1px solid var(--clay);border-radius:4px;background:var(--clay);color:#fff;cursor:pointer}}
#{ID} button:disabled{{opacity:.45;cursor:default}}
#{ID} input,#{ID} select{{font:inherit;padding:.2rem .4rem;border:1px solid var(--rule);border-radius:3px;background:var(--paper,#fff);color:var(--ink)}}
#{ID} input[type=number]{{width:4.5em}}
#{ID} svg[data-k]{{width:100%;max-width:560px;height:auto;display:block;margin:.6rem auto;touch-action:manipulation}}
#{ID} svg[data-k] text{{font-family:sans-serif;fill:var(--ink)}}
#{ID} .out,#{ID} input{{font-variant-numeric:lining-nums tabular-nums}}
#{ID} .out{{margin:.4rem 0}}
#{ID} .mono{{font-family:ui-monospace,monospace;font-size:.85rem;max-height:15rem;overflow:auto;line-height:1.6}}
</style>
<p>{intro}</p>
{open(f).read().replace('LAB_ID', ID).strip()}
</div>
'''
    open(f'{D}/{i}.html', 'w').write(out); print(i, len(out))

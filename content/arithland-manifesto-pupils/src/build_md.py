#!/usr/bin/env python3
"""«مانیفست آریث‌لند برای دانش‌آموزان» (owner approved 2026-12-18): src/pupils-fa.md → author format of
importer/book-md-to-export.py. One section per «## » part, anchors mpu-CC-PPP for every paragraph and item
heading. usage: build_md.py > arithland-manifesto-pupils-mbooks.md"""
import os, re
src = open(os.path.join(os.path.dirname(__file__), 'pupils-fa.md'), encoding='utf8').read()
out = ['# مانیفست آریث‌لند برای دانش‌آموزان', '', 'نویسنده: مجید میرزاوزیری', '']
sec = para = 0
for line in src.split('\n'):
    line = line.rstrip()
    if not line or line.startswith('# '):
        continue
    if line.startswith('## '):
        sec += 1; para = 0; t = line[3:].strip()
        out += ['#! ' + t, '## ' + t, '']
        continue
    para += 1; aid = 'mpu-%02d-%03d' % (sec, para)
    m = re.match(r'^#{3,4} (.*)$', line)
    out.append('⟦%s⟧%s⟦/⟧' % (aid, '**%s**' % m.group(1).strip() if m else line))
print('\n'.join(out))

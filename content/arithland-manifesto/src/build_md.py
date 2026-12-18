#!/usr/bin/env python3
"""«مانیفست آریث‌لند» (owner, 2026-12-18): src/manifesto-fa.md (the edited book) → the author format
of importer/book-md-to-export.py. Every paragraph and item heading gets its own anchor man-CC-PPP
(CC = section, PPP = paragraph), so the site can link to the exact place it applies. The constitution's
articles get stable anchors man-CC-a01 … man-CC-a14, its preamble man-CC-pre, the address note
man-CC-msc. usage: build_md.py > arithland-manifesto-mbooks.md"""
import re, sys, os
src = open(os.path.join(os.path.dirname(__file__), 'manifesto-fa.md'), encoding='utf8').read()
FA = '۰۱۲۳۴۵۶۷۸۹'
latin = lambda s: s.translate(str.maketrans(FA, '0123456789'))
out = ['# مانیفست آریث‌لند', '', 'نوشته‌هایی از سی سال آموزش ریاضی، و قانون اساسی آریث‌لند', '', 'نویسنده: مجید میرزاوزیری', '']
sec = 0; para = 0; part = None; in_const = False; started = False
def anchor(tag=None):
    global para
    if tag:
        return 'man-%02d-%s' % (sec, tag)
    para += 1
    return 'man-%02d-%03d' % (sec, para)
def new_section(title):
    global sec, para
    sec += 1; para = 0
    out.append('#! ' + part); out.append('## ' + title); out.append('')
for line in src.split('\n'):
    line = line.rstrip()
    if line.startswith('# '):
        title = line[2:].strip()
        if title == 'مانیفست آریث‌لند':
            continue
        started = True
        part = title
        in_const = title == 'قانون اساسی آریث‌لند'
        if in_const:
            new_section('قانون اساسی آریث‌لند')
        continue
    if not started or not line:
        continue
    if line.startswith('## '):
        new_section(line[3:].strip())
        continue
    m = re.match(r'^#{3,4} (.*)$', line)
    if m:
        h = m.group(1).strip()
        tag = None
        if in_const:
            a = re.match(r'^ماده‌ی ([۰-۹]+)\.', h)
            tag = 'a%02d' % int(latin(a.group(1))) if a else ('pre' if h == 'مقدمه' else ('msc' if h.startswith('نشانی‌ها') else None))
        out.append('⟦%s⟧**%s**⟦/⟧' % (anchor(tag), h))
        continue
    out.append('⟦%s⟧%s⟦/⟧' % (anchor(), line))
print('\n'.join(out))

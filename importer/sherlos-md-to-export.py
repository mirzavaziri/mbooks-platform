#!/usr/bin/env python3
"""Converts the author-format sources of «ماجراهای شرلوز هلمک» (content/sherlos-fa,
content/sherlos-en, built by content/sherlos-en/to-author-md.py) into studio export
folders that api/src/import-book.ts loads: <out>/settings/book.json, sections/*.json,
blocks/*.json (+ fonts/ for the English edition).

One section per case. «### » lines become heading blocks; every ⟦sh-CC-PPP⟧…⟦/⟧ paragraph
becomes a paragraph block whose `anchor` is that id, so /sherlos-fa/#sh-05-009 and
/sherlos-en/#sh-05-009 open the same paragraph in either language. Each case starts with
a one-line link to the same case in the other edition.

usage: sherlos-md-to-export.py <fa|en> <content dir> <out dir> [<EB Garamond woff2 dir>]
"""
import json
import os
import re
import shutil
import sys

LANG, CONTENT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FONTS = sys.argv[4] if len(sys.argv) > 4 else None
SRC = os.path.join(CONTENT, 'sherlos-%s' % LANG, 'sherlos-%s-mbooks.md' % LANG)
OTHER = 'sherlos-en' if LANG == 'fa' else 'sherlos-fa'
HOST = 'https://mbooks.arith.land'

text = open(SRC, encoding='utf8').read()
text = re.sub(r'\[یادداشت برای بارگذاری‌کننده.*?\[پایان یادداشت\]\n', '', text, flags=re.S)

# case start anchor -> comic episode anchor (content/sherlos-comic-fa/comic-map.json)
_cm = os.path.join(CONTENT, 'sherlos-comic-fa', 'comic-map.json')
COMIC = json.load(open(_cm, encoding='utf8')) if os.path.exists(_cm) else {}

sections, blocks = [], []
order = [0]


def new_section(title):
    sid = 's%02d' % (len(sections) + 1)
    sections.append({'id': sid, 'chapter': title, 'title': title, 'num': '', 'order': (len(sections) + 1) * 10,
                     'status': 'final', 'notes': ''})
    order[0] = 0
    return sid


def add_block(sid, typ, fields):
    order[0] += 10
    blocks.append({'id': 'b%05d' % (len(blocks) + 1), 'section': sid, 'type': typ, 'order': order[0], 'fields': fields})


sid = None
first_anchor_pending = None
for line in text.split('\n'):
    line = line.rstrip()
    if not line or line == '[متن]' or line.startswith('# ') or line.startswith('نویسنده:') \
            or line.startswith('Author:') or line in ('به همراه دکتر وان جاتسون', 'with Dr Wohn Jatson'):
        continue
    if line.startswith('## '):
        title = line[3:].strip()
        sid = new_section(title)
        first_anchor_pending = sid
        continue
    if line.startswith('### '):
        h = re.sub(r'^[0-9۰-۹]+\.[0-9۰-۹]+\s+', '', line[4:].strip())
        add_block(sid, 'heading', {'title': h})
        continue
    m = re.match(r'^⟦(sh-[0-9]+-[0-9a-z]+)⟧(.*)⟦/⟧$', line)
    if not m:
        raise SystemExit('unparsed line: ' + line[:80])
    aid, body = m.group(1), m.group(2)
    if re.match(r'^[-+]\s', body):
        body = '\u200f' + body  # the author's dialogue mark, not a list bullet
    if first_anchor_pending and aid != 'sh-00-ded':
        # the same case in the other language, at the top of each case / the introduction
        label = 'این پرونده به انگلیسی' if LANG == 'fa' else 'This case in Persian'
        if aid == 'sh-00-001':
            label = 'این کتاب به انگلیسی' if LANG == 'fa' else 'This book in Persian'
        add_block(sid, 'paragraph', {'text': '*[%s](%s/%s/#%s)*' % (label, HOST, OTHER, aid)})
        if aid in COMIC:  # the same case in the comic edition (Persian only)
            clabel = 'این پرونده به زبان کمیک' if LANG == 'fa' else 'This case as a comic (in Persian)'
            add_block(sid, 'paragraph', {'text': '*[%s](%s/sherlos-comic-fa/#%s)*' % (clabel, HOST, COMIC[aid])})
        first_anchor_pending = None
    add_block(sid, 'paragraph', {'text': body, 'anchor': aid})

if os.path.exists(OUT):
    shutil.rmtree(OUT)
for d in ('settings', 'sections', 'blocks', 'assets', 'fonts', 'covers'):
    os.makedirs(os.path.join(OUT, d))
for s in sections:
    json.dump(s, open(os.path.join(OUT, 'sections', s['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
for b in blocks:
    json.dump(b, open(os.path.join(OUT, 'blocks', b['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)

if LANG == 'fa':
    settings = {
        'title': 'ماجراهای شرلوز هلمک',
        'subtitle': 'به همراه دکتر وان جاتسون',
        'authors': ['مجید میرزاوزیری'],
        'description': 'ماجراهای شرلوز هلمک به همراه دکتر وان جاتسون، پرونده‌های معمایی ریاضی، نوشته‌ی مجید میرزاوزیری. خواندن آن رایگان است.',
        'lang': 'fa', 'direction': 'rtl', 'open': True,
    }
else:
    settings = {
        'title': 'The Adventures of Sherlos Holmeck',
        'subtitle': 'with Dr Wohn Jatson',
        'authors': ['Madjid Mirzavaziri'],
        'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
        'description': 'The Adventures of Sherlos Holmeck, with Dr Wohn Jatson: mathematical mystery cases by Madjid Mirzavaziri. Free to read online.',
        'lang': 'en', 'direction': 'ltr', 'fiction': True, 'open': True,
        'bodyFont': 'EB Garamond',
        'fonts': [
            {'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'},
            {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
            {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'},
            {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'},
        ],
    }
    for f in os.listdir(FONTS):
        shutil.copy(os.path.join(FONTS, f), os.path.join(OUT, 'fonts', f))
# the library-family cover (content/sherlos-xx/cover/sherlos-xx-cover-v1.jpg, set 2026-12-10)
_cov = os.path.join(CONTENT, 'sherlos-%s' % LANG, 'cover', 'sherlos-%s-cover-v1.jpg' % LANG)
if os.path.exists(_cov):
    shutil.copy(_cov, os.path.join(OUT, 'covers', os.path.basename(_cov)))
    settings['cover'] = 'sherlos-%s-cover-v1' % LANG
    settings['coverInPage'] = True
json.dump(settings, open(os.path.join(OUT, 'settings', 'book.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
anchors = sum(1 for b in blocks if b['fields'].get('anchor'))
print('sections', len(sections), 'blocks', len(blocks), 'anchors', anchors)

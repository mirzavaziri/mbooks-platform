#!/usr/bin/env python3
"""Converts «سیصد و یازده» / Three Hundred and Eleven (content/three-hundred-eleven-{fa,en},
built from the author's XePersian LaTeX by review-side tex2md.py) into a studio export folder
that api/src/import-book.ts loads: <out>/settings/book.json, sections/*.json, blocks/*.json
(+ fonts/, covers/).

Source layout:
  ## <title>                       a new section (the preface, then one per chapter)
  ⟦t311-CC-PPP⟧{tag}text⟦/⟧        a paragraph block, anchor = id; tag is optional:
      {scroll}  a nonogram scroll (`…` code span)
      {display} a displayed list of numbers (`…`)
      {table}   a 4×4 word square, rows split by " // ", cells by " | " (reading order)
      {epigraph} the chapter's opening note, lines split by <br>, shown as a quotation
  t311-00-inv / t311-00-ded are the invocation and the dedication of the printed book
  ^[k] note                        the footnote of [^k] in the paragraph above
  □ □ □                             a scene break
Inline: ⟪…⟫ the black boxes of the printed book and ⟬x⟭ the hollow initials of the acrostic
are both drawn bold. A Persian line starting «- » is a dialogue mark, not a list item; an
English line starting «N. » (the clues of puzzle 81) is kept as text, not a list.
Each section opens with a link to the same place in the other edition.

usage: book311-md-to-export.py <settings.json> <source.md> <out dir> [<fonts dir>]
settings.json: book.json fields + _other, _otherLabel, _cover, optional _copyright.
"""
import json
import os
import re
import shutil
import sys

SETTINGS, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FONTS = sys.argv[4] if len(sys.argv) > 4 else None
HOST = 'https://mbooks.arith.land'
settings = json.load(open(SETTINGS, encoding='utf8'))
OTHER = settings.pop('_other')
OTHER_LABEL = settings.pop('_otherLabel')
COVER = settings.pop('_cover', None)
COPYRIGHT = settings.pop('_copyright', None)
LANG = settings.get('lang', 'fa')
base = os.path.dirname(os.path.abspath(SETTINGS))
FIGURES = {}  # "_figures": TSV anchor<TAB>image<TAB>alt; a captionless figure just before that paragraph
_fig = settings.pop('_figures', None)
if _fig:
    for row in open(os.path.join(base, _fig), encoding='utf8').read().splitlines():
        if row.strip() and not row.startswith('#'):
            a, img, alt = row.split('\t')[:3]
            FIGURES.setdefault(a, []).append((os.path.join(base, img), alt))
USED = []

sections, blocks = [], []
order = [0]


def new_section(title):
    sid = 's%02d' % (len(sections) + 1)
    sections.append({'id': sid, 'chapter': title, 'title': title, 'num': '',
                     'order': (len(sections) + 1) * 10, 'status': 'final', 'notes': ''})
    order[0] = 0
    return sid


def add_block(sid, typ, fields):
    order[0] += 10
    blocks.append({'id': 'b%05d' % (len(blocks) + 1), 'section': sid, 'type': typ,
                   'order': order[0], 'fields': fields})


def split_em(t):
    # the renderer applies *emphasis* to the text between $math$ spans separately,
    # so an italic span that contains math is closed before and reopened after it
    def em(m):
        inner = m.group(1)
        if '$' not in inner:
            return m.group(0)
        out = []
        for part in re.split(r'(\$[^$]*\$)', inner):
            if part.startswith('$') or not part.strip():
                out.append(part)
            else:
                lead = part[:len(part) - len(part.lstrip())]
                trail = part[len(part.rstrip()):]
                out.append(lead + '*' + part.strip() + '*' + trail)
        return ''.join(out)
    return re.sub(r'(?<!\*)\*(?!\*)([^*]+?)(?<!\*)\*(?!\*)', em, t)


def inline(t):
    t = re.sub(r'⟬(.)⟭\s?' if LANG == 'fa' else r'⟬(.)⟭', r'**\1**', t)  # fa: the tex converter put a space after the initial
    t = re.sub(r'⟪([^⟫]*)⟫', r'**\1**', t)
    return split_em(t)


lines = open(SRC, encoding='utf8').read().split('\n')
sid = None
link_pending = False
pending = None  # (sid, fields) of the last paragraph, waiting for its footnotes


def flush():
    global pending
    if pending:
        s, f, refs = pending
        if refs:
            notes = []
            for k in refs:
                if k not in f['_n']:
                    raise SystemExit('missing note %s in %s' % (k, f['anchor']))
                notes.append(inline(f['_n'][k]))
            f['notes'] = notes
        f.pop('_n')
        add_block(s, 'paragraph', f)
        pending = None


for line in lines:
    line = line.rstrip()
    if not line:
        continue
    if line.startswith('## '):
        flush()
        sid = new_section(line[3:].strip())
        link_pending = True
        continue
    if line.strip() == '□ □ □':
        flush()
        add_block(sid, 'paragraph', {'text': '<br>□ □ □<br>'})
        continue
    m = re.match(r'^\^\[(\d+)\]\s*(.*)$', line)
    if m:
        pending[1]['_n'][m.group(1)] = m.group(2)
        continue
    m = re.match(r'^⟦(t311-\d\d-[0-9a-z]{3})⟧(?:\{(\w+)\})?(.*)⟦/⟧$', line)
    if not m:
        raise SystemExit('unparsed line: ' + line[:100])
    flush()
    aid, tag, body = m.group(1), m.group(2), m.group(3)
    if link_pending:
        add_block(sid, 'paragraph', {'text': '*[%s](%s/%s/#%s)*' % (OTHER_LABEL, HOST, OTHER, aid)})
        if COPYRIGHT and len(sections) == 1:
            add_block(sid, 'paragraph', {'text': COPYRIGHT})
        link_pending = False
    for img, alt in FIGURES.pop(aid, []):
        add_block(sid, 'figure', {'image': 'local:' + os.path.splitext(os.path.basename(img))[0], 'alt': alt})
        USED.append(img)
    refs = re.findall(r'\[\^(\d+)\]', body)
    k = [0]

    def fn(mm):
        k[0] += 1
        return '⟦fn:%d⟧' % k[0]
    body = re.sub(r'\[\^\d+\]', fn, body)
    f = {'anchor': aid, '_n': {}}
    if tag == 'table':
        rows = [[inline(c.strip()) for c in r.split(' | ')] for r in body.split(' // ')]
        body = '\n'.join(['| ' + ' | '.join(rows[0]) + ' |', '|' + ' --- |' * len(rows[0])] +
                         ['| ' + ' | '.join(r) + ' |' for r in rows[1:]])
    elif tag == 'epigraph':
        body = '> ' + body
        if LANG == 'en':
            f['verse'] = True  # italic
    if tag != 'table':
        body = inline(body)
        if LANG == 'fa' and re.match(r'^[-+]\s', body):
            body = '\u200f' + body
        if LANG == 'en' and re.match(r'^\d+\.\s', body):
            body = re.sub(r'^(\d+)\.', '\\1\u2060.', body)
    f['text'] = body
    pending = (sid, f, refs)
flush()

if os.path.exists(OUT):
    shutil.rmtree(OUT)
for d in ('settings', 'sections', 'blocks', 'assets', 'fonts', 'covers'):
    os.makedirs(os.path.join(OUT, d))
for s in sections:
    json.dump(s, open(os.path.join(OUT, 'sections', s['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
for b in blocks:
    json.dump(b, open(os.path.join(OUT, 'blocks', b['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
if FIGURES:
    raise SystemExit('figures with no such anchor: ' + ', '.join(FIGURES))
for img in USED:
    shutil.copy(img, os.path.join(OUT, 'assets', os.path.basename(img)))
if COVER:
    shutil.copy(os.path.join(base, COVER), os.path.join(OUT, 'covers', os.path.basename(COVER)))
if FONTS:
    for fn_ in os.listdir(FONTS):
        shutil.copy(os.path.join(FONTS, fn_), os.path.join(OUT, 'fonts', fn_))
json.dump(settings, open(os.path.join(OUT, 'settings', 'book.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
anchors = sum(1 for b in blocks if b['fields'].get('anchor'))
notes = sum(len(b['fields'].get('notes', [])) for b in blocks)
print('sections', len(sections), 'blocks', len(blocks), 'anchors', anchors, 'notes', notes)

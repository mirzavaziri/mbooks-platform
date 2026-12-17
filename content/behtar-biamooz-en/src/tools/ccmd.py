"""Reader/writer of the keyed author-markdown used for "Teach Better, Learn Better!".
See ../NOTES.md section 1. One file = one part of the book; every block keeps its database id."""
import json, os, re
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# fields that are data, not prose: they sit in the JSON on the ::: line and stay as they are
LOCKED = ['label', 'of', 'image', 'width', 'answer', 'tol', 'tags', 'lang', 'runnable', 'status']
ORDER = ['title', 'name', 'latin', 'years', 'bio', 'quote', 'qsource', 'credit', 'heading', 'body', 'text', 'author',
         'source', 'sol', 'hints', 'solution', 'prompt', 'why_label', 'why', 'more_label', 'more', 'reading',
         'caption', 'alt', 'paper', 'code']
PARTS = {'00': ['s-1'], **{f'{n:02d}': f's{n}-' for n in range(1, 11)}, '11': ['s-40']}
SKIP = ['html']   # the widget of a lab: labs/make.py

def raw():
    S = [json.loads(l) for l in open(SRC + '/raw/sections.jsonl')]
    B = [json.loads(l) for l in open(SRC + '/raw/blocks.jsonl')]
    by = {}
    for b in B: by.setdefault(b['section'], []).append(b)
    for v in by.values(): v.sort(key=lambda b: (b['order'], b['id']))
    return sorted(S, key=lambda s: s['order']), by

def part_sections(part, S):
    p = PARTS[part]
    return [s for s in S if (s['id'].startswith(p) if isinstance(p, str) else s['id'] in p)]

def dump(part, S, by):
    out, ch = [], None
    for s in part_sections(part, S):
        if s['chapter'] != ch: ch = s['chapter']; out.append(f'# {ch}\n')
        out.append(f"## {s['id']} | {s['num']} | {s['title']}\n")
        for b in by.get(s['id'], []):
            f = b['fields']
            lock = {k: f[k] for k in LOCKED if f.get(k) not in (None, '', [])}
            if b['type'] == 'exercise' and not f.get('answer'): lock.pop('tol', None)
            if b.get('style'): lock['style'] = b['style']
            out.append(f"::: {b['type']} {b['id']}" + (' ' + json.dumps(lock, ensure_ascii=False) if lock else ''))
            for k in f:
                assert k in LOCKED + ORDER + SKIP, k
            for k in ORDER:
                if f.get(k):
                    assert not re.search(r'(?m)^(::: |:::$|\+\+\+ )', f[k]), b['id']
                    out += [f'+++ {k}', f[k]]
            if b.get('voice') and b['voice'].get('caption'): out += ['+++ voice', b['voice']['caption']]
            out.append(':::\n')
    return '\n'.join(out)

def only(d, secs):
    """keeps the blocks and sections whose section id starts with one of secs (no secs: everything)"""
    if not secs: return d
    k = lambda i: any(i.startswith(s) for s in secs)
    return dict(sections=[s for s in d['sections'] if k(s['id'])], blocks=[b for b in d['blocks'] if k(b['section'])])

def parse(text):
    """-> {'sections': [{id,num,title,chapter}], 'blocks': [{id,type,section,lock,fields}]}"""
    ch = sec = None; S, B = [], []; cur = None; key = None
    for n, l in enumerate(text.split('\n'), 1):
        if cur is None:
            if l.startswith('# '): ch = l[2:].strip()
            elif l.startswith('## '):
                i, num, t = [x.strip() for x in l[3:].split('|', 2)]
                sec = i; S.append(dict(id=i, num=num, title=t, chapter=ch))
            elif l.startswith('::: '):
                m = re.match(r'::: (\S+) (\S+)(?: (\{.*\}))?\s*$', l)
                assert m, f'line {n}: bad block line: {l}'
                cur = dict(id=m[2], type=m[1], section=sec, lock=json.loads(m[3]) if m[3] else {}, fields={}); key = None
            elif l.strip() and not l.startswith('<!--'): raise SystemExit(f'line {n}: text outside a block: {l[:80]}')
        elif l.rstrip() == ':::':
            cur['fields'] = {k: '\n'.join(v) for k, v in cur['fields'].items()}; B.append(cur); cur = None
        elif l.startswith('+++ '):
            key = l[4:].strip(); assert key in ORDER + ['voice'] and key not in cur['fields'], f'line {n}: field {key}'
            cur['fields'][key] = []
        else:
            assert key, f'line {n}: text before the first +++ field in {cur["id"]}'
            cur['fields'][key].append(l)
    assert cur is None, 'unclosed block ' + str(cur and cur['id'])
    return dict(sections=S, blocks=B)

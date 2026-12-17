#!/usr/bin/env python3
"""raw/*.jsonl -> fa/fa-*.md, then proves that nothing was lost (parse back and compare every field)."""
from ccmd import *
S, by = raw(); tot = 0
for p in PARTS:
    t = dump(p, S, by); open(f'{SRC}/fa/fa-{p}.md', 'w').write(t)
    d = parse(t); want = [b for s in part_sections(p, S) for b in by.get(s['id'], [])]
    assert [b['id'] for b in d['blocks']] == [b['id'] for b in want]
    for a, b in zip(d['blocks'], want):
        back = {**a['fields'], **a['lock']}; v = back.pop('voice', ''); st = back.pop('style', None)
        src = {k: x for k, x in b['fields'].items() if x not in (None, '', []) and k not in SKIP}
        if b['type'] == 'exercise' and not src.get('answer'): src.pop('tol', None)
        assert back == src, (b['id'], back, src)
        assert v == ((b.get('voice') or {}).get('caption') or '') and (st or None) == (b.get('style') or None), (b['id'], v, st, b.get('voice'), b.get('style'))
    tot += len(want); print(p, len(d['sections']), 'sections', len(want), 'blocks', len(t.split()), 'words')
print('total', tot)

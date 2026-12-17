#!/usr/bin/env python3
"""English cover: the Persian one (content/_covers/family.py, behtar-biamooz) with English words."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H + '/../../_covers'); import family as F
def steps(d, cx, cy, r, ink, acc):   # the same staircase, rising to the right
    k = 5; s = r * 1.8 / k; a = cx - k * s / 2
    for i in range(k): d.rectangle([a + i * s + 6, cy + r - (i + 1) * s, a + (i + 1) * s - 6, cy + r], fill=(acc if i == k - 1 else ink))
    x = a + (k - 1) * s; d.ellipse([x + s * .2, cy + r - k * s - s * .7, x + s * .8, cy + r - k * s - s * .1], fill=acc)
F.BOOKS['behtar-biamooz-en'] = ('en', '#fff4e6', '#5c3d2e', '#2a9d8f', 'Teach Better, Learn\u00a0Better!', 'Ten Workshops on Effective Teaching', 'Madjid Mirzavaziri', steps)
F.draw('behtar-biamooz-en', H + '/behtar-biamooz-en-cover-v1.jpg')

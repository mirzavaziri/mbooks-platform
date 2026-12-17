#!/usr/bin/env python3
"""English cover: the Persian one (content/_covers/family.py, tabiee-bash) with English words, Latin digits and the sieve read from left to right."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H + '/../../_covers'); import family as F
def sieve(d, cx, cy, r, ink, acc):
    n = 6; s = r * 2 / n; P = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
    for k in range(1, 37):
        i, j = divmod(k - 1, n); x = cx + (j - n / 2 + .5) * s; y = cy + (i - n / 2 + .5) * s
        d.rounded_rectangle([x - s * .45, y - s * .45, x + s * .45, y + s * .45], 14, fill=(acc if k in P else ink))
        F.text(d, 'en', (x, y), str(k), F.font('en', 'b', int(s * .5)), '#ffffff' if k in P else '#c9cfd8')
F.BOOKS['tabiee-bash-en'] = ('en', '#eaf4f4', '#264653', '#e9c46a', 'Be Natural!', 'Elementary Number Theory', 'Madjid Mirzavaziri', sieve)
F.draw('tabiee-bash-en', H + '/tabiee-bash-en-cover-v1.jpg')

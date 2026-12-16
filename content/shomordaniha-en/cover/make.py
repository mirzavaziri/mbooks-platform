#!/usr/bin/env python3
"""English cover in the library's own style (content/_covers/family.py), with the colours and the motif that were meant for the Persian one."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H + '/../../_covers'); import family as F
F.fa = str; _f, _t = F.font, F.text   # Latin digits in the motif
F.font = lambda lang, w, s: _f('en', w, round(s * 1.2) if lang == 'fa' else s); F.text = lambda d, lang, xy, *a: _t(d, 'en', xy, *a)
F.BOOKS['shomordaniha-en'] = ('en', '#f1ecfa', '#3c2a6b', '#f28482', 'Count the Countables!', 'Enumerative Combinatorics', 'Madjid Mirzavaziri', F.m_pascal)
F.draw('shomordaniha-en', H + '/shomordaniha-en-cover-v1.jpg')

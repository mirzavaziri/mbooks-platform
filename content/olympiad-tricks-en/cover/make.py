#!/usr/bin/env python3
"""English cover: the Persian one (content/_covers/family.py, olympiad-tricks) with English words."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H + '/../../_covers'); import family as F
F.BOOKS['olympiad-tricks-en'] = ('en', '#e8f5e9', '#1b4332', '#f4a261', 'Six Thirty-Second Tricks', 'Six Olympiad Topics in Twelve Sessions', 'Madjid Mirzavaziri', F.m_stopwatch)
F.draw('olympiad-tricks-en', H + '/olympiad-tricks-en-cover-v1.jpg')

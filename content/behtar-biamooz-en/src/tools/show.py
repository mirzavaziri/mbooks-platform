#!/usr/bin/env python3
"""show.py PART FROM TO : the Persian text of a part, compact, characters FROM..TO"""
import sys,re
from ccmd import *
t=open(f'{SRC}/fa/fa-{sys.argv[1]}.md').read()
t=re.sub(r'\n:::\n\n?','\n',t); t=re.sub(r'(?m)^::: paragraph (\S+)\n\+\+\+ text\n',r'= \1\n',t)
print(len(t)); print(t[int(sys.argv[2]):int(sys.argv[3])])

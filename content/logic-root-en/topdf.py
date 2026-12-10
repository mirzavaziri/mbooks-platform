#!/usr/bin/env python3
"""logic-en author-md -> pandoc markdown -> PDF (XeLaTeX, EB Garamond). Puzzles in the chapter, solutions at the chapter's end.
usage: topdf.py <en.author.md> <out.pdf> <cover.jpg>"""
import re, subprocess, sys, os
src, out, cover = sys.argv[1:4]
L = open(src, encoding='utf8').read().split('\n')
md = []; sols = []; cur = None; i = 0; chap = None
def flush_sols():
    global sols
    if sols:
        md.append('\n## Solutions to Chapter %s {.unnumbered}\n' % chap)
        for num, s in sols:
            md.append('\\phantomsection\\label{sol-%s}**%s.** %s\n' % (num.replace('.', '-'), num, s.strip()))
        sols = []
while i < len(L):
    l = L[i]
    if l.startswith('# '):
        flush_sols(); chap = None
        md.append('\n' + l + ' {.unnumbered}\n'); i += 1; continue
    m = re.match(r'^## (\d+)\.(\d+) (.*)$', l)
    if m:
        chap = m.group(1); cur = '%s.%s' % (m.group(1), m.group(2)); title = m.group(3)
        if m.group(2) in ('0', '1') and not re.match(r'Puzzle', title):
            if m.group(2) == '1' and title.strip() and not title.startswith('Puzzle'):
                pass
        if title.startswith('Puzzle'):
            md.append('\n### Puzzle %s {#p-%s .unnumbered}\n' % (cur, cur.replace('.', '-')))
        i += 1; continue
    if l.strip() == '::: تمرین':
        body = []; sol = []; tgt = body; i += 1
        while L[i].strip() != ':::':
            if L[i].strip() == '--- پاسخ': tgt = sol
            else: tgt.append(L[i])
            i += 1
        md.append('\n'.join(body).strip() + '\n')
        md.append('*Solution: page \\pageref{sol-%s}.*\n' % cur.replace('.', '-'))
        sols.append((cur, '\n'.join(sol).strip().replace('\n\n', '\n\n')))
        i += 1; continue
    if l.strip() == '::: حاشیه-نقل‌قول':
        txt = []; who = ''; i += 1
        while L[i].strip() != ':::':
            if L[i].startswith('گوینده:'): who = L[i].split(':', 1)[1].strip()
            else: txt.append(L[i])
            i += 1
        md.append('\n> *' + ' '.join(t.strip() for t in txt if t.strip()) + '*\n>\n> \\hfill --- ' + who + '\n')
        i += 1; continue
    md.append(l); i += 1
flush_sols()
body = '\n'.join(md)
body = body.replace('\\pageref{', '\\pageref{')
pre = r"""\documentclass[11pt,oneside]{book}
\usepackage[a5paper,margin=18mm]{geometry}
\usepackage{fontspec}\setmainfont{EB Garamond}
\usepackage{amsmath,amssymb,graphicx,longtable,booktabs,array,calc}
\usepackage[hidelinks]{hyperref}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}
\begin{document}
\thispagestyle{empty}\noindent\includegraphics[width=\textwidth]{COVER}\clearpage
\thispagestyle{empty}\begin{center}\vspace*{30mm}{\Huge Logic}\par\medskip{\Large\itshape The Root Series, Volume 1}\par\vspace{15mm}{\large Madjid Mirzavaziri}\end{center}\clearpage
\thispagestyle{empty}\vspace*{\fill}\noindent Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic).\par\medskip\noindent \copyright\ Madjid Mirzavaziri. All rights reserved.\par\medskip\noindent Online edition: \url{https://mbooks.arith.land/logic-root-en/}\clearpage
\setcounter{tocdepth}{0}\tableofcontents\clearpage
""".replace('COVER', os.path.abspath(cover))
tmp = out[:-4] + '.pmd'
open(tmp, 'w').write(body)
tex = subprocess.run(['pandoc', tmp, '-f', 'markdown+raw_tex+tex_math_dollars', '-t', 'latex', '--top-level-division=chapter'], check=True, capture_output=True, text=True).stdout
tex = tex.replace('\\chapter*{', '\\chapter*{').replace('\\section*{Solutions', '\\section*{Solutions')
import re as _re
texf = out[:-4] + '.tex'
open(texf, 'w').write(pre + tex + '\n\\end{document}\n')
for _ in range(2):
    r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-output-directory', os.path.dirname(os.path.abspath(out)), texf], capture_output=True, text=True)
errs = [l for l in r.stdout.split('\n') if l.startswith('!')]
print('errors', errs[:5])
print('pdf', out)

#!/usr/bin/env python3
"""Converts the English LaTeX edition of «علیاحضرت ملکه» (Her Majesty the
Queen, /root/review-s1/hmq-en) into a studio export folder that
api/src/import-book.ts loads:  <out>/settings/book.json, sections/*.json,
blocks/*.json.

One section per chapter (the published page is one long page, so a deep
link is just #<anchor id>).  Every \\anchor{id} becomes the paragraph
block's `anchor` field; every \\sanchor{id} wraps its sentence in
⟦id⟧ … ⟦/⟧ (rendered as <span class="sanc" id>).  \\footnote{…} becomes
⟦fn:k⟧ plus the block's `notes` list.  Margin notes: \\who → person,
\\mar with \\pic → one history block per picture, other \\mar/\\msc → aside.

usage: tex-novel-to-export.py <hmq-en dir> <out dir>
"""
import json
import os
import re
import shutil
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
warnings = []


# ---------------------------------------------------------------- helpers
def arg(s, i):
    """s[i] == '{' -> (content, index after closing brace)."""
    assert s[i] == '{', (s[i:i + 40])
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('unbalanced: ' + s[i:i + 80])


def opt(s, i):
    """optional [..] at s[i] -> (content or None, next index)."""
    if i < len(s) and s[i] == '[':
        j = s.index(']', i)
        return s[i + 1:j], j + 1
    return None, i


def safe_url(u):
    """a URL inside [text](url): its own parentheses would end the link"""
    return u.replace('\\%', '%').replace('\\#', '#').replace('(', '%28').replace(')', '%29')


def strip_comments(t):
    out = []
    for line in t.split('\n'):
        m = re.search(r'(?<!\\)%', line)
        if m:
            # a comment ending in % glues lines; keep the text before it
            line = line[:m.start()]
        out.append(line)
    return '\n'.join(out)


def split_math(s):
    """[(is_math, text)] keeping $..$ and $$..$$ intact."""
    parts, i = [], 0
    while i < len(s):
        if s[i] == '$' and (i == 0 or s[i - 1] != '\\'):
            dbl = s.startswith('$$', i)
            end = s.find('$$' if dbl else '$', i + (2 if dbl else 1))
            if end == -1:
                parts.append((False, s[i:]))
                break
            end += 2 if dbl else 1
            parts.append((True, s[i:end]))
            i = end
        else:
            j = i
            while j < len(s) and not (s[j] == '$' and (j == 0 or s[j - 1] != '\\')):
                j += 1
            parts.append((False, s[i:j]))
            i = j
    return parts


SIMPLE_DROP = ['\\liningfont', '\\footnotesize', '\\scriptsize', '\\small', '\\normalsize', '\\large', '\\Large',
               '\\noindent', '\\centering', '\\raggedright', '\\par', '\\hfill', '\\ignorespaces', '\\leavevmode',
               '\\itshape', '\\bfseries', '\\scshape', '\\selectfont', '\\upshape']


def inline(s, notes):
    s = s.replace("$'$", '′')  # the prime in d′ca′d is a letter, not math
    """LaTeX fragment -> mbooks inline markup (no paragraph breaks)."""
    return inline_text(s, notes)


def inline_text(t, notes):
    res, i = [], 0
    while i < len(t):
        c = t[i]
        if c == '\\':
            m = re.match(r'\\([a-zA-Z]+)\*?|\\(.)', t[i:])
            name = m.group(1)
            if name is None:
                ch = m.group(2)
                i += 2
                if ch in '([':  # \( .. \) and \[ .. \] math
                    close = '\\)' if ch == '(' else '\\]'
                    end = t.find(close, i)
                    body = t[i:end].replace('\n', ' ')
                    res.append(('$' if ch == '(' else '$$') + body + ('$' if ch == '(' else '$$'))
                    i = end + 2
                    continue
                if ch == '\\':  # line break, maybe \\[1ex]
                    o, i = opt(t, i)
                    # a stanza break (\\\\[1ex]) leaves an empty line
                    res.append('<br><br>' if o and not o.startswith('0') else '<br>')
                elif ch == ',':
                    res.append('\u2009')
                elif ch in '&%#_{}':
                    res.append(ch)
                elif ch == ' ':
                    res.append(' ')
                elif ch == "'":  # accent \'e
                    nxt = t[i] if i < len(t) else ''
                    if nxt == '{':
                        a, i = arg(t, i)
                        nxt = a
                    else:
                        i += 1
                    res.append({'e': 'é', 'a': 'á', 'o': 'ó', 'i': 'í', 'E': 'É'}.get(nxt, nxt))
                elif ch == 'H' and False:
                    pass
                elif ch == '"':
                    nxt = t[i]; i += 1
                    res.append({'o': 'ö', 'u': 'ü', 'a': 'ä', 'O': 'Ö', 'U': 'Ü'}.get(nxt, nxt))
                else:
                    warnings.append('control symbol \\' + ch)
                continue
            i += len(m.group(0))
            cmd = '\\' + name
            if cmd in SIMPLE_DROP or name in ('Huge', 'huge', 'LARGE'):
                continue
            if name == 'H':  # Hungarian umlaut
                a, i = arg(t, i)
                res.append({'o': 'ő', 'u': 'ű', 'O': 'Ő', 'U': 'Ű'}.get(a, a))
                continue
            if name == 'footnotemark':
                res.append('†')
                continue
            if name in ('textit', 'emph'):
                a, i = arg(t, i)
                a = inline(a, notes).strip()
                # italic punctuation alone (\\textit{,}) is not worth a span
                res.append(a if re.fullmatch(r'[\W_]*', a) else '*' + a + '*')
            elif name == 'textbf':
                a, i = arg(t, i)
                res.append('**' + inline(a, notes).strip() + '**')
            elif name in ('textsc', 'mbox', 'text', 'textrm', 'textup', 'textsf'):
                a, i = arg(t, i)
                res.append(inline(a, notes))
            elif name == 'texttt':
                a, i = arg(t, i)
                res.append('`' + inline(a, notes) + '`')
            elif name == 'href':
                u, i = arg(t, i)
                a, i = arg(t, i)
                a = a.replace('$\\pi$', 'π')  # math inside link text does not render
                res.append('[' + inline(a, notes).strip() + '](' + safe_url(u) + ')')
            elif name == 'url':
                u, i = arg(t, i)
                u = u.replace('\\%', '%').replace('\\#', '#')
                res.append('[' + u + '](' + safe_url(u) + ')')
            elif name == 'footnote':
                a, i = arg(t, i)
                notes.append(inline(a, []).strip())
                res.append('⟦fn:%d⟧' % len(notes))
            elif name in ('dots', 'ldots'):
                res.append('…')
            elif name in ('vspace', 'hspace', 'setlength', 'hypertarget', 'label', 'index', 'addcontentsline', 'markboth'):
                # swallow its arguments
                while i < len(t) and t[i] in '{[':
                    if t[i] == '{':
                        _, i = arg(t, i)
                    else:
                        _, i = opt(t, i)
            elif name == 'fill':
                pass
            elif name in ('anchor', 'sanchor'):
                a, i = arg(t, i)
                res.append('\u0003%s:%s\u0003' % (name, a))
            elif name == 'pic':
                a, i = arg(t, i)
                res.append('\u0004%s\u0004' % a)
            else:
                warnings.append('unknown command ' + cmd)
        elif c == '$':
            dbl = t.startswith('$$', i)
            end = t.find('$$' if dbl else '$', i + (2 if dbl else 1))
            if end == -1:
                res.append(t[i:]); break
            end += 2 if dbl else 1
            res.append(t[i:end].replace('\n', ' ')); i = end
        elif c == '{' or c == '}':
            i += 1
        elif c == '~':
            res.append('\u00a0'); i += 1
        elif t.startswith('---', i):
            res.append('—'); i += 3
        elif t.startswith('--', i):
            res.append('–'); i += 2
        elif t.startswith('``', i):
            res.append('“'); i += 2
        elif t.startswith("''", i):
            res.append('”'); i += 2
        elif c == '`':
            res.append('‘'); i += 1
        elif c == "'":
            res.append('’'); i += 1
        elif c == '\n':
            res.append(' '); i += 1
        else:
            res.append(c); i += 1
    return ''.join(res)


SENT_END = re.compile(r'[.!?…](?:[’”)\]]*)(?=\s|$|<br>|⟦fn)')


def wrap_sentences(text):
    """\u0003sanchor:id\u0003 -> ⟦id⟧ sentence ⟦/⟧ (sentence ends at the
    first . ! ? outside math and outside an open *italic*)."""
    while True:
        m = re.search('\u0003sanchor:([^\u0003]+)\u0003', text)
        if not m:
            return text
        sid, start = m.group(1), m.end()
        end = None
        pos = start
        while True:
            mm = SENT_END.search(text, pos)
            if not mm:
                break
            seg = text[start:mm.end()]
            # outside math?
            if seg.count('$') % 2 == 0 and seg.replace('**', '').count('*') % 2 == 0:
                end = mm.end()
                break
            pos = mm.end()
        if end is None:
            end = len(text)
            nxt = text.find('\u0003', start)
            if nxt != -1:
                end = nxt
        text = text[:m.start()] + '⟦' + sid + '⟧' + text[start:end] + '⟦/⟧' + text[end:]


# ---------------------------------------------------------------- blocks
sections, blocks = [], []
order = [0]


def new_section(chapter):
    sid = 's%02d' % (len(sections) + 1)
    sections.append({'id': sid, 'chapter': chapter, 'title': chapter, 'num': '', 'order': (len(sections) + 1) * 10,
                     'status': 'final', 'notes': ''})
    order[0] = 0
    return sid


def add_block(sid, typ, fields):
    order[0] += 10
    blocks.append({'id': 'b%05d' % (len(blocks) + 1), 'section': sid, 'type': typ, 'order': order[0], 'fields': fields})


pictures_used = set()


def margin_blocks(sid, cmd, argsv):
    if cmd == 'who':
        img, name, years, url = argsv
        f = {'name': inline(name, []).strip(), 'years': re.sub(r'(<br>)+', ' to ', inline(years, []).strip())}
        if url:
            f['url'] = safe_url(url)
        if img:
            f['image'] = 'local:' + img
            pictures_used.add(img)
        add_block(sid, 'person', f)
    elif cmd == 'msc':
        code, desc = argsv
        add_block(sid, 'aside', {'body': '**%s** %s' % (inline(code, []).strip(), inline(desc, []).strip())})
    else:  # mar / marginpar
        body = argsv[0]
        if '\\pic' in body:
            pieces = re.split(r'\\\\\[1ex\]', body)
            for p in pieces:
                pm = re.search(r'\\pic\{([^}]+)\}', p)
                txt = inline(re.sub(r'\\pic\{[^}]+\}', '', p), []).strip()
                txt = re.sub(r'^(<br>\s*)+|(\s*<br>)+$', '', txt)
                f = {'body': txt}
                if pm:
                    f['image'] = 'local:' + pm.group(1)
                    pictures_used.add(pm.group(1))
                add_block(sid, 'history', f)
        else:
            txt = inline(body, []).strip()
            txt = re.sub(r'(\s*<br>)+$', '', txt)
            add_block(sid, 'aside', {'body': txt})


MARGIN_RE = re.compile(r'\\(who|mar|msc|marginpar)(?![a-zA-Z])')


def pull_margins(chunk):
    """remove margin commands from a chunk -> (rest, [(cmd, args)])."""
    found, out, i = [], [], 0
    while True:
        m = MARGIN_RE.search(chunk, i)
        if not m:
            out.append(chunk[i:])
            break
        out.append(chunk[i:m.start()])
        cmd, j = m.group(1), m.end()
        if cmd == 'who':
            o, j = opt(chunk, j)
            a1, j = arg(chunk, j)
            a2, j = arg(chunk, j)
            a3, j = arg(chunk, j)
            found.append((cmd, [o or '', a1, a2, a3]))
        elif cmd == 'msc':
            a1, j = arg(chunk, j)
            a2, j = arg(chunk, j)
            found.append((cmd, [a1, a2]))
        else:
            a1, j = arg(chunk, j)
            found.append((cmd, [a1]))
        i = j
    return ''.join(out), found


ENV_RE = re.compile(r'\\begin\{(center|tcolorbox|flushright|description|itemize|multicols|quote)\}(\[[^\]]*\]|\{[^}]*\})?')


def env_to_text(chunk, notes):
    """boxes -> '> ' quote lines; lists -> '- ' lines; returns markdown."""
    # drop center/multicols wrappers
    chunk = re.sub(r'\\begin\{(center|multicols)\}(\{[^}]*\})?', '', chunk)
    chunk = re.sub(r'\\end\{(center|multicols)\}', '', chunk)

    def box(m):
        inner = m.group(1)
        txt = inline(inner, notes).strip()
        lines = [l.strip() for l in txt.split('<br>')]
        return '\n' + '\n'.join('> ' + l if l else '>' for l in lines) + '\n'
    chunk = re.sub(r'\\begin\{tcolorbox\}(?:\[[^\]]*\])?(.*?)\\end\{tcolorbox\}', box, chunk, flags=re.S)

    def flush(m):
        inner = m.group(1)
        txt = inline(inner, notes).strip()
        return '\n' + txt + '\n'
    chunk = re.sub(r'\\begin\{flushright\}(.*?)\\end\{flushright\}', flush, chunk, flags=re.S)

    def lst(m):
        inner = m.group(2)
        items = re.split(r'\\item', inner)[1:]
        lines = []
        for it in items:
            lab, k = opt(it, 0)
            body = inline(it[k:], notes).strip()
            body = re.sub(r'^\s*\\setlength.*', '', body)
            if lab:
                lines.append('- **%s** %s' % (inline(lab, notes).strip(), body))
            else:
                lines.append('- ' + body)
        return '\n' + '\n'.join(lines) + '\n'
    chunk = re.sub(r'\\begin\{(description|itemize)\}(.*?)\\end\{\1\}', lst, chunk, flags=re.S)
    return chunk


def emit_chunk(sid, chunk, verse=False):
    chunk = chunk.strip()
    if not chunk:
        return
    chunk, margins = pull_margins(chunk)
    for cmd, a in margins:
        margin_blocks(sid, cmd, a)
    chunk = re.sub(r'\\setlength\\itemsep\{[^}]*\}', '', chunk)
    chunk = re.sub(r'\\(begingroup|endgroup)', '', chunk)
    notes = []
    has_env = bool(ENV_RE.search(chunk))
    if has_env:
        # anchors before the environment stay with it
        text = env_to_text(chunk, notes)
        text = inline_keep_lines(text, notes)
    else:
        text = inline(chunk, notes).strip()
    anchors = re.findall('\u0003anchor:([^\u0003]+)\u0003', text)
    text = re.sub('\u0003anchor:[^\u0003]+\u0003', '', text).strip()
    text = wrap_sentences(text)
    if '\u0003' in text or '\u0004' in text:
        warnings.append('leftover marker in ' + text[:80])
        text = re.sub('[\u0003\u0004][^\u0003\u0004]*[\u0003\u0004]', '', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r' *<br> *', '<br>', text)
    if not text.strip():
        return
    f = {'text': text.strip()}
    if anchors:
        f['anchor'] = anchors[0]
        for extra in anchors[1:]:
            warnings.append('second anchor %s in one paragraph (first %s)' % (extra, anchors[0]))
    if notes:
        f['notes'] = notes
    if verse:
        f['verse'] = True
    add_block(sid, 'paragraph', f)


def inline_keep_lines(text, notes):
    """an already-partly converted env text: convert remaining LaTeX line by line."""
    out = []
    for line in text.split('\n'):
        if line.startswith('>') or line.startswith('- '):
            out.append(line)
        else:
            out.append(inline(line, notes))
    return '\n'.join(out)


def body_chunks(tex):
    tex = strip_comments(tex)
    return re.split(r'\n\s*\n', tex)


def convert_chapter(path, title):
    tex = open(path, encoding='utf8').read()
    tex = re.sub(r'\\chapter\*?\{[^}]*\}', '', tex)
    tex = re.sub(r'\\(addcontentsline|markboth)\{[^}]*\}\{[^}]*\}(\{[^}]*\})?', '', tex)
    # a footnote of a margin poem: \footnotemark in the note, \footnotetext
    # after it becomes its own margin note
    tex = re.sub(r'\\footnotetext\{', r'\\mar{† ', tex)
    sid = new_section(title)
    # environments may span blank lines (description lists): protect them
    tex = strip_comments(tex)
    tex = re.sub(r'\\begin\{(description|itemize|tcolorbox|center|multicols)\}.*?\\end\{\1\}',
                 lambda m: m.group(0).replace('\n\n', '\n'), tex, flags=re.S)
    for chunk in re.split(r'\n\s*\n', tex):
        emit_chunk(sid, chunk)
    return sid


# ---------------------------------------------------------------- front matter
master = open(os.path.join(SRC, 'hmq-en.tex'), encoding='utf8').read()
front = master[master.index('\\begin{document}'):master.index('\\mainmatter')]
front = strip_comments(front)
front = re.sub(r'\\begin\{titlepage\}.*?\\end\{titlepage\}', '', front, flags=re.S)
front = re.sub(r'\\(cleardoublepage|frontmatter|pagestyle\{[a-z]+\}|begin\{document\})', '', front)

sid = new_section('Dedication')
add_block(sid, 'paragraph', {'text': '> *Mathematics is the queen of the sciences,<br>and number theory is the queen of mathematics.*\n>\n> Carl Friedrich Gauss'})
ded = re.search(r'\\begin\{flushright\}(.*?)\\end\{flushright\}', front, re.S)
ded_text = re.sub(r'\\vspace\*?\{[^}]*\}', '', ded.group(1))
emit_chunk(sid, ded_text, verse=True)
front = front[:ded.start()] + front[ded.end():]

parts = re.split(r'\\chapter\*\{([^}]*)\}', front)
# parts: [before, title1, body1, title2, body2, ...]
for k in range(1, len(parts), 2):
    title, body = parts[k], parts[k + 1]
    body = re.sub(r'\\markboth\{[^}]*\}\{[^}]*\}', '', body)
    body = re.sub(r'\\vspace\*?\{[^}]*\}', '', body)
    sid = new_section(title)
    for chunk in re.split(r'\n\s*\n', body):
        emit_chunk(sid, chunk)
    if title == 'A Note on the Translation':
        add_block(sid, 'paragraph', {'text': '*Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic).*'})
        add_block(sid, 'paragraph', {'text': '© Madjid Mirzavaziri. All rights reserved. Free to read online.'})

# ---------------------------------------------------------------- chapters
for n in range(1, 13):
    p = os.path.join(SRC, 'ch%02d.tex' % n)
    title = re.search(r'\\chapter\{([^}]*)\}', open(p, encoding='utf8').read()).group(1)
    convert_chapter(p, '%d. %s' % (n, title))

# ---------------------------------------------------------------- end matter
end = open(os.path.join(SRC, 'endmatter.tex'), encoding='utf8').read()
end = strip_comments(end)
eparts = re.split(r'\\chapter\*\{([^}]*)\}', end)
for k in range(1, len(eparts), 2):
    title, body = eparts[k], eparts[k + 1]
    body = re.sub(r'\\(addcontentsline|markboth)\{[^}]*\}\{[^}]*\}(\{[^}]*\})?', '', body)
    body = re.sub(r'\\begin\{(description|itemize|multicols)\}.*?\\end\{\1\}',
                  lambda m: m.group(0).replace('\n\n', '\n'), body, flags=re.S)
    sid = new_section(title)
    for chunk in re.split(r'\n\s*\n', body):
        emit_chunk(sid, chunk)

# picture credits from credits.tsv (the one table every picture is listed in)
sid = new_section('Picture Credits')
add_block(sid, 'paragraph', {'text': 'All marginal pictures come from Wikimedia Commons and are in the public domain or under a free Creative Commons licence.'})
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(SRC, 'credits.tsv'), encoding='utf8')][1:]
lines = []
for r in rows:
    if len(r) < 5:
        continue
    local, file, author, lic, url = r[:5]
    fname = file.replace('File:', '')
    author = re.sub(r'(Unknown author)+', 'Unknown author', author.strip()) or 'Unknown author'
    lines.append('- *%s*. %s. %s. [Wikimedia Commons](%s)' % (fname, author, lic, safe_url(url)))
add_block(sid, 'paragraph', {'text': '\n'.join(lines)})

# ---------------------------------------------------------------- write
# a \pic whose file does not exist shows only its title (as in the PDF)
for b in blocks:
    img = b['fields'].get('image')
    if img and not os.path.exists(os.path.join(SRC, 'img', img[6:] + '.jpg')):
        del b['fields']['image']
        pictures_used.discard(img[6:])

if os.path.exists(OUT):
    shutil.rmtree(OUT)
for d in ('settings', 'sections', 'blocks', 'assets', 'fonts', 'covers'):
    os.makedirs(os.path.join(OUT, d))
for s in sections:
    json.dump(s, open(os.path.join(OUT, 'sections', s['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
for b in blocks:
    json.dump(b, open(os.path.join(OUT, 'blocks', b['id'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False)

settings = {
    'title': 'Her Majesty the Queen',
    'subtitle': 'A Novel of the Country of Mathematics',
    'authors': ['Madjid Mirzavaziri'],
    'affiliation': 'Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)',
    'description': 'Her Majesty the Queen, a novel of the Country of Mathematics by Madjid Mirzavaziri: the founding story of Arithland. Free to read online.',
    'lang': 'en', 'direction': 'ltr',
    'fiction': True, 'open': True, 'coverInPage': True,
    'cover': 'hmq-cover',
    'bodyFont': 'EB Garamond',
    'fonts': [
        {'name': 'EB Garamond', 'weight': 400, 'asset': 'EBGaramond-Regular'},
        {'name': 'EB Garamond', 'weight': 400, 'style': 'italic', 'asset': 'EBGaramond-Italic'},
        {'name': 'EB Garamond', 'weight': 700, 'asset': 'EBGaramond-Bold'},
        {'name': 'EB Garamond', 'weight': 700, 'style': 'italic', 'asset': 'EBGaramond-BoldItalic'},
    ],
}
json.dump(settings, open(os.path.join(OUT, 'settings', 'book.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

for img in sorted(pictures_used):
    src = os.path.join(SRC, 'img', img + '.jpg')
    if os.path.exists(src):
        shutil.copy(src, os.path.join(OUT, 'assets', img + '.jpg'))
    else:
        warnings.append('picture missing: ' + img)  # never: filtered above
mb = os.path.join(SRC, 'mbooks')
for f in os.listdir(os.path.join(mb, 'fonts')):
    shutil.copy(os.path.join(mb, 'fonts', f), os.path.join(OUT, 'fonts', f))
shutil.copy(os.path.join(mb, 'cover', 'hmq-cover.jpg'), os.path.join(OUT, 'covers', 'hmq-cover.jpg'))

print('sections', len(sections), 'blocks', len(blocks), 'pictures', len(pictures_used))
for w in sorted(set(warnings)):
    print('WARN', w)

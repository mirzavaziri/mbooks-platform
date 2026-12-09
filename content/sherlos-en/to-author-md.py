#!/usr/bin/env python3
"""Builds the mbooks author-format sources of «ماجراهای شرلوز هلمک»:
  sherlos-fa/sherlos-fa-mbooks.md  from the author's Persian text (verbatim; the
                                   academic title lines and the French title page left out)
  sherlos-en/sherlos-en-mbooks.md  from the English LaTeX edition
Every paragraph is wrapped in ⟦sh-CC-PPP⟧ … ⟦/⟧ (the same id in both languages), so a
link .../#sh-05-009 opens that paragraph in either edition.
usage: to-author-md.py <sherlos-fa.txt> <sherlos-en.tex>
"""
import re, sys, os
FA, EN = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NOTE_FA = """[یادداشت برای بارگذاری‌کننده — منتشر نشود]
نشانه‌گذاری این فایل مثل «معماهای یک‌رقمی» است: `# ` عنوان کتاب، `## ` فصل (هر پرونده یک فصل)، `### ` بخش، و بلوک‌ها با [متن] و [حاشیه: آزاد].
هر بند داخل ⟦sh-CC-PPP⟧ … ⟦/⟧ است: لنگر ثابت برای پیوند مستقیم (CC شماره‌ی پرونده، ۰۰ برای آغاز کتاب و پرونده‌ی صفر). همین شناسه‌ها در نسخه‌ی انگلیسی هم هست.
متن، عین متن نویسنده است (زبان محاوره‌ای سبک خود کتاب است). خط تیره و + در آغاز گفتگوها نشانه‌ی نویسنده برای دو گوینده است.
[پایان یادداشت]
"""
NOTE_EN = """[یادداشت برای بارگذاری‌کننده — منتشر نشود]
English edition (lang en, direction ltr; the converter currently writes lang fa: set settings lang/direction when importing). Same markup as the Persian file; every paragraph is wrapped in ⟦sh-CC-PPP⟧ … ⟦/⟧ with the same ids as the Persian edition.
[پایان یادداشت]
"""

def fa_digits(s):
    return s.translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))

# ---------------- Persian
txt = open(FA, encoding='utf-8').read().replace('شرلوک در حالی که پیپش', 'شرلوز در حالی که پیپش')  # author's slip, fixed with his approval
paras = [re.sub(r'\s*\n\s*', ' ', p).strip() for p in re.split(r'\n\s*\n', txt) if p.strip()]
chap = [[]]
for p in paras:
    if re.match(r'^فصل [۰-۹]$', p):
        chap.append([])
        continue
    chap[-1].append(p)
front, cases = chap[0], chap[1:]
out = [NOTE_FA, '# ماجراهای شرلوز هلمک', '', 'به همراه دکتر وان جاتسون', '', 'نویسنده: مجید میرزاوزیری', '']
out += ['## آغاز کتاب', '', '### تقدیم', '', '[متن]',
        f'⟦sh-00-ded⟧**{front[8]}** {front[9]}. {front[10].strip("| ").strip()}⟦/⟧', '',
        '### مقدمه', '', '[متن]']
for k, p in enumerate(front[13:16], 1):
    out += [f'⟦sh-00-{k:03d}⟧{p}⟦/⟧', '']
out += [f'⟦sh-00-004⟧**{front[16]}**، {front[17]}، {front[18]}⟦/⟧', '']
for c, ps in enumerate(cases):
    title = ps[0].lstrip('▪ ').strip()
    sub = ps[1].strip('-–— ').strip()
    if c == 0:
        title, sub = 'آشنایی با کارآگاه', 'شرلوز هلمک و دکتر وان جاتسون'
    out += [f'## پرونده‌ی {fa_digits(str(c))}: {title}', '']
    if c == 0:
        # sub-headings inside case 0
        heads = {'کارآگاه شرلوز هلمک', 'دکتر وان جاتسون', 'دفتر کار'}
        out += [f'### {fa_digits("0")}.۱ {sub}', '', '[متن]']
        n, sec = 100, 1
        for p in ps[2:]:
            if p in heads:
                sec += 1
                out += [f'### {fa_digits("0")}.{fa_digits(str(sec))} {p}', '', '[متن]']
                continue
            n += 1
            out += [f'⟦sh-00-{n:03d}⟧{p}⟦/⟧', '']
    else:
        out += [f'### {fa_digits(str(c))}.۱ {sub}', '', '[متن]']
        for k, p in enumerate(ps[2:], 1):
            out += [f'⟦sh-{c:02d}-{k:03d}⟧{p}⟦/⟧', '']
open(os.path.join(ROOT, 'sherlos-fa', 'sherlos-fa-mbooks.md'), 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')

# ---------------- English
tex = open(EN, encoding='utf-8').read()
body = tex.split('\\begin{document}', 1)[1].split('\\end{document}', 1)[0]

def md(s):
    s = re.sub(r'%.*', '', s)
    s = s.replace('\\ldots{}', '…').replace('\\ldots', '…').replace('\\ ', ' ')
    s = re.sub(r'\\emph\{([^}]*)\}', r'*\1*', s)
    s = re.sub(r'\\textit\{([^}]*)\}', r'*\1*', s)
    s = re.sub(r'\\textbf\{([^}]*)\}', r'**\1**', s)
    s = s.replace("``", '“').replace("''", '”').replace('`', '‘').replace("'", '’')
    s = s.replace('---', '—').replace('--', '–').replace('\\\\', ' ')
    s = re.sub(r'\\begin\{[a-z]+\}', '', s)
    s = re.sub(r'\[[0-9.]+ex\]', '', s)
    return re.sub(r'\s+', ' ', s).strip()

out = [NOTE_EN, '# The Adventures of Sherlos Holmeck', '', 'with Dr Wohn Jatson', '', 'Author: Madjid Mirzavaziri', '',
       '## Front Matter', '']
# split into units: \case{..}{..}, \section*{..}, \chapter*{..}, \anchor{..} paragraphs
tokens = re.split(r'(\\case\{[^}]*\}\{[^}]*\}|\\section\*\{[^}]*\}|\\chapter\*\{[^}]*\}|\\anchor\{[^}]*\})', body)
case_no, sec_no = -1, 0
pending = None
for t in tokens:
    m = re.match(r'\\case\{([^}]*)\}\{([^}]*)\}', t)
    if m:
        case_no += 1; sec_no = 1
        out += [f'## Case {case_no}: {m.group(1)}', '', f'### {case_no}.1 {m.group(2)}', '', '[متن]']
        continue
    m = re.match(r'\\section\*\{([^}]*)\}', t)
    if m:
        sec_no += 1
        out += [f'### {case_no}.{sec_no} {m.group(1)}', '', '[متن]']
        continue
    m = re.match(r'\\chapter\*\{([^}]*)\}', t)
    if m:
        out += [f'### {m.group(1)}', '', '[متن]']
        continue
    m = re.match(r'\\anchor\{([^}]*)\}', t)
    if m:
        pending = m.group(1)
        continue
    if pending:
        txt = t
        # stop at the next environment / structural command
        txt = re.split(r'\\end\{(?:flushright|center)\}|\\mainmatter|\\cleardoublepage', txt)[0]
        para = md(txt)
        if pending == 'sh-00-ded':
            out = out[:out.index('## Front Matter') + 2] + ['### Dedication', '', '[متن]', f'⟦{pending}⟧{para}⟦/⟧', ''] + out[out.index('## Front Matter') + 2:]
        elif pending == 'sh-00-004':
            out += [f'⟦{pending}⟧**Madjid Mirzavaziri**, Ferdowsi University of Mashhad, Summer 2026⟦/⟧', '']
        else:
            out += [f'⟦{pending}⟧{para}⟦/⟧', '']
        pending = None
open(os.path.join(ROOT, 'sherlos-en', 'sherlos-en-mbooks.md'), 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')
print('ok')

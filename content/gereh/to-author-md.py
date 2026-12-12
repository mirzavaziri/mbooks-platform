#!/usr/bin/env python3
"""Turns «گره» (a Persian story, fiction-fa) from its Word manuscript into the
author-guide markup that api/src/convert-author-md.ts reads.

    pandoc Gereh.docx -t markdown-bracketed_spans-native_spans-raw_html-link_attributes \
        --wrap=none --extract-media=media -o gereh-source.md
    python3 to-author-md.py gereh-source.md > gereh-mbooks.md

What the manuscript has, and where it goes:
  - front page (title, subtitle, author, dedication) -> book settings and a
    «تقدیم» chapter; the hand-made «فهرست گام‌ها» is dropped (the published
    page builds its own table of contents);
  - «**گام N**» + «**title**[^k]» -> "# گام N: title" with an unnumbered
    section of the same name (its heading is hidden on the published page);
    chapters 8-12 were written as a bare «**۸**», they get «گام» too;
  - the Hafez couplet footnoted on every chapter title -> a «حاشیه-نقل‌قول»
    (گوینده: حافظ) at the top of the chapter; every other footnote -> a
    «حاشیه-آزاد» right after the paragraph that cites it;
  - the teaser that opens each chapter and the quoted notices inside the
    story stay "> " blockquotes;
  - the floating illustrations -> a «شکل» block (no caption, so no number
    and no alt text: they are decorative) just before their paragraph;
  - the cipher table at the end -> a pipe table in its own chapter.
Plain typos are fixed through FIXES below, so the manuscript stays the
author's and every change is listed in one place.
"""
import re
import sys

FA = '۰۱۲۳۴۵۶۷۸۹'

# (old, new, why) - each must match at least once, or the run fails, so a
# fix can never silently stop applying when the source changes.
FIXES = [
    ('شادتر از قبل از نشان می‌داد', 'شادتر از قبل نشان می‌داد', 'یک «از» اضافه'),
    ('پارگراف', 'پاراگراف', 'غلط تایپی (دو جا)'),
    ('خانم چهچه‌زن', 'خانم چهچهه‌زن', 'یکدستی با «چهچهه» در بقیه‌ی کتاب'),
    ('حنجره‌نتی', 'حنجره‌نُتی', 'یکدستی با «حنجره‌نُتی» در بقیه‌ی کتاب'),
    ('پشمیان', 'پشیمان', 'غلط تایپی'),
    ('ابراز عملی', 'ابزار عملی', 'غلط تایپی'),
    ('وجود داشتند: آنها باید بدانند', 'وجود داشت: آنها باید بدانند', 'مطابقت فعل با «یک نکته»'),
    ('مبدأیی', 'مبدئی', 'املا'),
    ('حکفرما', 'حکمفرما', 'غلط تایپی'),
    ('اصلاً نگران نباشد.', 'اصلاً نگران نباشید.', 'غلط تایپی (خطاب به نیما و نگار)'),
    ('هما را روی شانه‌اش گذاش و', 'هما را روی شانه‌اش گذاشت و', 'غلط تایپی'),
    ('آنها را در گره مورد نظر قرار دارند', 'آنها را در گره مورد نظر قرار دادند', 'غلط تایپی'),
    ('نت RE" را تکرار می کردند', 'نت RE" را تکرار می‌کردند', 'نیم‌فاصله'),
    ('کهشکان', 'کهکشان', 'غلط تایپی'),
    ('متاًسفانه', 'متأسفانه', 'غلط تایپی'),
    ('نگاهی از سر تحسین انداخت گفت', 'نگاهی از سر تحسین انداخت و گفت', 'واو جاافتاده'),
    ('با حروف کوچک و علامت ‍\'', 'با حروف کوچک و علامت \'', 'نویسه‌ی نامرئی'),
    ('از ریشه لاتین گرونوم', 'از ریشه‌ی لاتین grumus', 'ریشه‌ی لاتین درست نام ستاره (نویسنده، ۲۱ آذر ۱۴۰۵)'),
    ('۵٫۶ سانتی‌متر', '۶٫۵ سانتی‌متر', 'هر گره ۶٫۵ سانتی‌متر است، یک‌شانزدهم گز (نویسنده، ۲۱ آذر ۱۴۰۵؛ دو جا)'),
    # --- نظرات ویراستار (نبی) ---
    ('بدون اطلاع از چگونگی گره‌های بعدی', 'بدون اطلاع از چندوچون گره‌های بعدی', 'ویراستار ۲: «چگونگی» برای کار است، نه چیز'),
    ('ــ ببینید بچه‌ها. من خودم وقتی بچه بودم همیشه عاشق', 'ــ ببینید بچه‌ها! من خودم وقتی بچه بودم همیشه عاشق', 'ویراستار ۳'),
    ('که باید صبح **نسیم', 'که باد صبح **نسیم', 'ویراستار ۴: متن بیت حافظ'),
    ('کمک گرفتن از افراد به خاطر این صورت می‌گیرد که ما قبلاً در سفره دلمان از چه کسانی پذیرایی کرده باشیم.',
     'و این‌که از چه کسانی بتوانیم کمک بگیریم هم بستگی دارد به این‌که قبلاً در سفره دلمان از چه کسانی پذیرایی کرده باشیم.',
     'ویراستار ۵'),
]

# ویراستار ۶: سرهم‌نویسی با نیم‌فاصله. «آنها»، «این طور» و «هیچ وقت» را
# ویراستار خواسته؛ «اینها»، «همین طور»، «هیچ کدام» و «هیچ کس» برای یکدستی.
SPELLING = [
    (r'(?<![\w‌])آنها', 'آن‌ها'),
    (r'(?<![\w‌])اینها', 'این‌ها'),
    (r'(?<![\w‌])این طور', 'این‌طور'),
    (r'(?<![\w‌])همین طور', 'همین‌طور'),
    (r'(?<![\w‌])هیچ وقت', 'هیچ‌وقت'),
    (r'(?<![\w‌])هیچ کدام', 'هیچ‌کدام'),
    (r'(?<![\w‌])هیچ کس', 'هیچ‌کس'),
]


def fa(n):
    return ''.join(FA[int(d)] for d in str(n))


src = open(sys.argv[1], encoding='utf-8').read().replace('\r\n', '\n')

for old, new, _why in FIXES:
    if old not in src:
        sys.exit(f'fix no longer applies: {old!r}')
    src = src.replace(old, new)

for pat, new in SPELLING:
    src, n = re.subn(pat, new, src)
    if not n:
        sys.exit(f'spelling rule no longer applies: {pat}')

# Passages added after the manuscript: each goes in as new paragraphs right
# after the paragraph that ends with its anchor (which must occur once).
INSERTS = [
    # Thanks to the editor, in the preface, before the signature.
    ('من منتظر رسیدن فکر شما به ذهنم هستم.', """
این داستان پیش از آن که به دست شما برسد، از زیر ذره‌بین یک گره‌شناس واقعی گذشته است: دوستم **نبی میراشه** که ویرایش آن را به عهده گرفت. او با دقتی فراوان، داستان را کلمه به کلمه خواند؛ آن‌قدر دقیق که حتی یک «ت» جاافتاده یا «بادی» که در بیتی از حافظ به «باید» تبدیل شده بود هم از چشمش دور نماند. اما مهم‌تر از این‌ها پرسش‌هایی بود که از داستان پرسید. پیشنهادهای او باعث شد بخش‌هایی به داستان اضافه شود و گره‌هایی باز شود که خودم متوجه آن‌ها نبودم. از او صمیمانه سپاس‌گزارم. گفتم که رساندن فکرها به هم شاید مهم‌ترین اختراع بشر باشد؛ نبی فکرش را به بهترین شکل به من رساند."""),
    # Editor's note 4: the children notice that Baba asks nothing (step 4) ...
    ('نه در نقطه‌ای آسمانی.', """
نیما گوشی را از دست نگار گرفت و به صفحه‌اش نگاه کرد؛ انگار می‌خواست مطمئن شود که واقعاً با بابا حرف زده‌اند.

ــ همین؟ نپرسید چرا به یک آگهی روزنامه اعتماد کرده‌ایم؟ نپرسید دخمه دیگر چیست؟ نپرسید چرا مدرسه را...

ــ امروز جمعه است نیما.

ــ خب، باز هم! بابا همیشه برای همه چیز صد تا سؤال دارد. یادت هست وقتی می‌خواستیم برای اردوی کوه ثبت‌نام کنیم چقدر سؤال پرسید؟

نگار هم تعجب کرده بود. آن‌ها برای یک سخنرانی ده‌دقیقه‌ای آماده شده بودند، اما بابا فقط یک سؤال پرسیده بود: لوکیشن را بفرستید.

اگر من جای نیما و نگار بودم، به این بی‌سؤالیِ بابا حتماً، قطعاً و مسلماً مشکوک می‌شدم. اما آن‌ها به‌قدری خوشحال بودند که کسی دارد به کمکشان می‌آید که این موضوع را به حساب خوش‌شانسی خودشان گذاشتند. خوش‌شانسی چیز خوبی است، ولی خیلی وقت‌ها اسمی است که ما روی سرنخ‌هایی می‌گذاریم که حوصله نداریم دنبالشان برویم."""),
    # ... and that Mama sent Homa without objecting (step 5) ...
    ('جا بگذاریم.', """
نگار با دهان باز به قفس نگاه کرد.

ــ مامان؟ مامان خودش هما را فرستاد؟ بدون این که بپرسد کجا می‌خواهیم برویم؟

نیما گفت: مامانی که اگر ده دقیقه دیرتر از مدرسه برسیم به همه زنگ می‌زند؟ همان مامانی که نگار می‌گفت ممکن است از روزنامه شکایت کند؟

بابا شانه‌هایش را بالا انداخت و گفت: لابد به من اعتماد دارد. و خیلی سریع خم شد تا در قفس را باز کند؛ طوری که انگار باز کردن در قفس مهم‌ترین کار دنیاست.

نگار چیزی نگفت. او عادت داشت چیزهایی را که نمی‌فهمید در جایی یادداشت کند. دفترچه کوچکش را درآورد و زیر سؤال قبلی، یعنی «چرا بابا هیچ سؤالی نپرسید؟»، نوشت: «چرا مامان مخالفت نکرد؟»"""),
    # ... editor's note 9: the questions they ask once Mama's part is out (step 8).
    ('حکایت زندگی را خوانده‌ایم.', """
نگار اما مامان را بغل نکرده بود؛ یا درست‌ترش این است که بغل کرده بود و بعد خیلی سریع خودش را عقب کشیده بود. دفترچه‌اش را باز کرد و گفت: من سه تا سؤال دارم مامان.

مامان خندید. انگار منتظر همین لحظه بود.

ــ سؤال اول: بابا هم می‌دانست؟

بابا سرفه‌ای کرد و گفت: از وقتی نگار زنگ زد، بله. مامان یک پیام برایم فرستاده بود: «هر چه بچه‌ها گفتند بگو چشم و هیچ سؤالی نپرس.» باور کنید سخت‌ترین کار عمرم بود. من خودم وقتی بچه بودم...

ــ سؤال دوم: شما از کجا گرومیومی‌ها را می‌شناسید؟

مامان کمی ساکت ماند. نگاهش جایی دور را نگاه می‌کرد؛ جایی که شاید ۱۱۲٫۵ سال نوری دورتر بود، یا شاید فقط سی و چند سال عقب‌تر.

ــ وقتی تقریباً هم‌سن تو بودم، یک روز صبح روی روزنامه‌های یک کیوسک، یک تکه سنگ بود...

نیما فریاد زد: شهاب‌سنگ؟

ــ و یک پیرمرد با ریش‌های سفید که آهنگ‌دار حرف می‌زد. آن روزها ریشش کمی کوتاه‌تر بود. خیلی کمی.

نیما یاد حرف خودش در دخمه افتاد که گفته بود مامان با موسیقی آشناست و از نت‌ها سر در می‌آورد. پس دلیلش این بود! مامان سال‌ها بود که گرومیومی را بهتر از هر زبان زمینی دیگری می‌فهمید. فقط حنجره‌اش هنوز زمینی مانده بود.

ــ سؤال سوم: پس چرا هیچ‌وقت به ما نگفتید؟

مامان دست نگار را گرفت و گفت: چون بعضی گره‌ها را آدم باید خودش باز کند. اگر من همه چیز را می‌گفتم، این سفر، سفر من می‌شد نه سفر شما. کاری که از دست من بر می‌آمد این بود که یک تکه سنگ روی یک روزنامه بگذارم. بقیه‌اش با خودتان بود. من در شرکت پرندگان گره‌افکنم دخترم. گره‌گشایی کار شماست.

نگار دفترچه‌اش را بست. هنوز ده‌ها سؤال دیگر در ذهنش بود، ولی فهمیده بود که جواب بیشترشان را باید خودش پیدا کند."""),
]
for anchor, text in INSERTS:
    if src.count(anchor + '\n') != 1:
        sys.exit(f'insert anchor not found exactly once: {anchor!r}')
    src = src.replace(anchor + '\n', anchor + '\n' + text + '\n', 1)

src = src.replace('‌‌', '‌')   # doubled ZWNJ

# Note names (SI', do, RE", LA'SI', DO"FA", the whole cipher line) become
# `code`: the published page shows inline code left-to-right and isolated,
# so the trailing ' or " stays put inside Persian text, and the clues stand
# out a little. "Fa" in the manuscript's table is a typo for FA.
NOTE = r"(?:do|re|mi|fa|sol|la|si|DO|RE|MI|FA|SOL|LA|SI)['\"]?"
src = re.sub(rf"(?<![A-Za-z`])((?:{NOTE})+)(?![A-Za-z`])", r'`\1`', src)
src = src.replace('\\...', '...')              # pandoc escapes "..."

# Footnotes: "[^n]: text" (continuation lines indented 4 spaces).
notes = {}
body_lines = []
lines = src.split('\n')
i = 0
while i < len(lines):
    m = re.match(r'^\[\^(\d+)\]:\s?(.*)$', lines[i])
    if m:
        k, text = m.group(1), [m.group(2)]
        i += 1
        while i < len(lines) and (lines[i].startswith('    ') or lines[i] == ''):
            if lines[i].strip():
                text.append(lines[i].strip())
            i += 1
        notes[k] = text
        continue
    body_lines.append(lines[i])
    i += 1

# Paragraphs are separated by blank lines; pandoc writes a few stray
# "\" (hard line break) paragraphs between chapters - drop those.
paras = [p.strip('\n') for p in re.split(r'\n\s*\n', '\n'.join(body_lines))]
paras = [p for p in paras if p.strip() and p.strip() not in ('\\', '**\\\n**')]

out = []
emit = out.append
used_notes = set()


def hafez(k):
    """Footnote k is a couplet on a chapter title: 'm1 / m2' then the source line."""
    used_notes.add(k)
    verse, source = notes[k][0], notes[k][1] if len(notes[k]) > 1 else ''
    source = source.replace('دیوان حافظ، ', '').replace('شماره ', '')
    emit('::: حاشیه-نقل‌قول')
    emit(verse)
    emit('گوینده: حافظ')
    if source:
        emit('منبع: دیوان، ' + source)
    emit(':::')
    emit('')


def free_note(k):
    used_notes.add(k)
    emit('::: حاشیه-آزاد')
    emit(' '.join(notes[k]))
    emit(':::')
    emit('')


fig_count = 0


def take_images(p):
    """Pulls every ![](media/imageN.ext) out of a paragraph, emits a figure block
    for each (in order), and returns the paragraph without them."""
    global fig_count
    for m in re.finditer(r'!\[\]\(media/(image\d+)\.(\w+)\)', p):
        fig_count += 1
        emit('::: شکل')
        emit(f'پرونده: gereh-{int(m.group(1)[5:]):03d}.jpg')
        emit(':::')
        emit('')
    return re.sub(r'!\[\]\(media/image\d+\.\w+\)', '', p).strip()


def paragraph(p):
    p = take_images(p)
    if not p:
        return
    refs = re.findall(r'\[\^(\d+)\]', p)
    p = re.sub(r'\[\^(\d+)\]', '', p)
    emit(p)
    emit('')
    for k in refs:
        free_note(k)


def chapter(title, num=None):
    full = f'گام {fa(num)}: {title}' if num is not None else title
    emit(f'# {full}')
    emit('')
    emit(f'## {full}')
    emit('')


def strip_bold(p):
    return re.sub(r'^\*\*(.*)\*\*$', r'\1', p.strip()).strip()


# --- uploader note -------------------------------------------------------
emit('''<!--
یادداشت برای بارگذاری‌کننده (در کتاب نمایش داده نمی‌شود)
عنوان کتاب: «گره» - زیرعنوان: «ماجرای استخدام نیما و نگار در ۱۱۲٫۵ سال نوری دورتر»
نویسنده: مجید میرزاوزیری (استاد گروه ریاضی محض، دانشگاه فردوسی مشهد)
ویراستار: نبی میراشه
نوع کتاب: fiction-fa - نامک پیشنهادی: gereh
جلد: cover.jpg (همان تصویر صفحه‌ی اول نسخه‌ی Word)
تصویرها: figures/gereh-NNN.jpg (NNN همان شماره‌ی imageNNN در فایل Word است)
================================================================
این فایل را content/gereh/to-author-md.py از gereh-source.md (خروجی pandoc
از Gereh.Mirzavaziri.Final.docx) می‌سازد؛ دستی ویرایش نکنید، اصلاح‌ها را در
آن اسکریپت (FIXES) یا در منبع بدهید.

  # گام N: عنوان        + ## با همان نام (بخش بی‌شماره؛ عنوانش در صفحه پنهان است)
  > ...                  پیش‌فصل (تکه‌ای از خود فصل) و متن‌های نقل‌شده در داستان
  ::: حاشیه-نقل‌قول      بیت حافظ که نام هر گام از آن آمده (در Word پانوشت عنوان بود)
  ::: حاشیه-آزاد         بقیه‌ی پانوشت‌ها، کنار همان بندی که به آن ارجاع می‌داد
  ::: شکل                تصویرهای تزئینی متن، بی‌زیرنویس و بی‌شماره
================================================================
-->
''')

# --- front matter ------------------------------------------------------------
# Everything before «**گام ۰**»: title page and dedication.
idx = next(i for i, p in enumerate(paras) if strip_bold(p) == 'گام ۰')
front = paras[:idx]
dedication = [strip_bold(p) for p in front if 'تقدیم' in p or 'به خاطر گره‌هایی' in p]
chapter('تقدیم')
emit('*به نام گشاینده گره‌ها*')
emit('')
for d in dedication:
    emit(f'**{d}**')
    emit('')

# --- chapters -----------------------------------------------------------------
rest = paras[idx:]
i = 0
in_toc = False
while i < len(rest):
    p = rest[i]
    s = strip_bold(p)

    if s == 'فهرست گام‌ها':
        in_toc = True
        i += 1
        continue
    if in_toc:
        # the manual TOC runs until the next chapter marker
        if re.fullmatch(r'(گام )?[۰-۹]+', s) and i + 1 < len(rest) and '[^' in rest[i + 1]:
            in_toc = False
        else:
            i += 1
            continue

    m = re.fullmatch(r'(?:گام )?([۰-۹]+)', s)
    if m and i + 1 < len(rest):
        num = int(''.join(str(FA.index(c)) for c in m.group(1)))
        tline = rest[i + 1]
        refs = re.findall(r'\[\^(\d+)\]', tline)
        title = strip_bold(re.sub(r'\[\^\d+\]', '', tline))
        chapter(title, num)
        for k in refs:
            hafez(k)
        i += 2
        continue

    if s == 'جدول الفبای نُتی':
        chapter('پیوست: جدول الفبای نُتی')
        emit('هر حرف الفبای فارسی با یک نُت در یکی از پنج اکتاو نوشته می‌شود: اکتاو اول با حروف کوچک (`do`)، اکتاو دوم با حروف کوچک و علامت `\'` (`do\'`)، اکتاو سوم با حروف بزرگ (`DO`)، اکتاو چهارم با حروف بزرگ و علامت `\'` (`DO\'`) و اکتاو پنجم با حروف بزرگ و علامت `"` (`DO"`).')
        emit('')
        names = ['do', 're', 'mi', 'fa', 'sol', 'la', 'si']
        letters = [
            'آ ب پ ت ث ج چ', 'ح خ د ذ ر ز ژ', 'س ش ص ض ط ظ ع',
            'غ ف ق ک گ ل م', 'ن و ه ی',
        ]
        marks = [lambda n: n, lambda n: n + "'", lambda n: n.upper(),
                 lambda n: n.upper() + "'", lambda n: n.upper() + '"']
        ords = ['اول', 'دوم', 'سوم', 'چهارم', 'پنجم']
        emit('| اکتاو | ' + ' | '.join(['اول', 'دوم', 'سوم', 'چهارم', 'پنجم', 'ششم', 'هفتم']) + ' |')
        emit('|' + ' --- |' * 8)
        for o, row in enumerate(letters):
            cells = [f'{ch} `{marks[o](names[c])}`' for c, ch in enumerate(row.split())]
            cells += [''] * (7 - len(cells))
            emit(f'| {ords[o]} | ' + ' | '.join(cells) + ' |')
        emit('')
        break  # the table is the last thing before the footnotes

    if p.startswith('>'):
        p = take_images(p)
        refs = re.findall(r'\[\^(\d+)\]', p)
        emit(re.sub(r'\[\^(\d+)\]', '', p))
        emit('')
        for k in refs:
            free_note(k)
        i += 1
        continue

    paragraph(p)
    i += 1

missing = set(notes) - used_notes
if missing:
    sys.exit(f'footnotes never placed: {sorted(missing, key=int)}')

text = '\n'.join(out)
text = re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'
sys.stdout.write(text)
print(f'{fig_count} figures, {len(notes)} footnotes', file=sys.stderr)

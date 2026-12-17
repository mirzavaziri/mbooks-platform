#!/usr/bin/env python3
"""Corrections (fix) and clarifications (clear) of the Persian edition: raw/original.jsonl -> raw/blocks.jsonl, and ../../behtar-biamooz/patch/patch.json for the live book.
The English is translated from the corrected text. old must occur exactly once."""
import json, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = [
('fix','b0049','body','معادله‌ی x² + □x + □ = 0□ نوشته','معادله‌ی $\\square x^2 + \\square x + \\square = 0$ نوشته','the first box was thrown to the end of the line by the direction of the text'),
('clear','b0049','body','نوشته شده است. نفر اول یکی','نوشته شده است. ضریب‌ها را به ترتیب a و b و c می‌نامیم؛ یعنی a خانه‌ی اول، b خانه‌ی دوم و c خانه‌ی سوم است. نفر اول یکی','the letters were never introduced'),
('clear','b0050','text','دومی b = 1 می‌گذارد تا معادله خطی و ریشه‌دار شود.','دومی b = 1 می‌گذارد تا معادله خطی و ریشه‌دار شود. و اگر اولی c = 0 بگذارد، x = 0 خودبه‌خود ریشه است و هر حرکتی کافی است.','a missing case'),
('clear','b0050','text','ریشه‌ی صحیح باید عددی منفی باشد که c بر آن بخش‌پذیر است.','ریشه‌ی صحیح باید عددی منفی باشد که c بر آن بخش‌پذیر است. راهنمایی: اگر نفر اول با a یا c شروع کند، نفر دوم b = 1 می‌گذارد و اگر با b شروع کند، نفر دوم a = 9 می‌گذارد. چرا این روش همیشه جواب می‌دهد؟','the strategy was not given (checked by trying all the games)'),
('clear','b0149','text','متوجه می‌شویم که هر دو در روز ششم سالم خواهند بود.','آنگاه ب در روزهای ۱، ۶، ۱۱ و ... سالم است و آ در روزهای ۳، ۶، ۹ و ... . پس هر دو در روز ششم سالم خواهند بود.','the days written out'),
('fix','b0149','text','واکسن زده باشد آنگاه','واکسن زده باشد، آنگاه','comma'),
('clear','b0184','text','ما به زمان ۱۵ دقیقه رسیده‌ایم.','ما به زمان ۱۵ = ۱۱ + ۴ دقیقه رسیده‌ایم.','the sum'),
('clear','b0218','text','در تناظر است. اکنون','در تناظر است؛ زیرا دیوارها ردیف توپ‌ها را به دسته‌های ۲، ۱، ۴ و ۳ تایی تقسیم می‌کنند. اکنون','how the walls give the numbers'),
('clear','b0218','text','واضح است که پاسخ آن «ترکیب ۳ تا دیوار از ۹ مکان بین توپ‌ها» است.','بین ۱۰ توپ ۹ جای خالی هست و پاسخ برابر است با تعداد روش‌های انتخاب ۳ جا از این ۹ جا برای دیوارها.','plainer wording'),
('clear','b0224','text','که رقم سمت چپ برای سوارکار اول، رقم وسط برای سوارکار دوم و رقم سمت راست برای سوارکار سوم در نظر گرفته شده است.','که در آن رقم سمت چپ شماره‌ی اسب سوارکار اول، رقم وسط شماره‌ی اسب سوارکار دوم و رقم سمت راست شماره‌ی اسب سوارکار سوم است.','what the digits mean'),
('fix','b0224','text','به طوری هیچ کسی','به طوری که هیچ کسی','missing word'),
('fix','b0235','body','سپس نسبت $n!/D_n$ را چاپ کنید.','سپس برای $n$ از ۲ به بعد، نسبت $n!/D_n$ را چاپ کنید (برای $n=1$ هیچ جایگشت پریشی وجود ندارد و این نسبت معنا ندارد).','D_1 = 0'),
('fix','b0283','text','هم آنچه مهم است باقی‌مانده تقسیم عدد بر ۱۲ یا بر ۲۴ اهمیت دارد و از این رو','هم آنچه اهمیت دارد، باقی‌مانده‌ی تقسیم عدد بر ۱۲ یا بر ۲۴ است و از این رو','two sentences mixed together'),
('clear','b0363','text','مثال نقضی برای این حدس وجود داشته باشد، باید عددی اول باشد','مثال نقضی برای این حدس وجود داشته باشد، کوچک‌ترین مثال نقض باید عددی اول باشد','a multiple of a counterexample need not be prime'),
('clear','b0366','body','با فاصله بین دو علامت اندازه بگیریم.','با فاصله بین دو علامت اندازه بگیریم. (ابتدا و انتهای خط‌کش هم علامت به حساب می‌آیند.)','the ends count'),
('fix','b0416','text','دقیقاً یکی از این جفت‌های برعکس را درست می‌کند','حداکثر یکی از این جفت‌های برعکس را درست می‌کند','an exchange may also make a pair wrong'),
('fix','b0417','text','این همان ایده‌ای است که در کارگاه بعد با نام «ناوردا» بیشتر با آن آشنا خواهیم شد.','خویشاوند نزدیک این ایده، کمیتی است که اصلاً تغییر نمی‌کند. چنین کمیتی را «ناوردا» می‌نامند و در کارگاه بعد بیشتر با آن آشنا خواهیم شد.','an invariant is a quantity that does not change'),
('clear','b0431','solution','ظرف ۵ لیتری را پر می‌کنیم (۰، ۵)، آن را','در هر جفت، عدد اول مقدار آب ظرف ۳ لیتری است. ظرف ۵ لیتری را پر می‌کنیم (۰، ۵)، آن را','which number is which jug'),
('clear','b0460','text','بقیه بچه‌ها کمتر از تعدادشان تیر به یکدیگر زده‌اند و طبق اصل لانه کبوتری یکی از آنها خشک می‌ماند.','دست‌کم ۳ تیر به این دو نفر خورده است. پس تعداد تیرهایی که به بقیه‌ی بچه‌ها می‌رسد از تعداد خودشان کمتر است و طبق اصل لانه کبوتری یکی از آنها خشک می‌ماند. مثلاً اگر ۷ نفر باشند، برای ۵ نفر دیگر حداکثر ۴ تیر باقی می‌ماند.','the count of the shots'),
]
PIC = json.load(open(S + '/../pictures/new-pictures.json'))
HIST = {'b0157': ('ویتفیلد دیفی', 'Whitfield Diffie'), 'b0249': ('پاره‌ای از یک نسخه‌ی باستانی «اصول»', 'A fragment of an ancient copy of the "Elements"'), 'b0335': ('بخشی از پاپیروس ریند', 'A part of the Rhind papyrus'),
        'b0398': ('ژانت وینگ', 'Jeannette Wing'), 'b0409': ('آلکوین، نفر وسط، همراه شاگردش', 'Alcuin, in the middle, with his pupil'), 'b0419': ('سگ آبی', 'A beaver'), 'b0556': ('کریستیان هویگنس', 'Christiaan Huygens'), 'b0033': (None, 'Ernst Zermelo')}   # history blocks do not show a credit line
OWN = {'b0033', 'b0135'}   # here the live Persian book has another photograph
if __name__ == '__main__':
    B = [json.loads(l) for l in open(S + '/raw/original.jsonl')]; D = {b['id']: b for b in B}
    for p in PIC:
        if p['id'] in HIST and HIST[p['id']][0]:
            o = D[p['id']]['fields']['body']; t = o[-40:]; E.append(('clear', p['id'], 'body', t, t + '\n\n*تصویر: ' + HIST[p['id']][0] + '. ' + p['credit_fa'] + '.*', 'credit of the new picture'))
    for k, i, f, o, n, w in E:
        assert D[i]['fields'][f].count(o) == 1, (i, f, D[i]['fields'][f].count(o), o); D[i]['fields'][f] = D[i]['fields'][f].replace(o, n)
    open(S + '/raw/blocks.jsonl', 'w').write('\n'.join(json.dumps(b, ensure_ascii=False) for b in B) + '\n')
    P = S + '/../../behtar-biamooz/patch'; os.makedirs(P, exist_ok=True); ST = []
    for p in PIC:
        if p['new']: ST.append(dict(id=p['id'], field='image', value='local:' + p['image']))
        if p['id'] not in OWN and p['id'] not in HIST: ST.append(dict(id=p['id'], field='credit', value=p['credit_fa']))
    json.dump({'slug': 'behtar-biamooz', 'replace': [dict(id=i, field=f, old=o, new=n, times=1, why=k + ': ' + w) for k, i, f, o, n, w in E], 'set': ST,
      'settings': {'otherEdition': {'url': 'https://mbooks.arith.land/behtar-biamooz-en/', 'title': 'Teach Better, Learn Better!'}}}, open(P + '/patch.json', 'w'), ensure_ascii=False, indent=1)
    print(sum(e[0] == 'fix' for e in E), 'corrections,', sum(e[0] == 'clear' for e in E), 'clarifications,', sum(p['new'] for p in PIC), 'new pictures')

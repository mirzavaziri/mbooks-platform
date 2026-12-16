#!/usr/bin/env python3
"""Writes portraits.json: file, person, source page on Wikimedia Commons, author, licence, and the text of the `credit` field in both languages."""
import json, os
C = 'https://commons.wikimedia.org/wiki/File:'
PD, PDf = 'Public domain', 'مالکیت عمومی'
R = [  # file, page, author (as printed), licence
('bacon', 'Roger-bacon-statue.jpg', 'Michael Reeve (statue, Oxford University Museum of Natural History, 2004)', 'CC BY-SA 3.0'),
('bolyai', 'Bolyai_János_portré_a_Kultúrpalotán.jpg', 'Zsolt Halmágyi (relief on the Palace of Culture, Târgu Mureș, 2006)', 'CC BY-SA 4.0'),
('brouwer', 'Bohr_Brouwer_Zurich1932.tif', 'Johannes Meiner (Zürich, 1932)', PD),
('catalan', 'Eugene_charles_catalan.jpg', 'Émile Delperée (painting, 1884)', PD),
('cayley', 'Arthur_Cayley.jpg', 'Herbert Barraud (before 1883)', PD),
('demorgan', 'Augustus_De_Morgan.jpg', 'unknown photographer (about 1860)', PD),
('dirichlet', 'Peter_Gustav_Lejeune_Dirichlet.jpg', 'unknown artist (before 1859)', PD),
('erdos', 'Erdos_budapest_fall_1992_(cropped).jpg', 'Kmhkmh (1992)', 'CC BY 3.0'),
('euler', 'Leonhard_Euler_-_Jakob_Emanuel_Handmann_(Kunstmuseum_Basel).jpg', 'Jakob Emanuel Handmann (1753)', PD),
('fermat', 'Pierre_de_Fermat.jpg', 'unknown artist (17th century)', PD),
('fibonacci', 'Fibonacci5.jpg', 'unknown artist (an imagined face, before 1905)', PD),
('fontenelle', 'Fontenelle.jpg', 'Nicolas de Largillière (18th century)', PD),
('gauss', 'Carl_Friedrich_Gauss_1840_by_Jensen.jpg', 'Christian Albrecht Jensen (1840)', PD),
('godel', 'Kurt_gödel.jpg', 'unknown photographer (about 1926)', PD),
('halmos', 'Paul_Halmos_1986_cropped.jpg', 'George Bergman (1986)', 'CC BY-SA 4.0'),
('knuth', 'Donald_Ervin_Knuth_(cropped).jpg', 'Alex Handy (2011)', 'CC BY-SA 2.0'),
('littlewood', 'John_Edensor_Littlewood_(The_Illustrated_London_News,_1905).png', 'Stearn, The Illustrated London News (1905)', PD),
('lucas', 'Elucas_1.png', 'unknown photographer (19th century)', PD),
('mobius', 'August_Ferdinand_Möbius.png', 'Adolf Neumann (engraving)', PD),
('pascal', 'Blaise_Pascal_Versailles,_circa_1690.JPG', 'unknown artist (about 1690), Versailles', PD),
('poincare', 'Henri_Poincaré,_PA03199.jpg', 'Manuel (Paris)', PD),
('polya', 'ETH-BIB-Polya,_Georg_(1887-1985)-Portrait-Portr_13887-19-AL.tif', 'ETH-Bibliothek Zürich, Portr_13887-19-AL', PD),
('riemann', 'Georg_Friedrich_Bernhard_Riemann.jpeg', 'unknown photographer (1863)', PD),
('ulam', 'Stanislaw_Ulam.tif', 'Los Alamos National Laboratory (about 1945)', PD + ' (Los Alamos)'),
('wiener', 'Norbert_wiener.jpg', 'Konrad Jacobs, Oberwolfach Photo Collection', 'CC BY-SA 2.0 de'),
('wiles', 'Andrew_wiles1-3.jpg', 'copyright C. J. Mozzochi, Princeton N.J. (2005)', 'Attribution'),
('wittgenstein', 'Ludwig_Wittgenstein.jpg', 'Moritz Nähr (1930)', PD)]
FA = {'unknown photographer': 'عکاس ناشناس', 'unknown artist': 'نقاش ناشناس', 'about ': 'حدود ', 'before ': 'پیش از ', 'an imagined face, ': 'چهره‌ی خیالی، ', '17th century': 'قرن هفدهم', '18th century': 'قرن هجدهم',
 '19th century': 'قرن نوزدهم', 'painting, ': 'نقاشی، ', 'engraving': 'گراوور', 'statue, Oxford University Museum of Natural History, ': 'تندیس، موزه‌ی تاریخ طبیعی دانشگاه آکسفورد، ',
 'relief on the Palace of Culture, Târgu Mureș, ': 'نقش برجسته‌ی کاخ فرهنگ، Târgu Mureș، ', 'Zürich, 1932': 'زوریخ، 1932', ', Versailles': '، ورسای', 'Los Alamos National Laboratory': 'آزمایشگاه ملی Los Alamos'}
out = []
for f, page, author, lic in R:
    a = author
    for k, v in FA.items(): a = a.replace(k, v)
    if f != 'polya': a = a.translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
    # the Persian words of the licence; names of licences stay as they are
    lf = PDf if lic.startswith(PD) else 'استفاده با ذکر نام آزاد است' if lic == 'Attribution' else lic
    le = 'free to use with attribution' if lic == 'Attribution' else PD if lic.startswith(PD) else lic
    out.append(dict(file=f + '.jpg', source=C + page, author=author, licence=lic, credit_fa=f'ویکی‌مدیا کامنز، {a}، {lf}', credit_en=f'Wikimedia Commons, {author}, {le}'))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'portraits.json'), 'w'), ensure_ascii=False, indent=1); print(len(out))

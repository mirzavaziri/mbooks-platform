# Errata of the Persian edition found while translating Sections 3.4 to 3.6 and the references
The English has the corrected form. The Persian edition was not changed. No wrong formula and no wrong final answer was found. Old and new are exact pieces of the field.

## Mistakes
1. **c3-05-050**, field `body`. The exercise on functions and their ranges (c3-06-052) is the last but one; the last is a recurrence.
   - old: آخرین تمرین این فصل همین است
   - new: تمرین یکی مانده به آخر این فصل همین است
2. **c3-06-000**, field `text`. The exercises stand under five headings, not six.
   - old: در شش دسته آمده‌اند
   - new: در پنج دسته آمده‌اند
3. **c3-05-051**, field `text`. The program multiplies polynomials only for @thm-rising (its first formula); it does not test @thm-stir.
   - old: و دو قضیهٔ اخیر را با ضرب کردن واقعی چندجمله‌ای‌ها می‌آزماید
   - new: و قضیهٔ مربوط به توان‌های فاکتوریلی افزایشی را با ضرب کردن واقعی چندجمله‌ای‌ها می‌آزماید
4. **c3-06-016**, field `hints`. Only the previous exercise is needed; the one before it (subsets round a circle) has no part in this.
   - old: از دو تمرین قبل و تمرین
   - new: از تمرین قبل و تمرین
5. **c3-05-012**, field `body`. 2.5 is a section, not an exercise (the exercise meant is c2-05-018).
   - old: تمرین ۲.۵ را ببینید
   - new: تمرین‌های بخش ۲.۵ را ببینید
6. **refs-008**, field `text`. The address of the quotation pages does not exist (404, tried on 2026-12-16); the new form works.
   - old: https://mathshistory.st-andrews.ac.uk/Quotations/<نام>/
   - new: https://mathshistory.st-andrews.ac.uk/Biographies/<نام>/quotations/
7. **refs-002**, field `text`. The book listed is the third edition; the free electronic version is of the second.
   - old: نسخهٔ الکترونیکی رایگان آن را
   - new: نسخهٔ الکترونیکی رایگان ویرایش دوم آن را
8. **refs-009**, field `text`. The English title of the book.
   - old: Count Countables!
   - new: Count the Countables!

## Small inaccuracies of wording
9. **c3-04-006**, field `text`. Eight questions have just been described; the first four are meant.
   - old: جواب این چهار سؤال را
   - new: جواب چهار سؤال اول را
10. **c3-05-013**, field `text`. Three triangles have been mentioned; the table shows the last two.
    - old: سطرهای $r=1$ تا $6$ این دو مثلث چنین‌اند
    - new: سطرهای $r=1$ تا $6$ دو مثلث اخیر چنین‌اند
11. **c3-05-045**, field `body`. It is the ordinary powers that run from the first to the sixth.
    - old: توان‌های معمولی متغیر $x$ را بر حسب توان‌های فاکتوریلی کاهشی اول تا ششم آن بنویسید.
    - new: توان‌های معمولی اول تا ششم متغیر $x$ را بر حسب توان‌های فاکتوریلی کاهشی آن بنویسید.
12. **c3-06-030**, field `prompt`. The strings are of 0 and 1; with the digits 0 to 9 the number is another.
    - old: تعداد رشته‌های نامتناوب ۱۲ رقمی
    - new: تعداد رشته‌های نامتناوب ۱۲ رقمی از ۰ و ۱

## Printed wrongly by the platform (the Persian page too)
13. **c3-05-000**, field `text`. `*...*` runs across two formulas, so the asterisks are printed.
    - old: *به چند طریق می‌توان $r$ توپ متمایز را در $n$ جعبهٔ یکسان قرار داد
    - new: *به چند طریق می‌توان* $r$ *توپ متمایز را در* $n$ *جعبهٔ یکسان قرار داد
14. **c3-06-011**, field `body`. The same.
    - old: *$r$-جایگشت*
    - new: $r$-*جایگشت*

## Changes that the English page needs (no mistake in the Persian)
| Place | Change |
|---|---|
| c3-04-013, 028, c3-05-005, 034 | the English glosses in brackets are dropped; they would only repeat the English |
| c3-06-019 | the set of the rows with the black balls together is $A_B$; the S of $A_S$ stands for سیاه (allow.txt) |
| c3-04-040 | a line break between the formula and the number in brackets, so that a phone does not split the number from its bracket |
| refs-009 | the Persian title is given in Latin letters beside the English one |

## The references: what could be confirmed
Looked up on 2026-12-16 (Open Library, Crossref, publishers' pages). All 51 addresses were opened: 50 answer; oeis.org refuses programs (403) but is right.
| Reference | Result |
|---|---|
| Aigner 1997, Chen and Koh 1992, Martin 2001, Stanley 2015, Wilf 2006 | confirmed |
| van Lint and Wilson 2002 | second edition 2001; 2002 is its third printing |
| Larson 1992 | the book is of 1983; 1992 is only a date that Open Library gives for the paperback |
| Graham, Knuth, Patashnik 1992 | **not confirmed**: first edition 1989, second 1994; perhaps a printing of the first |
| Engel 1998 | not found in these catalogues; author, title and publisher are well known |
| Alipour 1384 (2005) | **not confirmed**: no catalogue entry found; the English spelling of the name is by ear |
The years were left as the Persian has them.

## The original Persian widget (labs_fa/eight.html)
Its numbers are right. When $r<n$ it shows no partition and gives no reason; on a phone the table has to be pushed sideways. The English one says why and fits 390 px.

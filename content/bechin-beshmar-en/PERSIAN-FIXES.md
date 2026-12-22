# «بچین و بشمار!»: corrections found while translating

Applied to the Persian sources (`content/bechin-beshmar/src`) and to `bechin-beshmar.md`; **not** applied to the live book on mbooks. The block ids are those of the Persian export (same ids as the live book, checked with a fresh build), so each fix can be patched on its block and the book republished.

| # | block | file | old | new | why |
|---|---|---|---|---|---|
| 1 | b0046 | ch01 1.2 | به ردیف دوم جدول نگاه کنید | به ستون دوم جدول نگاه کنید | the numbers stand in a column, not a row |
| 2 | b0127 | ch01 1.5 | ردیف اول … ردیف دوم … ردیف اول … محاسبه‌ی ردیف دوم | ستون دوم … ستون سوم … ستون دوم … محاسبه‌ی ستون سوم | same; the table has three columns (n, coloured, uncoloured) |
| 3 | b0135 | ch01 1.6, box «دوازده راه…» | میان دو ردیف جدول بخش ۱.۵ | میان دو ستون آخر جدول بخش ۱.۵ | same |
| 4 | b0136 | ch01 1.6, box «سه پل به آشنا» | در ردیف آن عددهای | در ستون دوم آن عددهای | same |
| 5 | b0155 | ch02, solution of ex-goodman-seven | چون این تعداد زوج است | چون این تعداد دو برابر تعداد مثلث‌های غیرتک‌رنگ و در نتیجه زوج است | clarity: why the count is even |
| 6 | b0223 | ch03, proof of Hall, case 2 | این مجموعه‌ها را **بحرانی** می‌نامیم. اجتماع آن‌ها را $B$ بنامید. | چنین مجموعه‌هایی را **بحرانی** می‌نامیم. یکی از آن‌ها را $J$ بگیرید و اجتماع $\bigcup_{i\in J}A_i$ را $B$ بنامید. | clarity: B is the union over ONE critical J, not over all critical sets |
| 7 | b0326 | ch04 4.4 | شکل @fig-hasse-sixty همین افراز | @fig-hasse-sixty همین افراز | the page prints «شکل ۴.۱»: the word appeared twice |
| 8 | b0343 | ch05, theorem exactly-m (title) | دقیقاً $m$ ویژگی | دقیقاً $r$ ویژگی | m is the number of properties; the statement is about exactly r |
| 9 | b0351 | ch05, solution of ex-guard-swap | با ستون $2+1+1$ جدول | با سطر $2+1+1$ جدول | the cycle types are the rows of the table of 5.1 |
| 10 | b0353 | ch05 5.2 | منا‌ژ (with a stray ZWNJ) | مناژ | spelling |
| 11 | b0412 | ch06 6.2 | برای ماتریس تمرین @ex-per-three | برای ماتریس @ex-per-three | word printed twice («تمرین تمرین ۶.۱.۱») |
| 12 | b0401 | ch06, caption of fig-workshop (caption and alt) | کارگرها در بالا | کارگرها (ک۱ تا ک۴) در بالا | clarity: names the worker labels of the figure (the English has W1 to W4) |
| 13 | b0468 | ch07, hint of ex-lah-sum | $(n-1)+(k)$ | $(n-1)+k$ | stray brackets |
| 14 | b0601 | ch09 9.6, box «افراز ضربی» | جای‌گشت‌های | جایگشت‌های | spelling as in the rest of the book |
| 15 | b0607 | ch10 10.1 | چون این دو جابه‌جایی به یک روش انجام می‌شوند | چون هر یک از این دو جابه‌جایی فقط به یک روش ممکن است | clarity: «به یک روش» can be read as «in the same way» |
| 16 | b0650 | ch11 11.1 | که هیچ‌کدام $2$ نیستند | که هیچ‌کدام برابر $2$ نیست | clarity: powers 4, 8, … are allowed; only the factor 2 itself is excluded |
| 17 | b0726 | ch12 12.2 | علت اینکه | علت این‌که | spelling as in the rest of the book |
| 18 | b0742 | ch12, margin Pólya | ریاضیدان مجارستانی | ریاضی‌دان مجارستانی | spelling as in the rest of the book |

## Asked by the owner's office (2026-12-22)

| # | block | file | old | new | why |
|---|---|---|---|---|---|
| 19 | b0585 | ch09 9.4 | ضریب‌ها **یکنوا** هم هستند | ضریب‌ها **تک‌قله‌ای** هم هستند | unimodal, not monotone (the defining clause «یعنی تا وسط افزایش و سپس کاهش می‌یابند» stays) |
| 20 | b0586 | ch09 9.4, box of Guo–Krattenthaler | متقارن و یکنوا می‌سازند | متقارن و تک‌قله‌ای می‌سازند | same; 10.4 (b0641) already says تک‌قله‌ای |

«یکنوا» in ch04 (lab-szekeres, exercise) means monotone and stays.

The per-chapter notes of the translators are in `fixes/`.

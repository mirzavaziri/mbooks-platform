# Errata of the Persian edition found while translating Sections 3.0 to 3.3
The English has the corrected form. The Persian edition was not changed. No wrong final answer was found. Old and new are exact pieces of the field.

## Mistakes
1. **c3-03-018**, field `bio`. A full twist gives a two-sided band; the Möbius strip needs half a twist.
   - old: کمربندی را یک دور بپیچانید
   - new: کمربندی را نیم دور بپیچانید
2. **c3-03-043**, field `body`. The index under the inner sum: the sum runs over $d$, not over $d'$.
   - old: \sum_{d':\;d'|d|m}
   - new: \sum_{d:\;d'|d|m}
3. **c3-02-059**, field `text`. The program has two methods, not three (`phi_count` and `phi_pie`).
   - old: با سه روش حساب می‌کند
   - new: با دو روش حساب می‌کند
4. **c3-02-029**, field `text`. The program does not test @thm-functions and @thm-injections.
   - old: همهٔ حکم‌های این بخش تا اینجا را
   - new: حکم‌های اصلی این بخش تا اینجا را

## Cases left out of account
5. **c3-03-000**, field `text`. By the book's definition the function that is zero everywhere is multiplicative, and it agrees at every $p^t$ with the multiplicative function that is 1 at 1 and 0 elsewhere. So it must be excepted.
   - old: هر تابع ضربی توسط مقادیرش
   - new: هر تابع ضربی (به جز تابعی که همه جا صفر است) توسط مقادیرش
6. **c3-02-047**, field `body`. The $b_i$ are arbitrary and may be equal; for $(x+2)^3$ the "distinct elements of the set" would give $B_1=2$, not $6$. The indices must be different, not the elements.
   - old: مجموع حاصلضرب‌های $k$تایی از عناصر متمایز مجموعهٔ $\{b_1,b_2,\ldots,b_n\}$
   - new: مجموع حاصلضرب‌های $k$تایی از اعضای خانوادهٔ $\{b_1,b_2,\ldots,b_n\}$ با اندیس‌های متمایز
   - old: $C_k$ مجموع حاصلضرب‌های $k$تایی از $c_i$ها باشد
   - new: $C_k$ به همین معنی مجموع حاصلضرب‌های $k$تایی از $c_i$ها باشد

## Small inaccuracies of wording
7. **c3-02-043**, field `code` (a comment). `women[i]` is the woman in gap $i$, not woman number $i$.
   - old: # زن i بین مرد i و مرد i+1 می‌نشیند
   - new: # women[i] بین men[i] و men[i+1] می‌نشیند
8. **c3-03-008**, field `body`. The fact was shown in the proof of @thm-tau; two other proofs stand between.
   - old: همان طور که در برهان قبل دیدیم
   - new: همان طور که در برهان مربوط به تعداد مقسوم‌علیه‌ها دیدیم

## Changes that the English page needs (no mistake in the Persian)
| Place | Change |
|---|---|
| c3-02-012, c3-03-009, c3-03-012 | the English glosses in brackets (one to one, onto, perfect, amicable) are dropped; they would only repeat the English |
| c3-03-012 | the Persian gives two names (متحابه، همدوست); English has only "amicable" ("friendly" means something else) |
| c3-02-050 | ضربی قوی is "completely multiplicative": in English "strongly multiplicative" is another notion |
| c3-02-009, c3-02-052 | no formula inside emphasis or inside a glossary term (they print raw); the Persian page has this fault in both places |
| c3-01-006 | the emphasis is interrupted at the three formulas, for the same reason; the Persian page has the fault too |

## The original Persian widgets (labs_fa)
| Lab | Remark |
|---|---|
| ie (c3-01-020) | above N = 2000000 the regions are computed from the intersections, so the tick at the end checks nothing; the list of terms is one long line, which does not fit a phone |
| necklace (c3-03-054) | when there are more than 400 necklaces nothing is drawn and no reason is given |
| figure necklace.svg | it contains the words «پشت و رو»; the English figure needs "turned over" there (venn.svg and menage.svg have Persian only in their accessible names) |

# Errata of the Persian edition found while translating Sections 4.4 to 4.6
The English has the corrected form. The Persian edition was not changed. Old and new are exact pieces of the field.

## Mistakes
1. **c4-06-007**, field `hints`. If $a_i$ counted *all* the 1s before the $i$th 0, the partial sums would not be $a_1+\cdots+a_i$; it counts only those after the previous 0. («$0$ام $i$ام» is a slip of the pen too.)
   - old: $a_i$ را تعداد $1$هایی بگیرید که پیش از $0$ام $i$ام نوشته می‌شوند.
   - new: $a_i$ را تعداد $1$هایی بگیرید که بلافاصله پیش از $i$امین $0$، یعنی پس از صفر قبلی، نوشته می‌شوند.
2. **c4-05-012**, field `more`. The solutions themselves do not behave like $e^{-1/x}$: to the right of zero all of them tend to $1$ (they have the formal series as their expansion). It is the difference of two solutions that is a multiple of $\frac1xe^{-1/x}$.
   - old: جواب‌های این معادله در نزدیکی صفر رفتاری مانند $e^{-1/x}$ دارند.
   - new: تفاضل جواب‌های این معادله در نزدیکی صفر رفتاری مانند $e^{-1/x}$ دارد و هیچ سری توانی آن را نشان نمی‌دهد.
3. **c4-05-018**, field `body`. *For the author to confirm.* $2^nn!$ is the Cauchy product of nothing natural (only of itself with $1,0,0,\ldots$). With $\frac{2^n}{n!}$ the question has the neat answer $\{\frac1{n!}\}$ with itself, so a fraction bar has probably been lost.
   - old: $\{2^nn!\}$
   - new: $\{\frac{2^n}{n!}\}$

## Cases left out of account
4. **c4-05-043**, field `body`. The expansion is stated for $a\geqslant0$ and used with $a=m+n-r$, which is negative when $m+n<r$.
   - old: بنابراین با $a=m+n-r$، ضریب
   - new: (اگر $m+n<r$، همهٔ جمله‌های مجموعِ قضیه صفرند و چیزی برای اثبات نمی‌ماند؛ پس فرض کنیم $m+n\geqslant r$.) بنابراین با $a=m+n-r$، ضریب
5. **c4-04-035**, field `sol`. @thm-homog needs the last coefficient, here $(r-s)s$, to be nonzero. The final formula is right in the case of zero too.
   - old: ریشه‌های این معادله $r-s$ و $s$ هستند. اکنون دو حالت به وجود می‌آید.
   - new: ریشه‌های این معادله $r-s$ و $s$ هستند. (اگر $(r-s)s=0$، رابطه همان $a_n=ra_{n-1}$ است و لذا $a_n=r^n$، که با نتیجهٔ پایین سازگار است؛ پس فرض کنیم $(r-s)s\neq0$.) اکنون دو حالت به وجود می‌آید.
6. **c4-04-038**, field `body`. $\gamma n\mu^n$ works only for a simple root; for a root of multiplicity $t$ one needs $\gamma n^t\mu^n$.
   - old: و اگر $\mu$ ریشهٔ معادلهٔ مشخصه باشد، $\gamma n\mu^n$
   - new: و اگر $\mu$ ریشهٔ سادهٔ معادلهٔ مشخصه باشد، $\gamma n\mu^n$

## Small inaccuracies of wording
7. **c4-05-069**, field `more`. The three terms can be negative together (down to $-\frac13$); what matters is their absolute value.
   - old: چون سه جملهٔ آخر روی هم از $\frac12$ کمترند
   - new: چون قدر مطلق مجموع سه جملهٔ آخر از $\frac12$ کمتر است
8. **c4-05-066**, field `more`. "Exactly divisible by $2^{k-1}$ and not by $2^k$": the word دقیقاً is superfluous.
   - old: دقیقاً بر $2^{k-1}$ بخش‌پذیرند و نه بر $2^k$
   - new: بر $2^{k-1}$ بخش‌پذیرند ولی بر $2^k$ بخش‌پذیر نیستند

## Changes that the English page needs (no mistake in the Persian)
| Place | Change |
|---|---|
| c4-04-037, c4-05-001, c4-05-003, c4-05-017, c4-05-022, c4-05-032, c4-06-039, c4-06-041 | the English glosses in brackets (homogeneous, generating function, Cauchy product, ...) are dropped; they would only repeat the English |
| c4-04-027 | the emphasis is interrupted at the formulas (it would print raw); the Persian page has the fault there |
| c4-04-036 | `<br>` before the blank line of the answer, because a folding answer is printed as one paragraph; the Persian page has the same need |

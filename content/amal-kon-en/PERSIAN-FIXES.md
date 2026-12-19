# «عمل کن!»: corrections found while translating

The English edition already has them all. The Persian sources (`content/amal-kon/src`) have **not** been touched.

## 1. Wrong name of a co-author (two places)

«نقل‌قول‌های ریاضی» is by کیمیا نارنجانی (`content/math-quotes/front.txt` and the published book), not نرجس.

- `ch00.md`, «شیوه‌ی استفاده», paragraph «حاشیه‌ها»
  - old: «نوشته‌ی نرجس نارنجانی و مجید میرزاوزیری»
  - new: «نوشته‌ی کیمیا نارنجانی و مجید میرزاوزیری»
- `zz-back.md`, reading list
  - old: «- نرجس نارنجانی و مجید میرزاوزیری، **نقل‌قول‌های ریاضی**»
  - new: «- کیمیا نارنجانی و مجید میرزاوزیری، **نقل‌قول‌های ریاضی**»

## 2. The word before a reference is printed twice (23 places)

The page itself writes «تمرین ۱.۲.۱» for `@ex-…`, «قضیه ۱.۳.۷» for a theorem and «مثال …» for an example. Where the source has the word as well, the reader sees «در تمرین تمرین ۱.۳.۵», «قضیه‌ی قضیه ۱.۳.۷ می‌گوید» (confirmed in the rendered preview). Remove the word before the sign `@`.

- `ch01.md` line 202: «تمرین @ex-two-flips» → «@ex-two-flips»
- `ch03.md` line 104: «قضیه‌ی @latin-rows» → «@latin-rows»
- `ch03.md` line 182: «تمرین @ex-perfect-shuffle» → «@ex-perfect-shuffle»
- `ch03.md` line 257: «تمرین @ex-order-inverse» → «@ex-order-inverse»
- `ch03.md` line 294: «تمرین @ex-line» → «@ex-line»
- `ch04.md` line 116: «تمرین @ex-generate-triangle» → «@ex-generate-triangle»
- `ch05.md` line 184: «تمرین @ex-product-s5» → «@ex-product-s5»
- `ch05.md` line 295: «تمرین @ex-three-cycles-generate» → «@ex-three-cycles-generate»
- `ch06.md` line 126: «تمرین @ex-all-involutions» → «@ex-all-involutions»
- `ch06.md` line 126: «تمرین @ex-even-order» → «@ex-even-order»
- `ch07.md` line 13: «تمرین @ex-left-right-differ» → «@ex-left-right-differ»
- `ch07.md` line 82: «تمرین @ex-normal-d4» → «@ex-normal-d4»
- `ch07.md` line 204: «تمرین @ex-order-in-quotient» → «@ex-order-in-quotient»
- `ch07.md` line 265: «تمرین @ex-two-subgroups» → «@ex-two-subgroups»
- `ch07.md` line 307: «تمرین‌های @ex-two-large» → «@ex-two-large»
- `ch07.md` line 309: «تمرین @ex-two-large» → «@ex-two-large»
- `ch07.md` line 309: «تمرین @ex-unique-size» → «@ex-unique-size»
- `ch07.md` line 325: «تمرین @ex-odd-half» → «@ex-odd-half»
- `ch08.md` line 125: «تمرین @ex-q-not-cyclic» → «@ex-q-not-cyclic»
- `ch08.md` line 228: «مثال @a4-klein» → «@a4-klein»
- `ch08.md` line 298: «مثال @a4-klein» → «@a4-klein»
- `ch10.md` line 191: «تمرین @ex-odd-half» → «@ex-odd-half»
- `ch10.md` line 263: «تمرین @ex-three-cycles-generate» → «@ex-three-cycles-generate»

`ch07.md` line 307 then reads «@ex-two-large و @ex-unique-size را کنار هم بگذارید.»

## 3. Mathematical conditions that are missing

- 4.1, after the definition of a subgroup (`ch04.md`)
  - old: «هر گروه $G$ دست‌کم دو زیرگروه دارد»
  - new: «هر گروه $G$ با بیش از یک عضو دست‌کم دو زیرگروه دارد»
  - why: the group with one element has only one subgroup.
- 6.1, exercise `ex-coset-odd` (third exercise of the section)
  - old: «هم‌رده‌های $A_n$ در $S_n$ کدام‌اند؟»
  - new: «هم‌رده‌های $A_n$ در $S_n$ برای $n\ge2$ کدام‌اند؟»
  - why: the solution says there are two cosets; for $n=1$ there is one.
- 7.4, solution of the example `a4-klein`
  - old: «حاصل هر دو عضو غیرهمانی $V$ سومی است.»
  - new: «حاصل هر دو عضو متمایز غیرهمانی $V$ سومی است.»
  - why: the product of an element with itself is the identity.
- 9.2, proposition `order-p-squared-abelian`
  - old: «اگر $G$ گروهی آبلی با $p^2$ عضو باشد»
  - new: «فرض کنید $p$ عددی اول است. اگر $G$ گروهی آبلی با $p^2$ عضو باشد»
  - why: $p$ has not been said to be prime; for $p=4$ it is false.
- 9.2, exercise `ex-diagonal-sub` (third exercise of the section)
  - old: «$\mathbb{Z}_p\times\mathbb{Z}_p$ چند زیرگروه $p$عضوی دارد؟»
  - new: «فرض کنید $p$ عددی اول است. $\mathbb{Z}_p\times\mathbb{Z}_p$ چند زیرگروه $p$عضوی دارد؟»
  - why: the same.
- 10.4, item «قضیه‌های سیلو»
  - old: «اگر $p^k$ تعداد عضوهای $G$ را بشمارد»
  - new: «اگر $p$ اول باشد و $p^k$ تعداد عضوهای $G$ را بشمارد»
  - why: for $p$ not prime it is false ($A_4$ has no subgroup of 6 elements).

## 4. Quotations

- 4.3, Paul Halmos
  - old: «اولین کار من این است که نمونه‌ای از آن را بسازم.»
  - new: «اولین کار من این است که چنین انبوهی از مثال‌ها بسازم.»
  - why: the original is "I make it my first job to build one", and "one" is the stack of examples, not an example of the new thing. The same sentence may be in «نقل‌قول‌های ریاضی» as well.
- 3.4, E. T. Bell (optional)
  - old: «سادگی از دل آشفتگی متبلور شد»
  - new: «سادگی از دل آشفتگیِ نسبی متبلور شد»
  - why: the original says "comparative chaos".
- 9.4, J. J. Sylvester (optional)
  - old: «ریاضیات موسیقی استدلال است.»
  - new: «ریاضیات موسیقی خرد است.»
  - why: the original is "the music of reason"; here "reason" is the faculty, not an argument.

## 5. Optional

- 10.3, solution of `ex-commute-prob`: the sign $\mathrm{cl}(a)$ is used without being explained. Add «که در آن $\mathrm{cl}(a)$ دسته‌ی $a$ است».

## 6. Figure

- 3.4, figure `two-mirrors.svg`: the label «آینه‌ی دوم» lies above the frame and is not seen, and $P''$ is cut at the top. In the file change `viewBox="0 0 560 320"` to `viewBox="0 -42 560 362"`.

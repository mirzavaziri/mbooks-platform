# Count the Countables! — notes for the translators

English edition (slug `shomordaniha-en`, type `textbook-en`) of «شمردنی‌ها را بشمار!» (slug `shomordaniha`).
Front matter and chapter 1 are done and are the model; chapters 2–4 and the references remain.
Work only inside this folder. Nothing is committed, imported or published from here without the author's word.

## 1. The files

| Path | What it is |
|---|---|
| `raw/` | the blocks, sections and settings of the live Persian edition, as read from the database (e-mail masked). Do not edit. |
| `fa/fa-PART.md` | the same, readable. PART = `0-front`, `1`, `2`, `3`, `4`, `9-refs`. Do not edit. |
| `draft/PART*.txt` | what you write (see below) |
| `en/en-PART.md` | the English, same format as `fa/`; made by `assemble.py`. Never edit it by hand; change the draft. |
| `labs/ID.body.html` | the widget of a lab; `labs/make.py` puts the shell round it and writes `labs/ID.html` |
| `glossary-N.json` | definitions of the terms first marked in chapter N |
| `allow.txt` | the differences from the Persian that are meant, each with its reason |
| `errata-N.md` | the slips of the Persian that chapter N corrects |
| `check/` | the recomputation of the numbers, and the runner of the code blocks |

Earlier editions used plain author-markdown. That format loses block ids, figure texts, portraits and margin captions, so
this book uses a keyed form of it:

    ## c1-03 | 1.3 | Title of the section
    ::: exercise c1-06-060 {"answer": "2", "tol": 0}     type, id, and the data that is never translated
    +++ body                                             one field after another
    Two people play ...
    :::

### How to write a chapter
1. Read the Persian section in `fa/`. Write `draft/2a.txt` (any name that begins with the part number):

       # Chapter 2 · Or, And            (once per chapter)
       ## c2-04 | Nobody Sits in Their Own Place
       = c2-04-001
       +++ text
       English text ... {{D1}} ...      {{D1}} = first $$…$$ of the same Persian field, {{T1}} = its first table
       = c2-04-010
       +++ code
       %% «# Persian comment» => # English comment       (longer pieces before shorter ones)

   Fields without Persian letters are copied by themselves. A margin caption is the field `voice`.
2. `python3 tools/assemble.py 2 c2-04 c2-05` lists what is missing, then writes `en/wip-c2-04.md`.
   When all sections of the chapter are there: `python3 tools/assemble.py 2` writes `en/en-2.md`.
3. `python3 tools/validate.py 2 c2-04 c2-05 -v` (or `validate.py 2 -v`). It compares ids, order, types, data (label, of, image, answer,
   tol, tags, lang, runnable, style), the set of fields, every formula, reference, glossary key, link, the number of hints,
   list items, table rows and paragraphs, and the program behind every code block. It must end with 0 errors. The `look:`
   lines are for the eye (numbers in prose, typography). A meant difference goes in `allow.txt`.
4. `python3 check/run_code.py 2 c2-04 -v` runs every Python block of both languages and compares the output.
   It is slow on this machine (chapter 1: seven minutes); run it once, in the background.
5. Write `check/check_2a.py` like `check/check_1.py`: every numeric answer and every identity again, *not* with the book's own program.
6. `python3 tools/build_export.py OUT`, `node tools/preview.mjs OUT OUT.html`, `node tools/test-page.cjs OUT.html` :
   import-ready folder, the page as the platform's own renderer makes it, and a headless-browser test (labs, answer boxes,
   unrendered math, script errors). `W=390` gives phone width. OUT belongs in your scratch folder.

## 2. The mbook way (from the author; binding)
- Keep every interactive element. Never flatten a block into plain text, never merge or drop blocks, never change a type.
- exercise: prompt, hints one by one (`---` between them), answer with `tol`, solution, tags. example: hidden `sol`.
  aside: `why` with `why_label`, `more` with `more_label`. proof: `of`. Also lab, person, quote, history, thread, principle,
  figure (caption, alt, label), lemma, corollary, definition, theorem.
- The answer box must accept the English form of each answer. So far all answers are numbers; commas and Persian digits are accepted.
- Hints lead step by step and do not give the answer away earlier than the Persian does.
- Code: English comments, names in strings and output; the program itself stays as it is.
- Labs and code must really run with their English text. The test used for chapter 1: section 6.
- Real quotations: the original English or an established translation. Never invent one; mark it here if it cannot be traced.
- Figures with Persian lettering need an English version: list them (section 7), do not skip them silently.
- No printed e-mail address: write `[author e-mail]`. The brand is "Arithland", never "City of Mathematics".
  Name nobody who is not in the book.

## 3. Voice
A friendly teacher talking to a clever pupil: "we", "you", short sentences, dry jokes, mock solemnity, emojis where the Persian has them.
British spelling. Nothing shortened, nothing added. Idiomatic English, not word for word; if a joke rests on a Persian word, find an
English joke for the same place and the same purpose. People in problems are "he" in the Persian-neutral sense only where the sentence
needs it; "they" is welcome. The bold **or** / **and** of chapter 2 are the method of the chapter (hollow squares): keep them bold, and keep
"multiplied by" bold where the Persian has **ضربدر**.

## 4. Notation, numbers, references
- Formulas are copied exactly (`\geqslant`, `\binom`, `P(n,k)`, `D_n`, `F_1=F_2=1`). Only Persian digits and words inside them change;
  «حکم استقرا» inside a display becomes "induction claim" (assemble.py does it).
- `$n$ام` → `$n$th`, `$(n+1)$ام` → `$(n+1)$th`. `$k$تایی` → `$k$-tuple` (ordered) or `$k$-element` (sets).
- «،» between formulas → comma; Persian quotation marks → straight `"`; (الف)(ب)(ج)(د) → (a)(b)(c)(d).
- Numbers of theorems, examples, exercises and figures are made by the platform from the order of the blocks; they come out equal to the
  Persian because ids and order are equal. Refer with `@thm-…`, `@exm-…`, `@fig-…`, never with a typed number. They print as "Theorem 1.4.2",
  so write `(@fig-coins)` and do not put "Theorem" before them. Sections have no reference: write "Section 2.2".
- `[term]{.gls key=…}`: keep the key, translate the term, at the same place.
- `<br>` is a line break. A backslash at the end of a line prints as a backslash: never use it.
- Asides, histories, threads, principles and the folding `why`/`more` are printed as one paragraph: the platform ignores a blank line there. Keep the
  blank line of the Persian and put `<br>` at the end of the line before it (see c1-02-022). Bodies, solutions, proofs and paragraphs break by themselves.
- Lab titles and thread titles are shown as plain text: no formula in them. A lab *body* may hold `$…$`; `make.py` turns it into `\(…\)`.
- Solar years: 1386 = 2007, 1393 = 2014, Mehr 1405 = October 2026. Where 1386 or 1405 is just a number to compute with, it stays.
- «(ویرایش ۲۰۲۶) در ویرایش‌های قبلی …» notes: translate as "(2026 edition) In the earlier editions …"; they speak of the Persian editions.

## 5. Glossary of terms
| Persian | English |
|---|---|
| حکم / فرض | claim, statement, result / hypothesis, assumption |
| برهان خلف؛ فرض خلف | proof by contradiction; contrary assumption ("suppose, for contradiction, that") |
| استقرا؛ شروع، گام، فرض، حکم استقرا | induction; base case, induction step, induction hypothesis, induction claim |
| استقرای قوی؛ استقرا با شروع از $m$ | strong induction; induction starting from $m$ |
| نزول نامتناهی؛ خوش‌ترتیبی؛ ناوردا | infinite descent; well-ordering; invariant |
| اثبات؛ اشکال کجاست؟ | Proof; Where is the mistake? (labels of the folding parts) |
| حلقه، میله؛ نگهبان اتاق؛ ظرف | ring, peg; the doorkeeper of the room; bowl |
| مربع توخالی؛ اصل جمع، اصل ضرب | hollow square; rule of sum, rule of product |
| جایگشت، ترتیب، ترکیب | permutation; arrangement ($P(n,k)$); combination |
| دوبار شمار؛ استدلال ترکیبیاتی | double counting; combinatorial argument |
| جمع (عده) / تیم / سرپرست، معاون | company / team / captain, vice-captain |
| بسط دوجمله‌ای، $m$-جمله‌ای؛ ضریب | binomial, multinomial ($m$-nomial) expansion; coefficient |
| مثلث خیام | Khayyam's triangle (first time: "which Europe knows as Pascal's triangle"); keep Khayyam, the author's choice |
| چوب هاکی؛ کاسینی؛ واندرموند | hockey-stick, Cassini's, Vandermonde's identity |
| (جایگشت) پریش | derangement; "deranged" for the adjective |
| افراز مرتب، افراز نامرتب؛ افراز مجموعه | composition (ordered partition), partition of an integer; set partition |
| توپ‌ها و دیوارها | balls and walls (say once: "stars and bars" in other books) |
| شمول و طرد | inclusion and exclusion |
| مسألهٔ زوج‌ها | the problem of the married couples (problème des ménages) |
| پوشا، یک به یک، دوسویی | onto (surjective), one-to-one (injective), bijective |
| تابع حسابی ضربی؛ تام؛ عکس موبیوس | multiplicative arithmetic function; perfect; Möbius inversion |
| گردنبند؛ توان فاکتوریلی کاهشی/افزایشی | necklace; falling/rising factorial |
| اعداد استرلینگ نوع اول/دوم؛ بل؛ اویلری | Stirling numbers of the first/second kind; Bell; Eulerian numbers |
| رابطهٔ بازگشتی؛ همگن؛ معادلهٔ مشخصه | recurrence relation; homogeneous; characteristic equation |
| صعود، نزول؛ متناوب؛ مثلث‌بندی | ascent, descent; alternating; triangulation |
| تابع مولد (نمایی، دیریکله)؛ حاصلضرب کوشی | (exponential, Dirichlet) generating function; Cauchy product |
| جایگشت همانی؛ نمایش دوری، دور | identity permutation; cycle notation, cycle |
| انتخاب با ترتیب؛ تیم مرتب؛ بدون احتساب ترتیب | ordered selection; ordered team; without regard to order |
| سرپرست تعیین کردن؛ زیرتیم؛ از جمع بیرون کردن | appoint a captain; subteam; throw out of (take out of) the company |
| برهان جبری / ترکیبیاتی؛ حروف ربط | algebraic / combinatorial proof; conjunctions |
| دور $k$تایی | cycle of $k$ elements |
| جواب طبیعی / حسابی معادله؛ عدد حسابی | solution in natural numbers / in whole numbers; whole number (0, 1, 2, ...) |
| ترتیب لغت‌نامه‌ای؛ رتبه | lexicographic order; rank |
| تناظر یک به یک | one-to-one correspondence |
| مجموعهٔ $m$-مجزا؛ می‌شکافد | $m$-separated set; splits |
| ماتریس جایگشتی؛ خودمعکوس | permutation matrix; self-inverse (involution) |
| مبنای فیبوناچی؛ اعداد دلانوا؛ ستارهٔ داوود | Fibonacci base; Delannoy numbers; Star of David theorem |
| مجزا، متناهی؛ خانوادهٔ مجموعه‌ها | disjoint, finite; family of sets |
| برد؛ به توان؛ جزء صحیح (کف)، سقف | range; to the power; integer part (floor), ceiling |
| تابع حسابی؛ ضربی؛ ضربی قوی | arithmetic function; multiplicative; completely multiplicative (not "strongly") |
| تابع $\varphi$-اویلر؛ نسبت به هم اول | Euler's function $\varphi$; coprime |
| تجزیه به اعداد اول متمایز؛ مقسوم‌علیه سره | factorisation into distinct primes; proper divisor |
| متحابه، همدوست؛ انتقال موبیوس؛ غربال لژاندر | amicable; Möbius transform; sieve of Legendre |
| دورهٔ تناوب، نامتناوب؛ پشت و رو کردن | period, aperiodic; to turn over |
| یکی در میان؛ تا حد چرخش؛ نشستن | alternately; up to rotation; seating |
| رابطه / معادلهٔ بازگشتی؛ پاسخ (دستور) صریح | recurrence relation / equation; explicit solution (explicit formula) |
| جمله‌های قبلی؛ شرط اولیه، مقادیر اولیه | previous terms; initial condition, initial values |
| زیرفاکتوریل؛ رابطهٔ هم‌ارزی (منعکس، متقارن، متعدی) | subfactorial; equivalence relation (reflexive, symmetric, transitive) |
| دنبالهٔ $r$ رقمی؛ مطلوب / نامطلوب؛ رقم سمت چپ | sequence of $r$ digits; wanted / unwanted; leftmost digit |
| $r$ به $n$ صف؛ اعداد لاه | "$r$ queue $n$"; Lah numbers |
| اعداد اویلری مرتبهٔ اول / دوم؛ جایگشت خوب | Eulerian numbers of the first / second order; good permutation |
| متناوب افزایشی / کاهشی؛ بازتاب؛ اعداد زیگزاگی | increasing / decreasing alternating; reflection; zigzag numbers |
| مجموعهٔ چندگانه (چندمجموعه)؛ درجهٔ تکرار؛ $2$-مجموعه | multiset; multiplicity; $2$-set |
| پرانتزگذاری؛ دنبالهٔ جور؛ اولین بازگشت | bracketing; matched sequence; first return |
| واگن؛ تونل بن‌بست؛ دوراهی؛ پشته، پشته‌پذیر | wagon; dead-end tunnel; junction; stack, stack-realisable |
| کاتالان در چهار جامه؛ حل‌گر رابطهٔ بازگشتی (labs) | Catalan in Four Guises; The Recurrence Solver |
| افراز کردن، قطعه؛ وضعیت (توپ و جعبه) | to partition, block; arrangement |
| عدد $p(r)$؛ افرازهای نامرتب؛ کران بالا | number of partitions; unordered partitions; upper bound |
| ماتریس معکوس، دستور عکس؛ هم‌نهشتی | inverse matrix, inversion formula; congruence |
| به تنهایی در یک جعبه؛ برهان دوم | all alone in a box; Second proof |
| مجموع تلسکوپی؛ تقسیم تلسکوپی | telescoping sum; telescoping division |
| ناهمگن؛ جواب عمومی / خصوصی؛ ریشهٔ مضاعف، ساده | inhomogeneous; general / particular solution; double, simple root |
| ترکیب خطی، مستقل خطی؛ بسط دادن روی سطر اول | linear combination, linearly independent; to expand along the first row |
| فرمول بینه؛ قطعه (پیتزا)، قطاع | Binet's formula; slice, sector |
| بند رخت؛ سری توانی صوری | clothesline; formal power series |
| تابع مولد معمولی؛ بسط مکلورن؛ به صورت صوری | ordinary generating function; Maclaurin expansion; formally |
| تصاعد حسابی، قدر نسبت؛ پرانتز (در حاصلضرب) | arithmetic progression, common difference; bracket |
| ترکیب (= افراز مرتب)؛ جزء افراز؛ نمودار نقطه‌ای | composition; part; dot diagram |
| تابع مولد دیریکله؛ اتحاد اویلر؛ تابع زتای ریمان | Dirichlet generating function; Euler product; Riemann zeta function |
| رشتهٔ دودویی؛ درخت جست‌وجوی دودویی، گره | binary string; binary search tree, node |

Definitions for the pop-ups: chapter 1 has its 18 in `glossary-1.json`. Write `glossary-2a.json` and so on for the keys that appear *first* in
your sections (the Persian edition has lost its glossary, so there is nothing to translate from). Keys still to write, by first section —
c2-01: rule-of-sum, rule-of-product; c2-02: permutation, combination, double-counting, binomial-theorem, binomial-coefficient, multinomial;
c2-03: pascal-triangle, vandermonde, hockey-stick; c2-04: cassini, derangement, composition; c3-00: menage; c3-01: inclusion-exclusion;
c3-02: surjection, multiplicative, euler-phi, mobius; c3-03: perfect-number, mobius-inversion, necklace; c3-04: stirling2, integer-partition;
c3-05: stirling1, falling-factorial; c4-00: recurrence; c4-01: subfactorial, bell-number, equivalence-relation;
c4-02: eulerian-number, alternating-permutation, multiset; c4-03: triangulation; c4-04: characteristic-polynomial;
c4-05: generating-function, cauchy-product, maclaurin, egf; c4-06: dirichlet-series, riemann-zeta.

Section titles (proposals; the author may change them): **2 Or, And** — 2.1 Hollow Squares, 2.2 Choosing, 2.3 Throw People Out of the Company (pun on
جمع, company and sum), 2.4 Nobody Sits in Their Own Place. **3 To Be or Not to Be; That Is the Question** — 3.1 The Principle of Inclusion and
Exclusion, 3.2 No Head Is Left Without a Hat, 3.3 Multiplicative Arithmetic Functions, 3.4 Balls and Boxes, 3.5 The Ninth Problem.
**4 The Return** (pun on بازگشت, recurrence) — 4.1 Finding Recurrence Relations, 4.2 Ascents and Descents, 4.3 Catalan Numbers, Again,
4.4 Solving Recurrence Relations, 4.5 Generating Functions. Every chapter opens with "What You Will Read in This Chapter" and ends with "Exercises".

## 6. What is tied to Persian, and what to do with it
A search of chapters 2–4 found no problem that counts with the Persian alphabet, number plates or Persian words: the letters used are Latin
(MISSISSIPPI, R/U paths, X/Y/Z) and the digits are 0–9. So no count changes. What needs care:
- **Right and left.** The Persian page runs from right to left. Formulas and arrays inside `$$` do not: "the right-hand column" of c4-01-035
  stays right. Figures made of several pictures do: the three pictures of `coins-proof` are read left to right in English (done in the text
  of c1-01-020 and 022). `train-tunnel` (c4-03-011, 012) has wagons coming from the right; keep the story and the figure the same.
- c4-01 (line 215 of fa-4): "Ali is Zahra's brother, but Zahra is not Ali's brother": keep the two names and make the joke work in English.
- c3-02: Adam and Eve (آدم و حوا) as the name of the couple: keep. c2-03-018: the mathematician and the kettle: tea stays tea.
- Tomans stay tomans: "3- and 5-toman coins". The pizza, hats, socks and gloves need nothing.
- c2-03-013 (history of the triangle): Karaji, Khayyam, Pascal; spell Abu Bakr al-Karaji, Omar Khayyam as in chapter 1.
- Boys and girls, husbands and wives appear as counting devices; keep them, since the counts depend on the two kinds.

## 7. Figures, portraits, labs, code
**Figures.** None of the 23 figure files exists on either server (the live Persian page shows "image not uploaded yet" in their places), so it is not
known which carried Persian lettering. All must be drawn; `image` keeps its name. Captions and alt texts say what each must show.
Ch. 1: matches, coins, coins-proof, hanoi, dominoes, cube, squares, josephus, tetris, tetrominoes. Ch. 2: powerset, cycles, khayyam, stars,
grid, dyck. Ch. 3: venn, menage, necklace. Ch. 4: bell4, triang, train-tunnel, pizza.
Portraits missing too (13): polya, erdos, godel, lucas, demorgan, brouwer, catalan, fibonacci, fermat, pascal, mobius, dirichlet, riemann.

**Labs.** All 15 labs of the live Persian edition are only a box of description; the widgets are lost. A lab that says "watch the moves" and shows nothing is
not an mbook lab, so the English edition gets working ones. Chapter 1's six are made. Still to make: c2-03-015 Khayyam's triangle,
c2-04-054 deranged chairs, c2-04-089 balls and walls, c3-01-020 inclusion and exclusion, c3-03-054 necklaces, c3-04-042 the eight questions,
c4-02-024 Eulerian numbers, c4-03-027 Catalan in four guises, c4-04-045 recurrence solver.
Pattern: `labs/ID.body.html` (controls with `data-k`, one `<script>` in a function, no outside library, `LAB_ID` for the id), then `python3 labs/make.py`.
Labs are limited so that a phone does not freeze. MathJax draws SVG too: style only `svg[data-k]`.

**How the labs and the code were tested.** `node labs/test-ch1.cjs PAGE.html` opens the rendered page in headless Chromium, plays each lab and compares what it
says with the book (15 triangles; 15 moves by both methods; the doorkeeper's list for 3; survivor 11 of 13 and 31 of 41; 8 moves for the bowls, and
"impossible" for 1 2 3; 5, 11 and 171 tilings). `tools/test-page.cjs` presses every control, fills every answer box with the stored answer and
looks for script errors and raw math. The 14 programs were run by `check/run_code.py` under Python 3 with sympy (the page sends them to SageMathCell, which
was not tried): same output as the Persian, word for word apart from the language.

## 8. Quotations
Traced on the quotation pages of the MacTutor archive; use these words:
- c2-00-000 Halmos: "A good stack of examples, as large as possible, is indispensable for a thorough understanding of any concept, and when I want to learn something new, I make it my first job to build one."
- c2-01-000 Pólya: "There are many questions which fools can ask that wise men cannot answer."
- c2-02-000 Poincaré: "Mathematics is the art of giving the same name to different things."
- c2-02-041 Pascal: "God either exists or He doesn't. Either I believe in God or I don't. Of the four possibilities, only one is to my disadvantage. To avoid that possibility, I believe in God."
- c2-03-051 Ulam: "Any good idea can be stated in fifty words or less."
- c2-04-000 Halmos: "Don't just read it; fight it! Ask your own questions, look for your own examples, discover your own proofs. Is the hypothesis necessary? Is the converse true? What happens in the classical special case? What about the degenerate cases? Where does the proof use the hypothesis?"
- c2-04-098 Gauss: "The total number of Dirichlet's publications is not large: jewels are not weighed on a grocery scale."
- c2-05-000 Pólya: "If there is a problem you can't solve, then there is an easier problem you can solve: find it."
- c3-00-000 Ramsey: "Suppose a contradiction were to be found in the axioms of set theory. Do you seriously believe that a bridge would fall down?"
- c3-00-004 Littlewood: "Try a hard problem. You may not solve it, but you will prove something else."
- c3-01-000 Knuth: "Science is what we understand well enough to explain to a computer. Art is all the rest."
- c3-02-037 Fontenelle: "Leibniz never married; he had considered it at the age of fifty; but the person he had in mind asked for time to reflect. This gave Leibniz time to reflect, too, and so he never married."
- c3-02-056 Euler: "Mathematicians have tried in vain to this day to discover some order in the sequence of prime numbers, and we have reason to believe that it is a mystery into which the human mind will never penetrate."
- c3-03-037 Wiles: "... Mathematics ... is a bit like discovering oil. ... But mathematics has one great advantage over oil, in that no one has yet ... found a way that you can keep using the same oil forever."
- c3-04-000 Roger Bacon: "Half of science is asking the right questions."
- c4-00-000 Bolyai: "Mathematical discoveries, like springtime violets in the woods, have their season which no human can hasten or retard."
- c4-01-000 Wiener: "One of the chief duties of a mathematician in acting as an advisor to scientists is to discourage them from expecting too much of mathematicians."
- c4-04-000 De Morgan: "The moving power of mathematical invention is not reasoning but imagination."
- c4-05-000 Wittgenstein: "Everything that can be said, can be said clearly."
- c4-05-078 Cayley: "As for everything else, so for a mathematical theory: beauty can be perceived but not explained."

Check the Persian of each before you use it; it may quote only a part. Khayyam in c1-00-003 is FitzGerald's quatrain.
**Not traced to a source in this job:** the front-matter line of Halmos, "The only way to learn mathematics is to do mathematics" (well known, from *A Hilbert
Space Problem Book*, given from memory). Any quotation of chapters 2–4 not in this list is untraced: look for it, and if you cannot find it, say so here.

## 9. Points left for the author
1. `[author e-mail]` stands in pref2026-014, pref1393-003 and pref1386-007: which address?
2. The names of the people thanked are spelt by ear: Fatemeh Tahoorian, Hadigheh Deldari, Andisheh Keykha, Dr Fereydoun Rahbarnia; the dedication says Kimia.
3. The 23 figures, 13 portraits and 15 lab widgets are missing from the live Persian edition; can the files be found? The English labs could go to the Persian edition with Persian text.
4. The glossary pop-ups of the Persian edition are gone too. The English definitions are new texts by the translator, not his.
5. The 2026 preface and the guide promise recordings of the margin remarks; the English edition has only their captions.
6. The titles in section 5, above all "The Return" (chapter 4) and "Throw People Out of the Company" (2.3).
7. Credit line as in the other English editions: "Translated from the Persian by the author, with the assistance of an AI model (Claude, Anthropic)".
   It stands only in the settings; should the preface say a word about the English edition?
8. The tag `new` of the exercises shows as "new" on the page in both languages; in Persian it should be «تازه» (a small change in the platform).
9. The slips of the Persian in `errata-1.md`: correct them there too?
- (from 2.4-2.5) The page renderer (`api/src/publish/blocks.ts`) does not print the field `sol` of an example, in either language; only the studio shows it.
  To see the math of the solutions on a test page, add `sol` to `body` in a scratch copy of the export.
- (from 2.4-2.5) The renderer does not let `*...*` run across a formula: `*a $x$ b*` prints the asterisks. Write `*a* $x$ *b*`.

## 10. How to divide the rest (six agents, 976 blocks)
| Agent | Sections | Blocks | Characters (thousand) | Labs to make |
|---|---|---|---|---|
| A | c2-00 to c2-03 | 164 | 66 | 1 |
| B | c2-04, c2-05 | 167 | 71 | 2 |
| C | c3-00 to c3-03 | 146 | 58 | 2 |
| D | c3-04 to c3-06, and the references (`9-refs`) | 160 | 59 | 1 |
| E | c4-00 to c4-03 | 154 | 71 | 2 |
| F | c4-04 to c4-06 | 185 | 82 | 1 |

Two agents of one chapter write different drafts (`2a.txt`, `2b.txt`), glossaries and checks (`check_2a.py`), and append to the same
`allow.txt` and `errata-2.md` under their own heading. Whoever finishes second runs `assemble.py 2` and the full validation.
At most two agents at a time on this machine, and only one browser or long program at once.

## Platform traps found in chapter 2 (read before you draft)
- `*...*` or `**...**` around text that contains a formula prints raw asterisks: end the emphasis before the formula and start it again after it. (Chapter 1 has about five such places, to be fixed by the main session.)
- A glossary term `[...]{.gls ...}` with a formula inside its brackets prints raw: keep the formula outside.
- In a numbered list a displayed formula on its own line restarts the numbering: put it on the item's line.
- `labs/make.py` and `build_export.py` read only finished `en/en-*.md`; until your chapter is joined, work on a private copy (see how 2a did it).
- Names approved by the author: Fatemeh Tahoorian, Hadigheh Deldari, Andisheh Keykha, Fereydoun Rahbarnia, Kimia.
- The author wants the Persian edition corrected too, so log every slip exactly (id, field, old text, new text in Persian) in your errata file.

## From 3.4 to 3.6 and the references
- Chapter 3 is joined (`en/en-3.md`), and the references are in `en/en-9-refs.md`. The draft of the references is `draft/9-refs.txt`, because `assemble.py` looks for the name of the part.
- c3-04-000 (Bacon): the line is on MacTutor's page; other collections doubt that it is his, so `source` stays "attributed". The address of these pages is now `.../Biographies/NAME/quotations/`.
- MathJax puts `data-c` on its own elements: do not use that name in a lab whose body holds formulas.
- (from 4.0-4.3) `{r\atopwithdelims\langle\rangle n}` prints a red "Missing or unrecognized delimiter" in MathJax (so does `<>`; `||` works). Write `\genfrac\langle\rangle{0pt}{}{r}{n}`. Still to do in c4-06-028 and c4-06-029; the Persian page has the fault in 14 blocks.
- `test-page.cjs` fails (exit 1, `FAILED: n math errors`, with the block ids in `matherrs`) on any formula with an error. It waits for the whole typesetting (T=420 seconds at most) and opens the folded solutions. `API_DIST=DIR/` before `preview.mjs` takes another build of the renderer.

## From 4.4 to 4.6
- Chapter 4 is joined (`en/en-4.md`, 339 blocks), and the body of the lab c4-04-045 has been moved from `labs/pending/` to `labs/` and built with `make.py`.
- c4-05-018 asks about 2^n/n!, not 2^n n! as in the Persian: the author should confirm (errata-4b, point 3).
- c4-05-003 (Wilf): "A generating function is a clothesline on which we hang up a sequence of numbers for display." These are the opening words of the first chapter of his *generatingfunctionology*. The margin caption of c4-05-001 plays on the same clothesline.
- The Fibonacci sequence begins with F_0 = F_1 = 1 only inside Section 4.5; in 4.4 it is a_0 = 0, a_1 = 1, and in the exercises F_1 = F_2 = 1. The text says so each time; do not unify it.
- The lab body of c4-04-045 writes the relation with the signs of the lab (a_n = c_1 a_{n-1} + ... + d); Theorem homog has everything on one side (c_0 a_n + c_1 a_{n-1} + ... = 0). Aside c4-05-006 uses the signs of the lab.

## Figures, portraits, labs and errata of the Persian edition (added 2026-12-16 by the repair job)
- The original files of the author's first edition exist: `/root/.claude/context/books/mbooks-handoff` (figures, 15 Persian labs, glossary). Point 3 and point 4 of section 9 are answered by this.
- **Figures:** all 23 in English in `content/shomordaniha/figures/en/*.svg` (same names as `local:<name>`). `coins-proof` runs from left to right, `necklace` says "turned over". Use them as the assets folder of the import.
- **Portraits:** 27 files in `content/shomordaniha/portraits/`; the English credit line of each is `credit_en` in `portraits.json` and belongs in the field `credit` of the person or quotation. There is none for Ramsey (no clear licence): the page shows no picture there.
- **Labs:** the Persian of all 15 is in `content/shomordaniha/labs/`. Of the English ones this job made c4-04-045 (recurrence solver), the only lab in 4.4 to 4.6: `src/labs/c4-04-045.body.html`, tested with `labs/pending/test-recur.cjs`. It is now joined (`src/labs/c4-04-045.body.html`). 3.4 to 3.6 and 4.0 to 4.3 are by the translators.
- **Renderer, changed but not yet on the server:** the solutions of examples are printed (folded, "Solution"); emphasis and glossary terms may hold a formula; a displayed formula between two list items no longer restarts the numbering; quotations print `credit` when they have a portrait. Nothing that was written around these faults needs to be changed back.
- **Errata 1, 2a, 2b, 3a, 3b, 4a, 4b** are in `content/shomordaniha/patch/errata.json`. The changes of meaning wait for the author in `errata-author.json`. For later errata files add lines to `patch/errata.py`.
- **Building the English book:** `src/tools/build_export.py OUT`, `post_export.py OUT` (settings, credit lines, pictures, fonts, cover), `src/tools/preview.mjs OUT OUT.html`, `src/tools/test-page.cjs OUT.html`. Import, cover, the link between the two editions and the tests before publishing: `content/shomordaniha/RUNBOOK.md`, section 5.
- **Author's decisions of 2026-12-16:** 2^n/n! in c4-05-018, *Concrete Mathematics* 2nd ed. 1994, the two wordings in c3-02-047 and c3-03-000: in the Persian patch too. The Persian title in Latin letters is not used in the English edition.

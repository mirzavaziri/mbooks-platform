# Opening Pages

## dedic |  | Dedication

::: paragraph dedic-000 {"style": {"align": "left"}}
+++ text
To **Kimia**

— for her kindnesses, which are beyond counting —
:::

## pref2026 |  | Preface to the 2026 Edition: Why an mbook?

::: quote pref2026-000
+++ years
1887–1985
+++ text
If there is a problem you can't solve, then there is an easier problem you can solve: find it.
+++ author
George Pólya
:::

::: paragraph pref2026-001
+++ text
I wrote the first version of this book in the autumn of 2007, and in the spring of 2014 I brought out an electronic version of it in a landscape format, made for wide screens and tablets. In those days I thought that the greatest advantage of an electronic book was that one click would take you to the theorem being referred to, and another would bring you back. The years went by, and the kind readers who wrote to me taught me that an electronic book is still the same paper book, only moved to a screen: it is silent, it computes nothing, it cannot answer a question, and it does not have its author's voice.
+++ voice
A word from the author about the 2026 edition
:::

::: paragraph pref2026-002
+++ text
What you have before you is the **2026 edition** of *Count the Countables!*, published in a new form which I have called an **mbook**. The mathematics of the book is what it always was; but the exercises have been sorted into kinds, new exercises have been added to them, the figures have been drawn afresh, a few historical remarks have been corrected, and beside the text there are now tools which have no place in any paper book.
:::

::: heading pref2026-003
+++ title
What is an mbook?
:::

::: paragraph pref2026-004
+++ text
An mbook is a book that is read in the browser and is built from a single source. In it:
:::

::: paragraph pref2026-005
+++ text
- **The author's voice** is beside the text. In the places where I think a short spoken explanation, just as I give it in class, does more good than several pages of writing, you will see a button that plays it. These explanations are attached to a particular section, theorem or example, not to the book as a whole.
- **The code runs.** Wherever a number has been counted, there is a short Python program that counts the same number by computer. You can look at the code, change its input, and run it in SageMathCell with a single click.
- **The labs** are interactive windows in which you enter a number and see the result at once: the rings of the Tower of Hanoi move about, the people around Josephus's table are eliminated one by one, and chocolates travel from one bowl to another.
- **Answers are checked without being given away.** For the exercises that have a numerical answer there is a box in which you write your number and test whether it is right. The hints open one at a time, so that you can think again before you see the next one.
- **Key terms** show a short definition when you hold the pointer over them, and lead on to Wikipedia and MathWorld.
- **The margin** is the same margin as in my earlier books: quotations, lives of mathematicians, historical notes, and jokes which, I hope, save the book from monotony.
:::

::: heading pref2026-006
+++ title
Why an mbook, and not a paper book, a PDF or an e-book?
:::

::: paragraph pref2026-007
+++ text
**A paper book** has become expensive, and every misprint in it stays there until the next printing. More importantly, a paper book can only tell; it cannot show. When we say in the text that the number of moves needed to transfer the 64 rings of the Tower of Hanoi is $2^{64}-1$, the reader must either take our word for it or reach for pencil and paper.
:::

::: paragraph pref2026-008
+++ text
A PDF is the same paper book without the cost of printing. Its page is fixed, and on a mobile phone you have to keep enlarging and shrinking it. Its links work, but no code is run, no answer is checked, and the copy in the reader's hands is not brought up to date when mistakes are corrected.
:::

::: paragraph pref2026-009
+++ text
An e-book (in EPUB format, for example) fits the text to the size of the page, but the mathematical formulas in it are either turned into pictures or fall to pieces; and this trouble is many times worse in Persian, where formulas running from left to right sit in the middle of a text running from right to left. An e-book does not run code either, and it too has no place for the author's voice.
:::

::: paragraph pref2026-010
+++ text
**An mbook** has all of these together: the formulas are displayed with the quality of real mathematical typesetting, the text stays readable on a computer, a tablet and a phone, every number we count in the book can be counted again by computer, and every correction I make reaches all the readers at once. But perhaps my most important reason is something else. From the very beginning the motto of this book was: *Count the countables!* Today a large part of counting is done by computer, and today's student must be able to count both by reasoning and by programming. The mbook is the place where these two sit side by side: first we prove by induction that the answer is $2^n-1$, and then we write a program that searches through all the cases and finds the same number. Each puts the other to the test.
:::

::: heading pref2026-011
+++ title
What has changed in this edition?
:::

::: paragraph pref2026-012
+++ text
- The exercises of each chapter have been sorted by labels: *Pure*, *Math Olympiad*, *Informatics Olympiad*, *Algorithm*, *Code*, *Computer Science* and *Research Project*. The exercises added in this edition carry the label *new*.
- Many of the exercises now have hints, and those with a numerical answer let you check your answer.
- The figures have been redrawn as vector graphics, so that they are sharp on any screen.
- Every number that appears in the text has been counted again by an independent program.
- A few historical remarks have been brought into line with more recent sources.
- The signs that mark the end of a definition, an example and a proof are the same as they were: $\clubsuit$ for definitions, $\spadesuit$ for examples and $\blacksquare$ for proofs.
:::

::: paragraph pref2026-013
+++ text
The prefaces of the earlier editions follow unchanged, since they are part of the life story of this book. For me these prefaces have at least this merit: they remind me how winding a road I have travelled to publish what I had to say, and how far I can now call on up-to-date technology to make my writing better.
:::

::: paragraph pref2026-014
+++ text
As always, I look forward to your comments and criticisms at [author e-mail]. If today I have found a better footing for producing popular, educational and research material, that is not merely because technology has grown, but because of the valuable comments I have received from the readers of my books. I have always been grateful for this companionship, and I still am.
:::

::: paragraph pref2026-015 {"style": {"align": "left"}}
+++ text
Madjid Mirzavaziri<br>
Ferdowsi University of Mashhad<br>
October 2026
:::

## guide |  | How to Use This mbook

::: quote guide-000
+++ years
1916–2006
+++ text
The only way to learn mathematics is to do mathematics.
+++ author
Paul Halmos
:::

::: paragraph guide-001
+++ text
This short section explains the signs used in the different parts of this mbook. If you would like to start at once, go straight to Chapter 1, and come back here whenever a sign is unfamiliar.
:::

::: heading guide-002
+++ title
Numbered blocks
:::

::: paragraph guide-003
+++ text
Definitions, theorems, lemmas, propositions, corollaries, principles and examples share one counter in each section; so *Example 1.2.3*, for instance, may be followed by *Theorem 1.2.4*. The end of a definition is marked with $\clubsuit$, the end of an example with $\spadesuit$, and the end of a proof or a principle with $\blacksquare$. So if something seems difficult on a first reading of the book, you may skip from the beginning of the discussion to the corresponding sign.
:::

::: heading guide-004
+++ title
The margin
:::

::: paragraph guide-005
+++ text
In the margin, beside the very paragraph they belong to, there are quotations, short lives of mathematicians, historical notes and little questions. On a mobile phone the margin notes move into the text. Some of the statements in the margin are false on purpose; we have marked them with the face 😜, and their (false) proofs and the place where they go wrong are hidden behind a button, so that you can first find the mistake yourself.
:::

::: heading guide-006
+++ title
Code, labs and sound
:::

::: paragraph guide-007
+++ text
- **The code window**: a Python program that counts the numbers in the text. The *Show all* button opens the whole of the code, *Copy* takes a copy of it, and *Run* runs it in SageMathCell, a free service. Usually one of the first lines of the code contains a number such as `n = 13`; change it and run the code again.
- **The lab**: an interactive window in the page itself. Type in the input number and see the result. There is no need to install any program.
:::

::: heading guide-008
+++ title
Exercises
:::

::: paragraph guide-009
+++ text
Every exercise has one or more labels:

| Label | Meaning |
| --- | --- |
| Pure | a mathematical exercise whose answer is a proof |
| Math Olympiad | a problem in the style of the mathematical olympiads, and often taken from them |
| Informatics Olympiad | a problem in the style of the informatics olympiads |
| Algorithm | designing an algorithm and analysing the number of its steps |
| Code | writing and running a program |
| Computer Science | a question about computation, coding or data structures |
| Research Project | several small steps that lead to an open question |
| new | an exercise added in the 2026 edition |

Above the list of exercises there are buttons with which you can see the exercises of one kind only. The hints are numbered and open one by one. When an exercise has a numerical answer, you can write your own number and test whether it is right without the answer being shown. Large numbers may be written with or without commas.
:::

## pref1393 |  | Preface to the Electronic Edition (2014)

::: paragraph pref1393-000
+++ text
Of late it has become difficult to print books on paper, and the cost of printing has risen so high that not everyone can afford to buy them. Besides, reading scientific books in electronic form seems to be easier than reading them on paper, since electronic books give much simpler access to cross-references and to sources on the internet.
:::

::: paragraph pref1393-001
+++ text
For example, when a theorem is referred to somewhere in a proof, it is enough to point at the number of that theorem, which is shown in blue, and click, to see the theorem in question; and then, by pressing the Backspace key, to return to the place where you were. Or, to look at a source on the internet, you can point at that source, which is marked in blue, and click, to go directly to the web page in question.
:::

::: paragraph pref1393-002
+++ text
In the electronic version of the present book, the page format has been chosen to suit the wide screens of today's computers and tablets, so that the reader can see a complete page on the screen.
:::

::: paragraph pref1393-003
+++ text
I hope that this way of communicating with the readers of my books will prove useful enough for me to take up writing books of this kind again. Without doubt, your comments, the criticisms you send me at [author e-mail], and your respect for the author's rights, in not passing a single copy around for everyone to use, will help me to find the enthusiasm that is necessary and sufficient to go on with the work. In all these years the only thing that has kept me steadfast in writing has been the warm breath of the kind readers who have found sincerity in the heart of the words of my books. I thank them with all my being.
:::

::: paragraph pref1393-004 {"style": {"align": "left"}}
+++ text
Madjid Mirzavaziri<br>
Ferdowsi University of Mashhad<br>
Spring 2014
:::

## pref1386 |  | Original Preface (2007)

::: person pref1386-000 {"image": "local:polya.jpg"}
+++ name
George Pólya
+++ latin
George Pólya
+++ years
1887–1985
+++ bio
A mathematician of Hungarian origin who taught in Zurich and then at Stanford University. His book *How to Solve It* (1945) is still one of the most widely read books on problem solving. Pólya's enumeration theorem is one of the main tools of enumerative combinatorics.
:::

::: paragraph pref1386-001
+++ text
Combinatorics and the problems of counting form one of the most widely applied branches of mathematics, needed not only in mathematics itself but also in other fields such as probability, biology and computer science.
:::

::: paragraph pref1386-002
+++ text
The principles used in solving counting problems are the *principle of induction*, the *rule of sum*, the *rule of product* and the *principle of inclusion and exclusion*. Although these principles are simply stated, we can become skilled in using them only by solving many sample problems with their help. Without doubt this is essential in learning any science. What is contained in this book may perhaps be regarded as the foundations of counting. The examples, theorems and problems raised here cover the simplest kind of counting questions. We have assumed that the reader is familiar with the elementary notions of set theory and with the integers; but since we have also had students from outside mathematics in mind, we have tried to state and prove the results in the simplest possible form. In any case, there are different proofs of any one result, and it is hard to say whether a short and beautiful solution is more instructive or a long argument that has made room for several different tricks. Sometimes one finds in a long solution examples of how to solve a variety of problems, examples which are not to be found in the shorter proofs.
:::

::: person pref1386-003 {"image": "local:erdos.jpg"}
+++ name
Paul Erdős
+++ latin
Paul Erdős
+++ years
1913–1996
+++ bio
A Hungarian mathematician and the most prolific mathematician of the twentieth century, with about 1500 papers and more than 500 collaborators. He was homeless by choice, and travelled from the house of one collaborator to that of the next.
+++ quote
Why are numbers beautiful? It's like asking why is Beethoven's Ninth Symphony beautiful. If you don't see why, someone can't tell you. I *know* numbers are beautiful. If they aren't beautiful, nothing is.
:::

::: paragraph pref1386-004
+++ text
Hence, although we have made it our rule to present short and beautiful methods, we have not refrained from mentioning different ways of solving a problem. Perhaps the problems raised in this book will serve as an introduction to the harder questions that arise in enumerative combinatorics.
:::

::: paragraph pref1386-005
+++ text
We use $\clubsuit$ to show the end of definitions, $\spadesuit$ the end of examples and $\blacksquare$ the end of proofs. So if something seems difficult on a first reading of the book, it may be left out, from the beginning of the discussion to the corresponding sign.
:::

::: paragraph pref1386-006
+++ text
I must thank those who read the drafts of this book. In particular I am very grateful to **Fatemeh Tahoorian**, **Hadigheh Deldari** and **Andisheh Keykha**, who found the typing mistakes with great care. I also thank **Dr Fereydoun Rahbarnia**, who took upon himself the labour of editing the book.
:::

::: paragraph pref1386-007
+++ text
The comments of our esteemed readers can no doubt help to remove the faults that remain. I therefore look forward to hearing your views in a letter sent to [author e-mail].
:::

::: paragraph pref1386-008 {"style": {"align": "left"}}
+++ text
Madjid Mirzavaziri<br>
Ferdowsi University of Mashhad<br>
Autumn 2007
:::

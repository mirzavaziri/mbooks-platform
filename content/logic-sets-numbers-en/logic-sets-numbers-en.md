
# Front Matter

## Preface



*[This book in Persian](https://mbooks.arith.land/logic-sets-numbers-fa/)*

::: حاشیه-آزاد
There are rules for writing precisely, but every rule has an exception; although this rule itself has no exception!
:::

Mathematics is one of those sciences whose learning is only fully achieved when one is able to teach it to others too; indeed, it is only after teaching mathematics that we can say we have learnt it well. And what matters in conveying mathematical concepts is *precise writing* of mathematics. Presenting definitions precisely makes the edifice of mathematics built upon them firm, and at the same time makes it easier for learners to understand. Hence one can say that for a *maths-seeker*, that is, someone taking the first steps towards finding mathematics, the most important thing of all is to learn the *grammar of mathematical writing* and to become acquainted with the *fundamental structures of mathematics*, namely the numbers. This is what is referred to as the *foundations of mathematics*.

Many years of teaching the foundations of mathematics as a university course, experience gained in mathematical writing, observing similar difficulties among students in learning it, and a certain shortage in the available textbooks led us, in writing the present book, to address the subtle points of *good writing* as well as presenting the definitions, axioms and basic rules of logic. A problem that now occupies many *practitioners of mathematics* of our time is that they have good ideas for producing new concepts but do not know the right way to express them, and so they are not very successful in conveying their findings.

::: حاشیه-آزاد
Was it really *necessary* to stress that these details are *necessary*?
:::

Although in this book we have attended to all the *necessary* details of a course on the foundations of mathematics, we have not considered these details *sufficient* for a student taking the first step towards becoming acquainted with mathematics, and we have also cast a glance at some other topics. Most important of all, in writing this book we have tried to build the *structure of numbers*, namely the natural, whole, integer, rational, real, complex and cardinal numbers, in a structural way, stating the finest points precisely.

To mark the end of definitions we use the symbol ⟦sym-1⟧⟦/⟧$\clubsuit$, of examples $\spadesuit$, of proofs $\blacksquare$, and of statements given without proof $\square$. So if something seems difficult on a first reading of the book, one may skip from the beginning of the discussion up to the corresponding symbol.

We are grateful to the book's esteemed editor, **Dr Alireza Kamel Mirmostafaee**, who with great care pointed out valuable points about the book.

We also believe that this work could never have been completed without the calm environment our families provided for us, and for this we are very grateful to them as well.

We are most grateful to the esteemed readers who, by pointing out the shortcomings of this text, will encourage us to continue along this path.

**Adineh Mohammad Naranjani**

**Madjid Mirzavaziri**

*Ferdowsi University of Mashhad*

Winter 1386


## A Note on This Edition

This English edition of *Logic, Sets, Numbers* was translated from the Persian «منطق، مجموعه‌ها، اعداد» by Madjid Mirzavaziri with the assistance of an AI model (Claude, Anthropic). The mathematics follows the Persian text exactly; the English terms are those the authors give in the footnotes of the Persian edition. The hints and solutions to the exercises were written for the online editions and are not part of the printed book.

© Adineh Mohammad Naranjani and Madjid Mirzavaziri. All rights reserved.

## How to Use This mbook

This short section explains the signs used in this mbook. If you would like to start at once, go straight to Chapter 1 and come back here whenever a sign is unfamiliar.

### Numbered blocks

Definitions, theorems, lemmas, corollaries, axioms and examples share one counter in each section; exercises are numbered separately in each section. The end of a definition is marked with $\clubsuit$, the end of an example with $\spadesuit$ and the end of a proof with $\blacksquare$. A statement whose proof is left to the reader ends with $\square$. Every reference to a theorem, definition or exercise is a link that takes you to that block.

### Margins

In the margin, beside the paragraph they belong to, you will find quotations, short biographies of mathematicians, historical notes and the authors' remarks. On a phone the margin notes move into the text. The biographies link to the mathematician's entry in the MacTutor History of Mathematics Archive.

### Terms

Some key terms are underlined with dots in later chapters. Click one to see its short definition.

### Exercises

This mbook adds hints and solutions to the exercises, which the printed book does not have. The hints are numbered and open one at a time, and the solution sits behind a separate button. We suggest you think about an exercise for a while before opening a hint. When the answer to an exercise is a number, you can type your number and check it without the solution being shown.

### Lists

At the end of the book, after the references, come the List of Symbols and the Index. Each line of the list of symbols links to the place where the symbol is first introduced, and each index entry to the place of the term in the text. The address of every section and every block is fixed, so you can send it to others.

# Chapter 1 · Logic

## 1.1 Introduction



::: حاشیه-نقل‌قول
Logic is the beginning of wisdom, not the end of it.
گوینده: Spock, Star Trek VI: The Undiscovered Country
:::

In this chapter we introduce the language of mathematics, namely logic. Logic should be regarded, on the one hand, as a means of guaranteeing the correctness of reasoning and, on the other, as a tool for expressing mathematical concepts and truths. Some people raise the value of logic so high that they regard mathematics as a branch of logic. This view of logic, as a science that encompasses mathematics and the other basic sciences, shows its great importance in conveying scientific findings. On the other hand, although mathematics rests on logic, the formal existence of logic is not possible except with the help of a mathematical outlook, and so separating logic from mathematics is an impossible task.

If we want to lay the basic foundations of logic in a formal way, we must regard it as a non-intuitive structure that resembles a kind of mental game played with abstract pieces called propositions, concepts and axioms. This view of logic makes an intuitive understanding of it hard, and although it has a firm foundation, it is intangible for a learner meeting it for the first time. Therefore, although in this book we hold fast to precision in definitions and axioms, we shall not sacrifice the beauty of an intuitive presentation of logic to this dry precision, and we shall try to take the first steps in the *foundations of mathematics* together in a friendlier way and to advance into these boundless depths.

::: حاشیه-نقل‌قول
Logic will get you from $A$ to $B$. Imagination will take you everywhere.
گوینده: Albert Einstein
سال‌ها: 14 March 1879 – 18 April 1955
:::

Many scientists have tried to devise a single language for introducing and expressing scientific concepts which, while giving generality to scientific findings, would also unify them. Those who first *invented* symbols for this language are the founders of symbolic logic. One cannot say with certainty whether what they did counts as invention or perhaps as a kind of *discovery* of a pre-written truth, for expressing logic by means of symbols. But what matters is that these signs and symbols, whether inventions or discoveries, have made the expression of science firmer and easier.

In *mathematical logic* one tries, by introducing symbols for mathematical expressions and basic definitions and by stating the basic axioms, to present mathematical concepts and statements as formulas. Of course, many mathematicians have also tried to express mathematics free of words and purely by formulas, but this task is so exhausting that hardly anyone has pursued it.

Therefore, as mentioned, our aim in presenting mathematical logic is not to formalise mathematics, but to present symbols and methods that can be used in the first steps. In this way the looseness of the expressions of ordinary, non-scientific language can be reduced as far as possible. The first step is to see which sentences and expressions are entitled to enter our discussion. We call such admissible expressions *propositions*, and we shall devote the first section of this chapter to propositions. Clearly, these expressions can be combined with one another in various ways, and one can study, as it is called, the *algebra of propositions*. We are also interested in knowing how propositions imply one another and how, by placing propositions one after another, one can arrive at an *argument* or a *proof*. This is what will be studied in the later sections of this chapter. In this way we shall obtain the tools needed to express the logic we use in the following chapters.

## 1.2 Propositions



::: حاشیه-آزاد
If the sentence **if a sentence is added to itself, it makes it false** is added to itself, it makes it false.
:::

We saw that the first step in recognising *logical objects* is to identify the admissible sentences that are henceforth entitled to enter our mathematical discussions. Clearly, such sentences are declarative. But which expressions are entitled to enter our *treasury of mathematics*? Does every declarative sentence, merely by being declarative, deserve a place in this treasury? What we expect of a declarative sentence is that, when it is uttered by someone, it has one, and only one, of the two values *true* or *false*. Naturally, we shall not accept *ambiguous* declarative sentences. But can a sentence convey information and yet have neither the value true nor false, or have both the value true and false?

There are sentences that state something, but whose truth or falsity depends on the time and place at which they are uttered. For example, a declarative sentence such as “*it is cold*” depends on when and where it is said. Moreover, we have no precise definition of *being cold*, and so the truth of this sentence is relative: relative to place, time and our definition of cold weather. On the other hand, there are declarative sentences in which the definitions used are completely clear, but our knowledge is not sufficient for us to determine whether they are true or false. For example, the declarative sentence “*there is life on Mars*” is in itself either true or false, although our present knowledge gives no definite answer as to its truth or falsity.

The more interesting part of the discussion concerns sentences in which the definitions used are completely clear and our knowledge suffices to determine whether they are true or false, yet the sentence itself inherently has the problem that it may be *both true and false* or *neither true nor false*. This may seem strange, but consider the following sentence:

*The sentence I am now writing is false.*

::: حاشیه-نقل‌قول
It is never worth a first class man's time to express a majority opinion. By definition, there are plenty of others to do that.
گوینده: Godfrey Harold Hardy
سال‌ها: 7 Feb 1877 – 1 Dec 1947
:::

Clearly we have no problem interpreting what it means for this sentence to be true or false, and its truth does not depend on time or place; nevertheless, it cannot be regarded as true, because if it were true it would imply its own falsity, and moreover it cannot be regarded as false, because its falsity implies its truth.

Now the question is which of these declarative sentences can find a place in our treasury. See the next definition.

::: تعریف
A ⟦ix-1⟧⟦/⟧ *proposition* is a declarative sentence that is either true or false (but not both), even if its truth or falsity is not known to us.
:::

Note that in giving a definition nothing should be missing or superfluous, and moreover the definition must not contain a *contradiction* within itself. In other words, a definition must be *all-inclusive and exclusive*. That a definition must have such properties is based on something we *accept*; otherwise we could give no reason for its being right.

::: حاشیه-آزاد
For the precise definition of *definition* you may consult [[1](#bib-1)] and [[2](#bib-2)].
:::

Note that in the definition above the phrase *but not both* is written in parentheses, because, by a convention we shall state later, whenever we use the word “or” twice (as in “either … or”), this meaning is implied. Also, the phrase *even if its truth or falsity is not known to us* is entirely necessary in this definition, since otherwise one might think that in science we should deal only with things about which we can give an opinion now, and this would hinder the progress of scientific discussion.

::: حاشیه-آزاد
But do we really know the number two?
:::

The truth (being true) or falsity (being false) of a proposition certainly depends on predetermined conventions and previously defined concepts. For example, the expression “*two plus two equals four*” is a true proposition because we know the number two, the concept of addition has been defined for us, and equality has a meaning for us. Of course, the truth of this proposition does not depend on time and place, but it certainly depends on the axioms on which we base our definition of addition. Accordingly, an expression may be true under certain axioms and false under others.

We usually denote propositions by the letters ⟦sym-2⟧⟦/⟧$p$, $q$, $r$ and the like.

::: تعریف
Let $p$ be a proposition. The being true or being false of $p$ is called the ⟦ix-2⟧⟦/⟧ *truth value* of the proposition $p$ and is denoted by ⟦sym-3⟧⟦/⟧$v(p)$. If $p$ is true we say its truth value is ⟦ix-3⟧⟦/⟧ *true* and write $v(p)=1$; otherwise we say the truth value of $p$ is ⟦ix-4⟧⟦/⟧ *false* and write $v(p)=0$.
:::

A few examples will make the matter clearer. Although in later chapters we shall introduce numbers and the axioms governing them precisely, in these examples, to make the discussion concrete, we have to use a little of our prior knowledge about numbers. We bear in mind that these examples are really tools for a better understanding of the concepts, and whether or not we know about the notions mentioned in them will not detract from the rigour of the discussion in introducing the basic concepts.

::: حاشیه-آزاد
Of course, we actually do know that this proposition is true. It is enough to consider two people with $0$ hairs!
:::

::: مثال
Let $p$ be the expression “*at present, there are two people in the world who have the same number of hairs on their heads*”. Then, although for now we do not know whether this sentence is really true or not, in any case the truth value of this proposition is 0 or 1.
:::

::: مثال
Let $p$ be the expression “*$\pi$ is a rational number*”. Anyone with some knowledge of numbers knows that this expression is a false proposition, and so $v(p)=0$. With the axioms we have accepted about numbers and with the definitions we have of $\pi$ and of being rational, this proposition will always be false, and its falsity does not depend on who examines it.
:::

::: مثال
Let $p$ be the expression “*5 is a prime number*”. Based on our knowledge of the concept of being prime, we know that this expression is a true proposition, and so $v(p)=1$.
:::

::: مثال
Let ⟦sym-4⟧⟦/⟧$P$ be the expression “*if $r$ is a positive rational number different from 1, then $\log r$ is an irrational number*”. Then $P$ is a proposition, although determining its truth value requires deeper knowledge about numbers.
:::

All the examples above, except the last one, are instances of a ⟦ix-5⟧⟦/⟧ *simple proposition*, consisting of only one declarative sentence. But the last example is an instance of a ⟦ix-6⟧⟦/⟧ *compound proposition*, meaning that this declarative sentence is made up of several simple sentences that are *connected* to one another by words. That is why we denoted the last proposition by the capital letter $P$. From now on we adopt the convention of using the letters $P$, $Q$, $R$ and so on to denote compound propositions.

::: حاشیه-آزاد
What I now know is that I know nothing.
:::

Some propositions assert something about more than one thing; we call them ⟦ix-7⟧⟦/⟧ *universal propositions*. On the other hand, some propositions assert something about one thing only, and if they depend on several things they only state their relationship. We call such propositions ⟦ix-8⟧⟦/⟧ *particular propositions*. In ordinary language, universal propositions are expressed with the words ⟦ix-9⟧⟦/⟧ *all* and *no*, and particular propositions with the words *some*, *certain* and ⟦ix-10⟧⟦/⟧ *there exists*.

::: مثال
Let $p$ be the expression “*the square of every real number is non-negative*”. Then $p$ is a universal proposition with truth value 1.
:::

::: مثال
Let $p$ be the expression “*half the sum of any two non-negative numbers is not less than the square root of their product*”. Then $p$ is a universal proposition and $v(p)=1$.
:::

::: مثال
Let $p$ be the expression “*for every natural number $n$, the number $4n^2+4n+3$ is divisible by 5*”. Then $p$ is a false universal proposition.
:::

To show that a universal proposition is false it is enough to give a ⟦ix-11⟧⟦/⟧ *counter-example*, that is, to show by giving an example that the universal statement cannot be true. For instance, in the last example we can say that since for $n=1$ we have $4n^2+4n+3=11$, and 11 is not divisible by 5, the universal proposition $p$ is not true.

::: مثال
Let $p$ be the expression “*there exists a prime number that is even*”. Then $p$ is a particular proposition and $v(p)=1$.
:::

::: حاشیه-آزاد
How can we prove that a proposition is neither provable nor refutable?
:::

To show that a particular proposition is true it is enough to give an example that shows it holds. In the last example, since the number 2 is prime and even, $p$ has truth value true. Note that there is a clear difference between the expression “*there exists a prime number that is even*” and the expression “*there exists **only** one prime number that is even*”. For the second expression, giving the example 2 is not enough to show that the proposition is true, since in addition we must show that there is no other even prime number apart from 2.

It is essential to note that there may be many true examples for a true particular proposition, and giving just one of them will prove the truth of the proposition.

::: مثال
Let $p$ be the expression “*some prime numbers are odd*”. Then $p$ is a true particular proposition since, for example, 3 is prime and odd.
:::

Using symbols, so-called *variables*, can make it easier to state propositions, but we need to see what the precise definition of a variable is. Every science speaks about particular objects. For example, mathematics speaks of numbers, sets and functions, chemistry is about elements, and geology speaks of kinds of rock and soil. Hence one can say that the things under discussion in a science form a *universe* in which we carry on our *discourse*.

::: تعریف
The things under discussion in a science are called the ⟦ix-12⟧⟦/⟧ *universe of discourse*.
:::

Now we can define a variable.

::: حاشیه-آزاد
**François Viète, the French mathematician who was born in 1540 and died on 13 Dec 1603, was the first person to use letters to denote unknown and known quantities. In his book In artem analyticam isagoge (Introduction to the Analytic Art) in 1591 he used vowels to denote the unknowns and consonants to denote the knowns.**
:::

::: تعریف
A ⟦ix-13⟧⟦/⟧ *variable* is a word used to name an unspecified object of the universe of discourse.
:::

We usually denote variables by the letters $x$, $y$, $z$ and the like. The use of the letter $x$ for a variable is due to its resemblance to the Greek letter $\chi$, which is pronounced *khi* and is very close to the Arabic word *shay'* (thing).

::: تعریف
Each specified object of the universe of discourse is called a ⟦ix-14⟧⟦/⟧ *particular noun*.
:::

::: مثال
The square root of the number 5, the triangle $ABC$ with sides 3, 4 and 5, the author of the *Bustan*, the first author of the present book, and Iran are examples of particular nouns in different universes of discourse.
:::

Note that to state a particular noun it is not necessary for a description of it to be given. For example, *Hafez* is also a particular noun, but stating a particular noun in this way may cause ambiguity. There may be several people named *Saadi*, but when we say *the author of the Golestan* no ambiguity will arise. Also, if instead of *the triangle $ABC$ with sides 3, 4 and 5* we say only *the triangle $ABC$*, then this particular noun turns into a common noun in the universe of discourse, and hence into a variable.

When a particular noun appears in a proposition, one must pay close attention to what the proposition asserts and in which universe of discourse it is stated. Consider the following two propositions:

*Saadi is from Shiraz.*

*Saadi has five letters.*

The universe of discourse of the first proposition is *people* and the universe of discourse of the second is *words*, and these two are completely different.

::: حاشیه-آزاد
After that, **René Descartes, in his book La Géométrie (Geometry) in 1637, used letters near the end of the alphabet to denote unknowns, a convention that is now accepted by everyone. For example, if you ask someone to solve the equation $ax=b$, they will not ask you which one is the unknown of this equation.**
:::

Sometimes we come across declarative sentences that contain variables. Such sentences cannot be regarded as propositions, but they look like propositions. See the following definition.

::: تعریف
An expression containing one or more variables which turns into a proposition when the variables are uniformly replaced by particular nouns is called a ⟦ix-15⟧⟦/⟧⟦ix-16⟧⟦/⟧ *propositional predicate*, and the resulting proposition is called an ⟦ix-17⟧⟦/⟧ *instance* of that propositional predicate.
:::

Once again, note that this definition is *all-inclusive and exclusive*. What is meant by *uniform replacement*? If, say, the variable $x$ appears in a propositional predicate, one may not put one particular noun in place of $x$ in *some places* and another particular noun in other places. A propositional predicate containing the variable $x$ can be denoted, for example, by the symbol ⟦sym-5⟧⟦/⟧$p(x)$. Likewise, we denote a propositional predicate containing the variables $x$ and $y$ by, for example, $p(x,y)$.

::: مثال
Let $p(x)$ be the expression “*$x$ is a poet*”. Then $p(x)$ is a propositional predicate of which “*Hafez is a poet*” and “*Shamlou is a poet*” are instances.
:::

::: مثال
Let $P(x)$ be the propositional predicate “*$x$ is a poet and the book Golestan was written by $x$*”. Then “*Saadi is a poet and the book Golestan was written by Saadi*” is a true instance of it, but “*Hafez is a poet and the book Golestan was written by Saadi*” is not an instance of this propositional predicate.
:::

::: مثال
Let $p(x,y)$ be the propositional predicate “*$x$ is the father of $y$*”. Then “*Zal is the father of Rostam*” and “*Zal is the father of Zal*” are instances of this propositional predicate.
:::

We bear in mind that uniform replacement of variables by particular nouns does not mean that different particular nouns must be chosen for different variables, and so the second sentence in the example above really is an instance of this propositional predicate, although it is obviously false.

::: تعریف
A ⟦ix-18⟧⟦/⟧ *pseudo-noun* is an expression containing one or more variables which turns into a particular noun when they are uniformly replaced by particular nouns.
:::

For example, the book $x$, which turns into the particular noun *the book Golestan* when $x$ is replaced by Golestan.

::: حاشیه-آزاد
Although the word “much” means a great deal, this four-letter word itself does not have the property of being much.
:::

Sometimes a propositional predicate is also called a ⟦ix-19⟧⟦/⟧ *property*. For example, the propositional predicate $x$ *is even* can also be expressed as *$x$ has the property of being even*. Properties are usually denoted by the letters ⟦sym-6⟧⟦/⟧$F$, $G$ and the like. For example, if $F$ is the property of *being even*, then we can denote the propositional predicate *$x$ is even* by $F(x)$. This way of denoting a propositional predicate is nothing new, and it would make no difference if we denoted it by $p(x)$. Thus, for example, $F(2)$ will be a true proposition and $F(3)$ a false one. On the other hand, one can say that every property determines a propositional predicate.

As we saw, by the definition of a propositional predicate, one can turn it into a proposition by uniformly replacing its variables by particular nouns. But this is not the only way of turning a propositional predicate into a proposition, and there are other ways too. Before we describe these ways, one point is important.

::: حاشیه-آزاد
Are $\sum_{i=1}^n i^2$ and $\sum_{j=1}^nj^2$ the same? Are $\sum_{i=1}^n i^2$ and $\sum_{i=1}^mi^2$ the same?
:::

Consider the propositional predicate “*$x$ is a prime number*”. Clearly, since the variables $x$ and $y$ are different, the meaning of this propositional predicate is completely different from that of the expression “*$y$ is a prime number*”. For example, one can take $x$ to be the number 2, so that a true proposition results, whereas $y$ may be the number 6, in which case the second expression will be false. But, for example, in the expression “*the sum of the natural $k$'s less than or equal to 10 is 55*”, the role of the variable $k$ in this expression is only apparent, and any other variable can be put in its place without changing the meaning of the expression.

::: تعریف
Let $p(x)$ be an expression whose meaning depends on the variable $x$. Then the variable $x$ is called a ⟦ix-20⟧⟦/⟧ *free variable*. Otherwise we say that the variable $x$ is a ⟦ix-21⟧⟦/⟧ *bound* or *apparent variable* for the expression $p(x)$.
:::

To get a better idea of the reason for choosing these two terms, note that in the first case our variable is free and, in fact, the meaning of our expression depends on the variable, whereas in the second case the variable is bound to the expression and is not free to change the meaning of the expression by changing.

Now let $F(x)$ be a property stated for the variable $x$. One can place the phrase *for every $x$*, or equivalently *whatever $x$ may be*, before $F(x)$ so that this propositional predicate turns into a proposition. For example, if $F$ is the property of being even, then “*for every $x$, $x$ is an even number*”, or equivalently the expression “*whatever $x$ may be, $x$ is an even number*”, is no longer a propositional predicate but a proposition, which has the value false. This proposition is a universal proposition, and the variable $x$ in it is an apparent or bound variable. The last expression can be stated more simply as “*every number is even*”, which is clearly independent of any kind of variable.

In the same way one can place the phrase *there is an $x$ such that*, or equivalently *there exists an $x$ such that*, before $F(x)$ so that this propositional predicate turns into a proposition. For example, the expression “*there is an $x$ such that $x$ is even*”, or equivalently the expression “*there exists an $x$ such that $x$ is an even number*”, is no longer a propositional predicate but a proposition, which will have the value true. This proposition is a particular proposition, and the variable $x$ in it is an apparent or bound variable. This expression can also be stated as “*there is a number that is even*”, which contains no variable.

::: حاشیه-آزاد
Note the letter «ی» (ye) in the Persian “$x$ ی”, which here plays the role of “an”. Since “ex” ends in the letter «س» (sin), we write “$x$ ی”, whereas for $a$, for example, one must write “$a$ یی”.
:::

::: حاشیه-آزاد
“Nothing” does not exist!
:::

::: تعریف
The expressions “*for every*” and “*there exists*” are called the ⟦ix-22⟧⟦/⟧ *universal quantifier* and the ⟦ix-23⟧⟦/⟧ *existential quantifier* respectively. We denote these two expressions by the symbols ⟦sym-7⟧⟦/⟧$\forall$ and $\exists$ respectively.
:::

Hence, if $F$ is the property of being even, then $\forall x F(x)$ means every number is even and $\exists x F(x)$ means there exists a number that is even. Note that writing the expressions $\forall x;F(x)$ or $\forall x:F(x)$ is completely meaningless, and just as in writing ordinary language we do not generously squander the marks $.$, $;$ and $:$ between our sentences, in mathematics too we have no right to use any symbol anywhere. What matters is that in this book we are learning the grammar of mathematical writing, and so we do not allow even the smallest symbol to be used inappropriately.

We saw that compound propositions can be created from simple propositions. Now we are ready to study compound propositions and the *algebra of propositions*.

## 1.3 Propositional Connectives



In this section we introduce the connectives between [[proposition|propositions]]. Note that there is a clear difference between *connectives* (*rabet-ha*) and *relations* (*ravabet*). In fact, the first is the plural of *rabet* (connective) and the second the plural of *rabeteh* (relation). Of course, in later chapters we shall also introduce relations, but what concerns us in this section is a connective, not a relation.

::: تعریف
A word or words that turn one or two simple or compound propositions into a new proposition are called a ⟦ix-24⟧⟦/⟧ *connective*.
:::

In ordinary language too we use many connectives to link sentences to one another. The only connective that turns one proposition into a new proposition is the negation connective.

::: حاشیه-آزاد
Is it really not the case that it is not the case that $p$ means $p$?
:::

::: تعریف
Let $p$ be an arbitrary proposition. The ⟦ix-25⟧⟦/⟧ *negation* of the proposition $p$, denoted by ⟦sym-8⟧⟦/⟧$\sim p$ or $\neg p$, is the proposition whose [[truth value]] is defined by $v(\sim p)=1-v(p)$. The connective $\sim$ is called the ⟦ix-26⟧⟦/⟧ *negation connective*.
:::

::: حاشیه-آزاد
Often, people who meet the term *arbitrary* for the first time do not understand this word correctly, and so it seems necessary to point out that an object of the universe of discourse being arbitrary does not mean that we choose that object *however we like*. So one can take arbitrary to mean *whatever it may be*, but we bear in mind that this *whatever* will not make the object under discussion variable during the course of the discussion, and so its being arbitrary means *given and fixed from then on*; once the object has been chosen, it is treated like a particular noun of the universe of discourse. From now on, even if the word arbitrary is not mentioned in stating results and definitions, our understanding is that the object under discussion is given and fixed from then on.
:::

::: حاشیه-نقل‌قول
There is no sight that is not lit by the radiance of your face,<br>There is no eye that is not indebted to the dust of your door.
گوینده: Khwaja Shams al-Din Muhammad Hafez of Shiraz
:::

You might conclude from this definition that the way the proposition $\sim p$ is expressed in terms of the proposition $p$ is not very important, and that what matters is the truth value of the proposition $\sim p$. For example, if $p$ is the false proposition $2+2=5$, then you might regard the true proposition $3+4=7$ as its negation. This way of understanding the effect of the negation connective on a proposition is what is referred to as *formal logic*. Indeed, in formal logic our knowledge of a proposition is based on its truth value, and we are not concerned with its ordinary meaning in everyday language. Nevertheless, we usually prefer that in an informal statement of the negation of the proposition $p$ some kind of connection between the original proposition and $\sim p$ should be visible. Therefore we often prefer to express $\sim p$ as “*it is not the case that $p$*”. Note that this way of stating the negation of a proposition is the simplest method, one that does not involve our prior knowledge about the universe of discourse under discussion. For example, one might think that the negation of the proposition *it is now night* is *it is now day*, but this is in no way consistent with our definition, because in this view of the negation of a proposition we have, in a sense, brought in our knowledge of day and night as two opposite concepts. Moreover, the negation of being night cannot be taken to be being day, since it may now be neither night nor day. The best and simplest way to state the negation of the proposition *it is now night* is to say *it is not the case that it is now night*, or equivalently to say *it is not night now*. But this latter way of stating a negation requires a kind of careful scrutiny, because sentences are usually not negated simply by negating the verb. For example, it is clear that the negation of the proposition *every human being is diligent* is not the proposition *every human being is not diligent*. The statement of the negation of a proposition should not depend on the way it is read. The noteworthy point is that in a scientific language *clear writing* is very important and should not be sacrificed to *beautiful writing*. Obviously, in literature ambiguity of speech is beautiful and counts as an art, but in mathematics what is beautiful and acceptable is correct writing.

In general, one can draw up a table for a proposition that shows all its possible situations. For example, if two propositions $p$ and $q$ are under discussion, these two propositions may have the four value situations
$$1\mbox{ and }1\hspace{.7cm}1\mbox{ and }0\hspace{.7cm}0\mbox{ and }1\hspace{.7cm}0\mbox{ and }0$$
relative to each other.

::: تعریف
Let $p_1$, $\ldots$, $p_n$ be finitely many propositions. A table showing all the possible cases of the different situations of the truth values of these propositions relative to one another is called the ⟦ix-27⟧⟦/⟧ *truth table* of these propositions.
:::

::: حاشیه-آزاد
We shall speak in detail about the precise concept of a finite number in later chapters. But for the present we assume this notion is known.
:::

::: حاشیه-آزاد
If propositions had three values $0$, $\frac12$ and $1$, how many cases would the value table of $n$ propositions have?
:::

When we have $n$ propositions, there will be $2^n$ different cases in the truth table (why?).

For example, we can display the truth table describing the negation connective for one proposition as follows:

| $p$ | $\sim p$ |
|---|---|
| 1 | 0 |
| 0 | 1 |

::: تعریف
Let $p$ and $q$ be two arbitrary propositions. The ⟦ix-28⟧⟦/⟧ *conjunction* of these two propositions, denoted by ⟦sym-9⟧⟦/⟧$p\wedge q$ or $p\& q$, is the proposition whose truth value is defined by $v(p\wedge q)=v(p)v(q)$. The connective $\wedge$ is called the ⟦ix-29⟧⟦/⟧ *conjunctive connective*.
:::

::: حاشیه-آزاد
Read: $p$ and $q$.
:::

::: حاشیه-آزاد
If propositions had three values $0$, $\frac12$ and $1$, how could negation and conjunction be defined?
:::

The truth table of the conjunctive connective can be displayed as follows:

| $p$ | $q$ | $p\wedge q$ |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 0 |

The question that arises is why negation and conjunction were defined in this way. Not as an answer to this question but as a general explanation, it must be said that asking *why* about a definition lies outside the logical discussion of the subject being studied. Logically, one *should not* explain why a particular definition has been given in a particular form; what matters is that the definition is all-inclusive and exclusive and meets our needs. Clearly, every definition has entered mathematics for a particular purpose and has been put forward on the basis of our intuitive understanding of the subject. The only explanation we can give is that our intuitive understanding of the conjunction of two declarative sentences has suggested to us that we define conjunction in this way. Nevertheless, our intuitive understanding will not prevent us from defining conjunction in any other way, and clearly we are allowed to do this in any way we wish; but we must see whether another definition would be effective.

::: حاشیه-آزاد
The fact of the matter is that this has been done in some non-classical logics, such as *fuzzy logic* or *quantum logic*, and has also yielded remarkable results.
:::

::: تعریف
Let $p$ and $q$ be two arbitrary propositions. The ⟦ix-30⟧⟦/⟧ *logical disjunction* or ⟦ix-31⟧⟦/⟧ *inclusive disjunction* of these two propositions, denoted by ⟦sym-10⟧⟦/⟧$p\vee q$, is the proposition whose truth value is defined by
$$v(p\vee q)=v(p)+v(q)-v(p)v(q)$$
The connective $\vee$ is called the ⟦ix-32⟧⟦/⟧ *disjunctive connective*.
:::

::: حاشیه-آزاد
Read: $p$ or $q$.
:::

::: حاشیه-آزاد
*You are a mathematician if… when you go to a car showroom to buy a car, you tell the salesman: I want a car that is *either* red *or* blue; and then you add under your breath: but not both!*
:::

The truth table of the disjunctive connective can be displayed as follows:

| $p$ | $q$ | $p\vee q$ |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 0 | 0 | 0 |

This definition is one of those cases that does not quite agree with our intuitive conception. Our usual understanding is that when we put *or* between two declarative sentences, the resulting combination is true only when exactly one of the two sentences is true, and not both. This is what appears in the next definition.

::: تعریف
Let $p$ and $q$ be two arbitrary propositions. The ⟦ix-33⟧⟦/⟧ *exclusive disjunction* of these two propositions, denoted by ⟦sym-11⟧⟦/⟧$p\underline{\vee} q$, is the proposition whose truth value is defined by $v(p\underline{\vee} q)=v(p\vee q)(1-v(p)v(q))$. The connective $\underline{\vee}$ is called the ⟦ix-34⟧⟦/⟧ *exclusive disjunctive connective*.
:::

::: حاشیه-آزاد
Read: either $p$ or $q$. Note that using “or” twice (“either … or”) indicates that it is exclusive.
:::

The truth table of the exclusive disjunctive connective can be displayed as follows:

| $p$ | $q$ | $p\underline{\vee} q$ |
|---|---|---|
| 1 | 1 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 0 | 0 | 0 |

But the next combination is highly controversial.

::: حاشیه-آزاد
A *necessary* condition for understanding this course well is that you do not consider this book *sufficient* for study.
:::

::: تعریف
Let $p$ and $q$ be two arbitrary propositions. The ⟦ix-35⟧⟦/⟧ *conditional* of these two propositions, denoted by ⟦sym-12⟧⟦/⟧$p\Rightarrow q$, is the proposition whose truth value is defined by $v(p\Rightarrow q)=1-v(p)(1-v(q))$. The connective $\Rightarrow$ is called the ⟦ix-36⟧⟦/⟧ *conditional connective*. In the combination $p\Rightarrow q$ the proposition $p$ is called the ⟦ix-37⟧⟦/⟧ *antecedent* or ⟦ix-38⟧⟦/⟧ *sufficient condition* or ⟦ix-39⟧⟦/⟧ *hypothesis*, and the proposition $q$ the ⟦ix-40⟧⟦/⟧ *consequent* or ⟦ix-41⟧⟦/⟧ *necessary condition* or ⟦ix-42⟧⟦/⟧ *judgment*.
:::

::: حاشیه-آزاد
Read: if $p$ then $q$.
:::

The truth table of the conditional connective can be displayed as follows:

| $p$ | $q$ | $p\Rightarrow q$ |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 1 |
| 0 | 0 | 1 |

The debate is usually over the third row of this table. Most people think that if the premise of a conditional is false and the conclusion drawn is true, the combination should not be regarded as true. Let us clarify the matter with an example.

::: مثال
Let $p$ be the proposition “*it rains*” and $q$ the proposition “*the ground gets wet*”. The conditional $p\Rightarrow q$ can be expressed as “*if it rains, then the ground gets wet*”. In the case where it rains and the ground gets wet, the value of the compound proposition is true and there is no debate. Likewise, in the cases where it rains and the ground does not get wet, or it does not rain and the ground does not get wet, the matter is clear too. But the debate is about why, in the case where it *has not rained* but *the ground is wet*, the value of $p\Rightarrow q$ is regarded as true. If such a situation occurs, has a counter-example to our conditional proposition been realised? Note the difference between the following two sentences:

*If it rains, then the ground gets wet.*
*Only if it rains does the ground get wet.*

Clearly, if we have said the second sentence, and it has not rained and the ground is wet, then our sentence can be faulted.
:::

::: حاشیه-آزاد
Sometimes, for greater emphasis, in a conjunction whose second proposition has come about in an unwanted way, we say *but* instead of *and*. For example, we say: I studied *but* I did not pass!
:::

::: تعریف
Let $p$ and $q$ be two arbitrary propositions. The ⟦ix-43⟧⟦/⟧ *biconditional* of these two propositions, denoted by ⟦sym-13⟧⟦/⟧$p\Leftrightarrow q$, is the proposition whose truth value is defined by $v(p\Leftrightarrow q)=|v(p)+v(q)-1|$. The connective $\Leftrightarrow$ is called the ⟦ix-44⟧⟦/⟧ *biconditional connective*.
:::

::: حاشیه-آزاد
Read: $p$ if and only if $q$.
:::

::: حاشیه-آزاد
And the *necessary and sufficient* condition for understanding this course well is that you do not consider any book in this field *sufficient* for study.
:::

The truth table of the biconditional connective can be displayed as follows:

| $p$ | $q$ | $p\Leftrightarrow q$ |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |

Sometimes the biconditional $p\Leftrightarrow q$ is also expressed as: ⟦ix-45⟧⟦/⟧ *the necessary and sufficient condition* for $p$ is $q$.

::: تعریف
Let $p\Rightarrow q$ be an arbitrary conditional. The conditional $q\Rightarrow p$ is called the ⟦ix-46⟧⟦/⟧ *converse*, and the conditional $\sim q\Rightarrow\sim p$ the ⟦ix-47⟧⟦/⟧ *contrapositive*, of the conditional proposition $p\Rightarrow q$.
:::

::: حاشیه-آزاد
This conditional being arbitrary means that the propositions $p$ and $q$ are arbitrary.
:::

## 1.4 Rules of Inference



We have seen that, using simple [[proposition|propositions]] and propositional [[connective|connectives]], we can build new compound propositions. Now, however, we want to see how, by combining these propositions, we can link together the pieces of information carried by these declarative sentences, so that from their combination we can express what we are aiming at, namely the *judgment*.

::: حاشیه-آزاد
What I know now is that I know nothing except what I know now.
:::

What usually happens in mathematics is that a number of propositions are brought one after another, so that from a premise, called the hypothesis, we arrive at a conclusion, which we call the judgment. We call this successive chain leading from the hypothesis to the judgment an ⟦ix-48⟧⟦/⟧ *argument*, and our always-true [[conditional]] propositions are exactly the things that may be regarded as the fruits of the mighty tree of mathematics. But what does *being always true* mean? This is what we shall deal with in this section.

As we saw in the previous section, we use the letters $p$, $q$ and the like to denote propositional variables, and we can combine them with one another by means of the symbols $\sim$, $\wedge$, $\vee$, $\underline{\vee}$, $\Rightarrow$ and $\Leftrightarrow$.

::: تعریف
Every expression made up of propositional variables and connective symbols (and possibly parentheses and quantifiers) is called a ⟦ix-49⟧⟦/⟧ *formula*.
:::

But some formulas are meaningless, such as $\Rightarrow\vee p$, while others, such as $(p\Rightarrow q)\vee r$, have a meaning.

::: تعریف
A ⟦ix-50⟧⟦/⟧ *well-structured formula* is a meaningful expression made up of propositional variables and connective symbols (and possibly parentheses and quantifiers).
:::

Since we shall not be dealing with meaningless formulas, from now on by a formula we mean a well-structured formula. Formulas are in fact meaningful compound propositions, and so we denote them by capital letters $P$, $Q$ and the like.

::: حاشیه-آزاد
If every crow is black, then every non-black thing is a non-crow. Therefore, the more instances we see of non-black things that are not crows, the more the truth of this proposition is confirmed!
:::

::: تعریف
Let $P$ be an arbitrary formula. We call $P$ a ⟦ix-51⟧⟦/⟧ *tautology* if and only if $v(P)$ equals 1 for all the different assignments of values to the variables appearing in it.
:::

In other words, $P$ is a tautology if all the numbers in the column of $P$ in its [[truth table]] are equal to 1.

::: مثال
The formula $p\Rightarrow p$ is a tautology. To prove this claim we construct its truth table. We have

| $p$ | $p\Rightarrow p$ |
|---|---|
| 1 | 1 |
| 0 | 1 |

We can also see this without constructing the truth table, since
$$\begin{eqnarray*} v(p\Rightarrow p)&=&1-v(p)(1-v(p))\\&=&1-v(p)+v(p)^2\\ &=&1-v(p)+v(p)\\&=&1. \end{eqnarray*}$$
:::

But the number of rows of a truth table may be large. See the next example.

::: مثال
The formula $((p\Rightarrow q)\Rightarrow r)\Rightarrow(p\Rightarrow(q\Rightarrow r))$ is a tautology. We call this formula $P$ and construct its truth table. We have

| $p$ | $q$ | $r$ | $p\Rightarrow q$ | $(p\Rightarrow q)\Rightarrow r$ | $q\Rightarrow r$ | $p\Rightarrow(q\Rightarrow r)$ | $P$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |

We can also see this without constructing the truth table.
:::

::: حاشیه-آزاد
If propositions had three values, how should the table be filled in?
:::

When the number of propositional variables in a formula is large, the number of rows of the truth table becomes very large, and so it is better to have a definite method for filling in the rows. If the variables appearing in the formula $P$ are, say, $p_1$, $\ldots$, $p_n$, in the first column we write $p_1$ and put 1 in the upper half of the first column and 0 in the lower half. In the second column we write $p_2$ and put 1 in the first quarter, 0 in the next quarter, 1 in the quarter after that and 0 in the last quarter. We continue in this way, at each stage putting half as many 1s as in the previous stage, followed by the same number of 0s. In this way all the $2^n$ different cases are written down, each exactly once.

Sometimes, however, it is not necessary to examine *all* the cases. For example, if the formula $P$ has the form $P_1\Rightarrow P_2$, where $P_1$ and $P_2$ are themselves formulas, then it is *not necessary* to examine the case in which $P_1$ has the value 0, because when the value of $P_1$ is 0, the value of $P$ will be 1 anyway. For instance, in the example above we can argue as follows: only the case in which $(p\Rightarrow q)\Rightarrow r$ has the value 1 needs to be examined. But in that case $p\Rightarrow(q\Rightarrow r)$ must also have the value 1, because otherwise $p$ would have to be true and $q\Rightarrow r$ false, which gives the case $v(p)=1$, $v(q)=1$ and $v(r)=0$. But then we have $v((p\Rightarrow q)\Rightarrow r)=0$, which contradicts our assumption.

::: حاشیه-آزاد
Note that this kind of argument is what will be called *proof by contradiction*, and since we have not yet formally learnt this concept, it may be better to use the truth-table method instead. In any case, the method is mentioned here so that you also become acquainted with the abridged style of argument.
:::

::: حاشیه-نقل‌قول
There can never be surprises in logic.
گوینده: Ludwig Josef Johann Wittgenstein
سال‌ها: 26 April 1889 – 29 April 1951
:::

As we said before, two propositions with the same [[truth value]] are, from our point of view, the same. If $P$ and $Q$ are two propositions, then these two propositions have the same truth value if and only if $P\Leftrightarrow Q$ is true.

::: تعریف
Let $P$ and $Q$ be two arbitrary propositions. We call these two propositions ⟦ix-52⟧⟦/⟧ *equivalent*, and write ⟦sym-14⟧⟦/⟧$P\equiv Q$, if their values are the same, or in other words if $P\Leftrightarrow Q$ is a tautology. Otherwise we say that $P$ and $Q$ are not equivalent and write $P\not\equiv Q$.
:::

::: مثال
Let $p$ and $q$ be two arbitrary propositions. Then $(p\Rightarrow q)\equiv(\sim p\vee q)$. Indeed, letting $P$ be the compound proposition $p\Rightarrow q$ and $Q$ the compound proposition $\sim p\vee q$, we have the following truth table

| $p$ | $q$ | $p\Rightarrow q$ | $\sim p$ | $\sim p\vee q$ | $P\Leftrightarrow Q$ |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 1 | 1 |

This can also easily be checked by computing $v(P\Leftrightarrow Q)$.
:::

::: حاشیه-آزاد
Check the same thing with a truth table.
:::

::: مثال
Let $p$, $q$ and $r$ be three arbitrary propositions. Then
$$\big((p\Rightarrow q)\Rightarrow r\big)\not\equiv \big(p\Rightarrow(q\Rightarrow r)\big).$$
To prove this it suffices to give a counter-example. Suppose $v(p)=v(q)=v(r)=0$. Then we have $v((p\Rightarrow q)\Rightarrow r)=0$ but $v(p\Rightarrow(q\Rightarrow r))=1$. So these two propositions do not have the same truth value.
:::

::: حاشیه-آزاد
This value can be obtained from $v\big(\big((p\Rightarrow q)\Rightarrow r\big)\Leftrightarrow\big(p\Rightarrow(q\Rightarrow r)\big)\big)=0$.
:::

The above example is instructive in that it shows how much the placing of parentheses can affect the meaning of a formula. Both ways of placing the parentheses give meaningful formulas, but, as we saw, the two resulting formulas are not equivalent. Hence $p\Rightarrow q\Rightarrow r$ is devoid of meaning, and presenting successive arguments for solving a problem by putting the symbol $\Rightarrow$ between the expressions is *completely wrong*.

::: حاشیه-آزاد
This wrong way of presenting a solution, which is unfortunately very common, especially at secondary school, neither makes the writing shorter nor makes the material easier to understand. For example, note how meaningless and misleading vague and worthless notation such as $$x=2\Rightarrow x^2=4\Rightarrow x=\pm 2\Rightarrow x=-2$$ is. It is better to avoid writing these symbols until we have learnt how to use them correctly. For further reading on muddle in mathematical writing you may consult [[2](#bib-2)].
:::

::: مثال
Let $p$, $q$ and $r$ be three arbitrary propositions. Then
$$\big(p\wedge(q\wedge r)\big)\equiv \big((p\wedge q)\wedge r\big).$$
Because
$$\begin{eqnarray*} v(p\wedge(q\wedge r))&=&v(p)v(q\wedge r)\\&=&v(p)(v(q)v(r))\\ &=&(v(p)v(q))v(r)\\&=&v(p\wedge q)v(r)\\&=&v((p\wedge q)\wedge r). \end{eqnarray*}$$
:::

Therefore we may write $p\wedge q\wedge r$ without any ambiguity.

::: حاشیه-نقل‌قول
I am as glad when someone else proves a good theorem as when I do it myself.
گوینده: Edmund Georg Hermann Landau
سال‌ها: 14 Feb 1877 – 19 Feb 1938
:::

We said earlier that the main fruit of mathematics consists of judgments which are proved, on the basis of things called hypotheses, by means of a chain of true propositions called reasons. These judgments are always expressed in the form of conditional propositions.

::: تعریف
A true conditional proposition is called a ⟦ix-53⟧⟦/⟧ *theorem*.
:::

In a specialised discussion in a particular branch of mathematics you may also come across the terms ⟦ix-54⟧⟦/⟧ *lemma*, ⟦ix-55⟧⟦/⟧ *corollary*, *judgment* or *proposition*. A lemma is a true conditional proposition that is usually stated before a theorem so that the theorem can be proved on the basis of it. Corollaries are theorems stated immediately after a theorem, whose judgment usually concerns a special case of that theorem. A judgment or proposition is a theorem that is not regarded as very central in the material under discussion.

::: حاشیه-آزاد
Some people use the Persian words *hokm* (judgment) and *gozāreh* (proposition) as translations of the word proposition. In mathematical texts, proposition is used in two different senses: one is our familiar notion, namely declarative sentences that are either true or false, and the other is a word similar to theorem, which is placed as a heading at the beginning of some theorems. For example, in books you see Theorem 3.4 or Proposition 2.7 written.
:::

::: حاشیه-آزاد
Of course, this should not be taken to mean that lemmas have *weak* judgments and that theorems of little importance are called lemmas. On the contrary, it sometimes happens that a lemma is used in the proofs of many famous theorems. For instance, *Zorn's lemma*, which we shall introduce later, is so powerful that many branches of mathematics have benefited greatly from its existence.
:::

What can we draw on in order to give an argument for the truth of a theorem? Tautologies play an important role in giving arguments for theorems, and there are well-known tautologies that we know as the ⟦ix-56⟧⟦/⟧ *rules of inference*. Before we introduce these well-known rules, one point needs to be mentioned.

::: حاشیه-آزاد
This is why at the beginning of proofs one usually writes: suppose $P$ is true (where $P$ is the hypothesis of the theorem).
:::

Since theorems are in the form of conditional propositions, we can represent a theorem in the form $P\Rightarrow Q$. We call $P$ the hypothesis and $Q$ the judgment of this theorem, and we call the argument for getting from the hypothesis to the judgment a ⟦ix-57⟧⟦/⟧ *proof*. We also denote the theorem $P\Rightarrow Q$ by ⟦sym-15⟧⟦/⟧$P\vdash Q$. If we want to give a proof of the theorem $P\vdash Q$, we must argue that in all cases of assigning values to $P$ and $Q$ we have $v(P\Rightarrow Q)=1$. But if $P$ has the value 0, then the value of $P\Rightarrow Q$ is 1 anyway, and nothing remains to be discussed. So we exclude this trivial case from the discussion and *assume* the truth of $P$ in order to *prove* the truth of $Q$. For example, to prove $x=2\vdash x^2=4$, we no longer examine the case $x\neq 2$.

Let us state a small theorem to make the matter clear.

::: حاشیه-آزاد
Note the way the statement of the theorem is presented. Although a theorem should be stated in the form “*if... then...*”, for the reason we gave, we state it in the form “*suppose... then...*”.
:::

::: حاشیه-آزاد
This kind of proof is common among professors!
:::

::: قضیه #st1
Let $p$, $q$ and $r$ be arbitrary propositions and $v((p\Rightarrow q)\Rightarrow r)=1$. Then
:::

$$v(p\Rightarrow(q\Rightarrow r))=1.$$

::: اثبات @st1
Exercise.
:::

::: حاشیه-آزاد
That is a kind of argument too!
:::

We now introduce the rules of inference. The validity of these rules can easily be checked using truth tables. To present these rules we use the symbol $\vdash$. $P$, $Q$, $R$ and $S$ are taken to be arbitrary propositions.

::: قضیه «Law of ⟦ix-58⟧⟦/⟧double negation»
$\sim\sim P\equiv P$. $\square$
:::

::: قضیه «Law of ⟦ix-59⟧⟦/⟧commutativity»
$(P\wedge Q)\equiv (Q\wedge P)$
and $(P\vee Q)\equiv (Q\vee P)$. $\square$
:::

::: حاشیه-آزاد
It is also called interchangeability.
:::

::: قضیه «Law of ⟦ix-60⟧⟦/⟧idempotency»
$(P\wedge P)\equiv P$ and $(P\vee P)\equiv P$. $\square$
:::

::: قضیه «Law of the ⟦ix-61⟧⟦/⟧contrapositive»
$(P\Rightarrow Q)\equiv (\sim Q\Rightarrow\sim P)$. $\square$
:::

::: قضیه «Rule of ⟦ix-62⟧⟦/⟧simplification»
$(P\wedge Q)\vdash P$. $\square$
:::

::: قضیه «Rule of ⟦ix-63⟧⟦/⟧addition»
$P\vdash (P\vee Q)$. $\square$
:::

::: حاشیه-آزاد
It is also called summation.
:::

::: قضیه «Rule of ⟦ix-64⟧⟦/⟧disjunctive syllogism»
$((P\vee Q)\wedge \sim P)\vdash Q$. $\square$
:::

::: قضیه «⟦ix-65⟧⟦/⟧De Morgan's laws»
$\sim(P\wedge Q)\equiv (\sim P\vee\sim Q)$
and $\sim(P\vee Q)\equiv(\sim P\wedge\sim Q)$. $\square$
:::

::: قضیه «Law of ⟦ix-66⟧⟦/⟧associativity»
$((P\wedge Q)\wedge R)\equiv (P\wedge(Q\wedge R))$ and
$((P\vee Q)\vee R)\equiv (P\vee(Q\vee R))$. $\square$
:::

::: قضیه «Law of ⟦ix-67⟧⟦/⟧distributivity»
$(P\wedge(Q\vee R))\equiv ((P\wedge Q)\vee(P\wedge R))$
and $(P\vee(Q\wedge R))\equiv ((P\vee Q)\wedge(P\vee R))$. $\square$
:::

::: حاشیه-آزاد
Check the truth of these judgments with truth tables.
:::

::: قضیه «Rule of ⟦ix-68⟧⟦/⟧logical implication»
$((P\Rightarrow Q)\wedge(Q\Rightarrow R))\vdash (P\Rightarrow R)$. $\square$
:::

::: حاشیه-آزاد
It is also called transitivity.
:::

::: قضیه «Rule of ⟦ix-69⟧⟦/⟧constructive dilemmas»
$((P\Rightarrow Q)\wedge(R\Rightarrow S))\vdash ((P\vee R)\Rightarrow(Q\vee S))$
and $((P\Rightarrow Q)\wedge(R\Rightarrow S))\vdash ((P\wedge R)\Rightarrow(Q\wedge S))$. $\square$
:::

::: قضیه «Rule of ⟦ix-70⟧⟦/⟧destructive dilemmas»
$((P\Rightarrow Q)\wedge(R\Rightarrow S))\vdash ((\sim Q\vee\sim S)\Rightarrow(\sim P\vee\sim R))$
and $((P\Rightarrow Q)\wedge(R\Rightarrow S))\vdash ((\sim Q\wedge\sim S)\Rightarrow(\sim P\wedge\sim R))$. $\square$
:::

::: قضیه «Rule of ⟦ix-71⟧⟦/⟧modus ponens»
$((P\Rightarrow Q)\wedge P)\vdash Q$. $\square$
:::

::: حاشیه-آزاد
It is also called detachment.
:::

::: قضیه «Rule of ⟦ix-72⟧⟦/⟧modus tollens»
$((P\Rightarrow Q)\wedge\sim Q) \vdash \sim P$. $\square$
:::

::: قضیه «Rule of ⟦ix-73⟧⟦/⟧reductio ad absurdum»
$(P\Rightarrow Q)\equiv ((P\wedge\sim Q)\Rightarrow (Q\wedge\sim Q))$. $\square$
:::

::: قضیه «Law of ⟦ix-74⟧⟦/⟧absorption»
$(P\wedge(P\vee Q))\equiv P$ and $(P\vee(P\wedge Q))\equiv P$. $\square$
:::

::: قضیه «Rule of ⟦ix-75⟧⟦/⟧ex falso quodlibet»
$(P\wedge\sim P)\vdash Q$. $\square$
:::

::: حاشیه-آزاد
So it is not a bad idea to memorise the names of these rules.
:::

These rules can be used to give proofs of formal theorems. For this purpose, we first write the hypotheses or premises on lines one below another; we use the rules of inference to arrive at new propositions, write each of these new propositions on a new line with the name of the rule used in front of it, and then bring the judgment with a ⟦sym-16⟧⟦/⟧$\therefore$ sign. Usually the judgment is separated from the other propositions. We call this process an ⟦ix-76⟧⟦/⟧ *inference*. Look at an example of an inference.

::: مثال
We want to prove the following theorem by means of an inference.

$$\begin{array}{ll} (1)~P\Rightarrow Q & \\ (2)~R\Rightarrow S & \\ (3)~(Q\vee S)\Rightarrow\sim T & \\ (4)~T & \\ \hline \\ \therefore \sim P\wedge\sim R & \end{array}$$
The inference can be presented as follows:

$$\begin{array}{ll} (5)~T\Rightarrow \sim(Q\vee S) & \mbox{by (3) and contrapositive} \\ (6)~\sim(Q\vee S) & \mbox{by (5), (4) and modus ponens} \\ (7)~\sim Q\wedge\sim S & \mbox{by (6) and De Morgan} \\ (8)~(\sim Q\wedge\sim S)\Rightarrow (\sim P\wedge\sim R) & \mbox{by (1), (2) and destructive dilemmas} \\ (9)~ \therefore \sim P\wedge\sim R & \mbox{by (7), (8) and modus ponens} \end{array}$$
and hence the judgment holds.
:::

::: حاشیه-آزاد
Is it necessary, assuming the truth of $P$ and $\sim Q_2$, to prove the truth of $Q_1$ as well?
:::

Advanced theorems usually have several hypotheses, and in view of simplification it is natural that during the proof we can use each hypothesis at a particular place. So at each stage some of the hypotheses can be set aside, to be used in their proper place. Also, if a theorem has the form
$$P\vdash (Q_1\vee Q_2)$$
it is usual, in order to prove it, to prove $(P\wedge\sim Q_1)\vdash Q_2$. In a sense, this may be regarded as a use of proof by contradiction. Proof by contradiction is a powerful tool in classical mathematics, and many famous theorems have been proved by means of it. Nevertheless, some schools of mathematics that do not accept the ⟦ix-77⟧⟦/⟧ *law of the excluded middle* do not consider the use of proof by contradiction permissible. This law is what we implicitly accepted in the definition of a proposition: every proposition is either true or false, and so there is no third alternative. This enables us, in order to prove a proposition such as $Q$, to suppose (the contrary hypothesis) that $Q$ is not true and, by showing that $Q$ not being true leads to a contradiction with the hypothesis of the theorem or with some previously known fact, to conclude that the assumption that $Q$ is false is false, and so $Q$ is true.

## 1.5 Quantification Rules



::: حاشیه-آزاد
Write this [[proposition]] in symbolic form: in every book there is a proposition that is not always true.
:::

In the previous section we mentioned that formulas may also contain quantifiers; but according to what rules can we bring quantifiers into our formulas? We call these rules ⟦ix-78⟧⟦/⟧⟦ix-79⟧⟦/⟧ *quantification rules*. The two quantifiers $\forall$ and $\exists$ help us express our universal and particular propositions formally, that is, symbolically. We can even state the propositions of our ordinary language symbolically, using these quantifiers and properties. For example, consider the proposition “*every walnut is round*”. If $F$ is the property of being a walnut and $G$ the property of being round, then this proposition can be expressed as “*for everything, if it has property $F$, then it has property $G$*”, or in other words
$$\forall x(F(x)\Rightarrow G(x)).$$
In the same way, the proposition “*every round thing is not a walnut*” can also be expressed formally. Note that there is an ambiguity in the wording of this last proposition, and the correct understanding of the sentence depends on how it is read. In fact, the precise logical wording of this proposition is “*it is not the case that every round thing is a walnut*”, and
$$\sim\forall x(G(x)\Rightarrow F(x))$$
is its formal expression.

The question that arises is what rules we must observe in writing an expression using symbols. What is certain is that every proposition can be written in symbolic form, since we can, for example, give the proposition the name $P$, and then $P$ will be the symbolic form of our proposition. But what we mean by writing propositions symbolically is that, as far as possible, the constituent parts of compound propositions are named as well. In this way we can better check the logical principles and the [[rules of inference]] for our propositions, and in this way we shall even be able, in everyday conversation, to tell how far what we hear is consistent with the principles of the logical expression of propositions.

::: حاشیه-آزاد
*Someone showed a mathematician a black cow in a field and said: Do you see? All the cows in this country are black! The mathematician paused and said: That is not right. We should say that there is at least one field in this country in which there is at least one cow, at least one side of which is black; we have not yet seen the other side, so we cannot give an opinion about it.*
:::

So we are looking for rules according to which we can write complicated compound propositions as combinations of simple propositions, and of course we intend to do this writing correctly.

Universal propositions, written using the [[universal quantifier]], usually come with a [[conditional]] clause. Of course, every conditional proposition such as $p\Rightarrow q$ can also be written in the form $\sim p\vee q$, and the reason we say that universal propositions *usually* come with conditionals is that this way of putting things sounds more familiar to our ears. For example, the proposition “*every walnut is round*” mentioned above can also be expressed as “*everything either is not a walnut or is round*”, but this kind of wording does not feel very natural to us. So we agree that we shall always state universal propositions with the universal quantifier using conditionals. Hence, if the symbolic form of a proposition begins with $\forall$, we expect a conditional to appear after it.

Likewise, particular propositions, written using the [[existential quantifier]], usually come with a conjunctive clause. Of course, every conjunctive proposition can also be written, using De Morgan's laws, in disjunctive and hence also in conditional form, and the reason we say that particular propositions *usually* come with [[conjunction|conjunctions]] is, again, that this way of putting things sounds more familiar to our ears. For example, the proposition “*there is a round thing that is not a walnut*” can also be expressed as “*there is something whose being round does not imply its being a walnut*”, but this kind of wording does not feel very natural to us either. So we agree that we shall always state particular propositions with the existential quantifier using conjunctions. Hence, if the symbolic form of a proposition begins with $\exists$, we expect a conjunction to appear after it.

::: حاشیه-آزاد
Are the two propositions $\forall x(F(x)\Rightarrow~G(x))$ and $\forall x~F(x) \Rightarrow\forall x~G(x)$ equivalent?
:::

Another issue in symbolic writing is the scope of quantifiers. We adopt the convention that the scope of a quantifier is the simple proposition immediately following it, unless we extend the scope of the quantifier by means of parentheses. For example, the two expressions
$$\forall x(F(x)\Rightarrow G(x))$$
and
$$\forall x F(x)\Rightarrow G(x)$$
have very different meanings. In the first, the variable $x$ is bound to the quantifier throughout the proposition, but in the second, the $x$ that occurs in $F(x)$ is bound to the quantifier, whereas the $x$ appearing in $G(x)$ is free. The first should be read as “*for everything, if it has property $F$ then it also has property $G$*”, and the second is read as “*if everything has property $F$ then $x$ has property $G$*”.

::: حاشیه-آزاد
So far we had not come across the compound proposition $p$ unless $q$, and we had nothing of the kind in our definitions. We adopt the convention that $p$ unless $q$ means $\sim q\Rightarrow p$. Note that the scope of $\sim$, too, is the simple proposition immediately following it, unless we use parentheses.
:::

It is a good idea to try writing a few propositions formally together. The hardest task is to write a poem symbolically.

::: حاشیه-آزاد
Do not get too excited. We are not going to revisit sweet memories of literature class. Anyway, mathematics and literature, although apparently different, have some things in common!
:::

::: مثال #khoda
Consider the couplet

*Whoever stands on the side of the people of God,*<br>*God keeps him from calamity in every state.*

We want to write this couplet in symbolic form. Let $F$ be the property of *being a human being*, $G$ the property of *standing on the side of the people of God*, $H$ *being a state*, and let $K(x,y)$ mean that *God keeps person $x$ from calamity in state $y$*. Although the couplet is not in conditional form, its universality requires us to see it as a conditional. So we can say more simply that *for everything, if it is a human being and stands on the side of the people of God, then God keeps that thing from calamity in every state*. Therefore we can write
$$\forall x((F(x)\wedge G(x))\Rightarrow \forall y(H(y)\Rightarrow K(x,y))).$$
Pay attention to the way the parentheses are placed. All the $x$s must lie within the scope of the quantifier, even the $x$ that appears in $K(x,y)$. Note that since *God* is a particular noun, there is no need to give it a name.
:::

::: حاشیه-آزاد
Poor *Hafez*! Had he known that one day we would bring this calamity upon his poem, perhaps he would never have written it!
:::

::: حاشیه-آزاد
Are the two propositions $\forall x(F(x)\vee~G(x))$ and $\forall x~F(x) \vee\forall x~G(x)$ equivalent?
:::

::: مثال #khanghah
Consider the couplet

*In love there is no difference between the Sufi lodge and the tavern;*<br>*wherever there is a place, there is the radiance of the Beloved's face.*

Let $P$ be the proposition stated in the first hemistich. Since this proposition is simple, there is no need to name its parts. Also let $F$ be the property of *being a place*, $G$ the property of *being existent*, and let $a$ denote the particular noun *the radiance of the Beloved's face*. Also suppose that $K(x,y)$ means *$y$ exists at the place $x$*. Then we can write
$$P\wedge \forall x((F(x)\wedge G(x))\Rightarrow K(x,a)).$$
:::

::: حاشیه-آزاد
Again, with Master Hafez's permission.
:::

In the next example we also write a well-known sentence in symbolic form.

::: مثال #ghadr
Consider the sentence

*If every night were the Night of Qadr, the Night of Qadr would have no qadr*

Note that in this sentence the word *qadr* is used in two different senses: one as part of the particular noun *the Night of Qadr* (the holiest night of the year), and the other in the sense of *having worth*. Let $F$ be the property of *being a night*, $a$ the particular noun *the Night of Qadr*, and $G$ the property of *having worth*. Then we can write
$$\forall x(F(x)\Rightarrow x=a)\Rightarrow \sim G(a).$$
Note that the scope of the quantifier *must not* extend to the consequent of the second conditional, because in fact the above proposition does not say *for every night, if it is the Night of Qadr...*, but says *if every night is the Night of Qadr...*, and these two expressions have very different meanings.
:::

It is a good idea to look at the use of the existential quantifier together as well.

::: مثال #2chiz
We want to write the expression

*there are exactly two things that have property $F$*

in symbolic form. We have
$$\exists x\exists y(y\neq x\wedge F(x)\wedge F(y)\wedge \forall z((z\neq x\wedge z\neq y)\Rightarrow \sim F(z))).$$
Note that we wrote $\exists x\exists y$ and did not write it in the abbreviated form $\exists x,y$.
:::

::: حاشیه-آزاد
This definition is called the epsilon-delta definition of the limit.
:::

::: مثال #had
As a mathematical expression, we write the definition of $\lim_{x\to a}f(x)=\ell$ for a function such as $f:X\to Y$ in symbolic form. We assume that we are familiar with the definition of the limit. We have
$$\forall\varepsilon(\varepsilon>0\Rightarrow\exists\delta(\delta>0\wedge \forall x((x\in X\wedge0<|x-a|<\delta)\Rightarrow |f(x)-\ell|<\varepsilon))).$$
Note that $a$ is a particular noun and is not bound to any quantifier. But if we want to say that the function $f:X\to Y$ has a limit at every point $a$, we must write
$$\begin{eqnarray*}&&\forall a(a\in X\Rightarrow\exists \ell(\ell\in Y\wedge\forall\varepsilon(\varepsilon>0\Rightarrow\\ &&\exists\delta(\delta>0\wedge \forall x((x\in X\wedge0<|x-a|<\delta)\Rightarrow |f(x)-\ell|<\varepsilon))))).\end{eqnarray*}$$
instead.
:::

Note that, according to the rules of writing we are discussing here, writing, for example, $\forall a\in X$ is not permitted, and it must be written exactly in the form given here.

::: حاشیه-آزاد
Let $f_n(x)=\frac{x}n$. Then for every $x$ there is a number $M$ such that for every natural number $n$ we have $|f_n(x)|\leq M$. Can one find a number $M$ such that for every $x$ and every natural number $n$ we have $|f_n(x)|\leq M$?
:::

Another very important point concerning the quantification rules is the order of the quantifiers used in an expression. The following example makes the matter clear.

::: مثال
Take the two expressions
$$\forall x\exists y(x<y)$$
and
$$\exists y\forall x(x<y)$$
into consideration. One might think that these two expressions mean the same thing, but let us see how each should be read. The first says: *for every number there is a number greater than it*, which is clearly true (for example, put $y=x+1$), and the second says: *there is a number greater than all numbers*, which is completely false.
:::

When a variable bound to a quantifier comes after another quantifier, it may be defined depending on the variable of the first quantifier. For example, in the above example, in the first expression the variable $y$ may depend on $x$, and so the choice $y=x+1$ is perfectly justified. But if a variable comes before a quantifier, it cannot be defined depending on the variable of the quantifier after it, and that is why in the second expression of the above example we cannot set $y$ equal to $x+1$.

Now that we are acquainted with the quantification rules, we can turn our attention to the [[negation]] of universal and particular propositions.

## 1.6 Negation



Clearly, putting a $\sim$ sign in front of the [[proposition]] $P$ negates it; but what we mean by negating this proposition is to see how we can express $\sim P$ in a simple form. Some simple identities such as $\sim(P\wedge Q)\equiv (\sim P\vee \sim Q)$, $\sim(P\vee Q)\equiv(\sim P\wedge\sim Q)$ and $\sim(P\Rightarrow Q)\equiv (P\wedge\sim Q)$ may come in handy, but the important question is: what is the [[negation]] of $\forall$ and $\exists$?

::: حاشیه-آزاد
If propositions had three values, how could we define the negation of $\forall xF(x)$?
:::

Our intuition tells us to define $\sim\forall x F(x)$ as $\exists x\sim F(x)$, and $\sim\exists x F(x)$ as $\forall x\sim F(x)$, and we have no choice but to obey it. With these conventions, let us negate the examples of the previous section.

::: حاشیه-آزاد
Of course, we are not really so bound to obey the command of our intuition, and in fact the branches of mathematics that have developed in non-classical logic have perhaps come about through disobeying the orders of intuition.
:::

::: مثال
We return to @khoda. We want to negate the couplet given in that example and write it again in words. We have
$$\begin{eqnarray*}&&\sim\forall x((F(x)\wedge G(x))\Rightarrow \forall y(H(y)\Rightarrow K(x,y)))\\ &&\equiv\exists x\sim((F(x)\wedge G(x))\Rightarrow \forall y(H(y)\Rightarrow K(x,y)))\\ &&\equiv\exists x((F(x)\wedge G(x))\wedge\sim\forall y(H(y)\Rightarrow K(x,y)))\\ &&\equiv\exists x((F(x)\wedge G(x))\wedge\exists y\sim(H(y)\Rightarrow K(x,y)))\\ &&\equiv\exists x((F(x)\wedge G(x))\wedge\exists y(H(y)\wedge\sim K(x,y))).\end{eqnarray*}$$
Therefore the negation of the sentence can be expressed as follows: *there is someone who has stood on the side of the people of God, yet there is a state in which God has not kept him from calamity.*
:::

::: مثال
We return to @khanghah. We have
$$\begin{eqnarray*}&&\sim(P\wedge \forall x((F(x)\wedge G(x))\Rightarrow K(x,a)))\\ &&\equiv(\sim P\vee\sim\forall x((F(x)\wedge G(x))\Rightarrow K(x,a)))\\ &&\equiv(\sim P\vee\exists x\sim((F(x)\wedge G(x))\Rightarrow K(x,a)))\\ &&\equiv(\sim P\vee\exists x((F(x)\wedge G(x))\wedge\sim K(x,a))).\end{eqnarray*}$$
Therefore the negation of the couplet can be expressed as follows: *in love there is a difference between the Sufi lodge and the tavern, or there is a place that exists but where the radiance of the Beloved's face is not*.
:::

::: حاشیه-آزاد
Can you obtain the negation of the proposition directly, without using symbols?
:::

::: مثال
We return to @ghadr. We have
$$\begin{eqnarray*}&&\sim(\forall x(F(x)\Rightarrow x=a)\Rightarrow \sim G(a))\\ &&\equiv(\forall x(F(x)\Rightarrow x=a)\wedge \sim\sim G(a))\\ &&\equiv(\forall x(F(x)\Rightarrow x=a)\wedge G(a)).\end{eqnarray*}$$
Therefore the negation of the sentence can be expressed as follows: *all nights are the Night of Qadr, and yet the Night of Qadr has worth*.
:::

::: مثال
We return to @2chiz. We have
$$\begin{eqnarray*}&&\sim\exists x\exists y(y\neq x\wedge F(x)\wedge F(y)\wedge \forall z((z\neq x\wedge z\neq y)\Rightarrow \sim F(z)))\\ &&\equiv\forall x\forall y\sim(y\neq x\wedge F(x)\wedge F(y)\wedge \forall z((z\neq x\wedge z\neq y)\Rightarrow \sim F(z)))\\ &&\equiv\forall x\forall y(y= x\vee \sim F(x)\vee \sim F(y)\vee \sim\forall z((z\neq x\wedge z\neq y)\Rightarrow \sim F(z)))\\ &&\equiv\forall x\forall y(y= x\vee \sim F(x)\vee \sim F(y)\vee \exists z\sim((z\neq x\wedge z\neq y)\Rightarrow \sim F(z)))\\ &&\equiv\forall x\forall y(y= x\vee \sim F(x)\vee \sim F(y)\vee \exists z((z\neq x\wedge z\neq y)\wedge \sim\sim F(z)))\\ &&\equiv\forall x\forall y(y= x\vee \sim F(x)\vee \sim F(y)\vee \exists z((z\neq x\wedge z\neq y)\wedge F(z)))\end{eqnarray*}$$
Therefore the negation of the sentence can be expressed as follows: *for any two things, the two things are equal, or one of them does not have property $F$, or there is another thing that has property $F$.* In other words, *nothing has property $F$, or only one thing has property $F$, or more than two things have property $F$*.
:::

To make the work simpler one can use a method called the pairing method, as follows: first we write the given proposition in a form in which the symbol $\Rightarrow$ is not used; then we carry out the changes of $\exists$ into $\forall$ and vice versa and of $\wedge$ into $\vee$ and vice versa, remove $\sim$ wherever there is one and insert $\sim$ wherever there is none (except, of course, for the $\sim$ signs in front of quantifiers and parentheses), and we call the resulting proposition the *partner* of the first proposition. The partner of a proposition is its negation.

::: حاشیه-آزاد
For this one can use $(P\Rightarrow Q)\equiv (\sim P\vee Q)$.
:::

## 1.7 Exercises



::: حاشیه-نقل‌قول
Each problem that I solved became a rule which served afterwards to solve other problems.
گوینده: René Descartes
سال‌ها: 31 March 1596 – 11 Feb 1650
:::

::: تمرین #x1-7-1 [محض]
Identify the [[proposition|propositions]] among the following sentences.

$i$. Kamyar is an early riser.

$ii$. Benyamin gets up before 6 o'clock in the morning.

$iii$. Yousef is a hard-working student.

$iv$. Kimia's average mark is 18.

$v$. Kamand is lazy.

$vi$. Negar has a mark below 10.

$vii$. a is the last letter of the Persian alphabet.

$viii$. The Persian letter «س» (sin) has three teeth.

$ix$. Snow is red.

$x$. It is raining today.

$xi$. Sunset in the mountains is beautiful.

$xii$. $2=3$.

$xiii$. The Persian letter «ی» (ye) is one of the undotted letters of the Persian alphabet.
--- راهنمایی 1
By the definition, a proposition is a declarative sentence that is either true or false, even if we do not know its value. Sentences whose truth depends on taste, on a vague definition (such as “being cold”) or on the time and place at which they are said do not count as propositions.
--- راهنمایی 2
For each sentence, ask yourself: could two people who understand the words in the same way disagree about whether it is true? If so, the sentence is not a proposition.
--- پاسخ
$i$. It is not a proposition. “Being an early riser” has no precise definition, and the truth of the sentence is relative.

$ii$. It is a proposition. Six o'clock in the morning is a precise criterion, and the sentence informs us about a particular person.

$iii$. It is not a proposition. “Being hard-working” has no precise definition.

$iv$. It is a proposition. An average mark is a definite number, and the sentence is either true or false.

$v$. It is not a proposition. “Being lazy” is relative and has no definite definition.

$vi$. It is a proposition. “A mark below 10” is entirely definite.

$vii$. It is a proposition (and it is false, since a is not a letter of the Persian alphabet at all).

$viii$. It is a proposition (and it is true).

$ix$. It is a proposition (and it is false).

$x$. It is not a proposition. The truth of this sentence depends on the time and place at which it is said, just like the sentence “it is cold” in the text. If the day and the place are specified, the sentence becomes a proposition.

$xi$. It is not a proposition. Beauty is a matter of taste.

$xii$. It is a proposition (and it is false).

$xiii$. It is a proposition. Its value depends on the convention we adopt about the shape of the letter “ی”, but in any case it is either true or false.

Note that sentences $i$, $iii$ and $v$ become propositions once a precise definition is given (for instance, “an early riser is someone who gets up before 6 o'clock every day”). In fact, sentence $ii$ is just sentence $i$ with such a definition.
:::

::: حاشیه-آزاد
The first few digits of $\pi$ in base two are $11.001001 000011111 10110\ldots$
:::

::: تمرین #x1-7-2 [محض]
In the following expressions, identify the propositions, propositional predicates, particular nouns and pseudo-nouns.

$i$. $\pi$ is one of the Greek letters.

$ii$. $\pi=3.14$.

$iii$. The ratio of the circumference of a circle to its diameter.

$iv$. $y+1$.

$v$. Every integer is even.

$vi$. $\forall b\exists a(a<b)$.

$vii$. The father of $y$ has four houses and six shops.

$viii$. $\log 4-2\log 2$.

$ix$. $\log(a^2)-2\log a$.

$x$. $\log(a^2)-2\log a=0$.

$xi$. $\forall a(\log(a^2)-2\log a=0)$.
--- راهنمایی 1
A particular noun names a definite object, and a proposition gives a piece of information that is true or false. If an expression contains a free variable, it is a pseudo-noun or a propositional predicate. First ask whether the expression “names something” or “gives information”.
--- راهنمایی 2
A variable bound by a quantifier is not free. So an expression all of whose variables are bound is a particular noun or a proposition.
--- پاسخ
$i$. A proposition (true). Its universe of discourse is letters.

$ii$. A proposition (false, since $\pi$ is an irrational number and is not equal to 3.14). Its universe of discourse is numbers.

$iii$. A particular noun. This expression names the definite number $\pi$ and gives no information.

$iv$. A pseudo-noun. Putting a particular noun in place of $y$, for instance $y=2$, gives the particular noun $2+1$.

$v$. A proposition (false, since, for instance, 3 is not even).

$vi$. A proposition. Both variables $a$ and $b$ are bound. This proposition is true in the integers or the real numbers (put $a=b-1$), but if the universe of discourse is the natural numbers it is false, since for $b=1$ there is no natural number less than 1.

$vii$. A propositional predicate. The variable $y$ is free, and putting the name of a particular person in place of $y$ gives a proposition.

$viii$. A particular noun. This expression names a definite number, which is in fact equal to zero.

$ix$. A pseudo-noun. The variable $a$ is free, and, for instance, $a=10$ gives the particular noun $\log 100-2\log 10$.

$x$. A propositional predicate. The variable $a$ is free, and, for instance, $a=10$ gives the proposition $\log 100-2\log 10=0$.

$xi$. A proposition. The variable $a$ is bound by the universal quantifier. If the universe of discourse is the positive real numbers, this proposition is true.
:::

::: تمرین #x1-7-3 [محض]
In the following propositions, determine the universe of discourse of the particular noun about which the proposition informs us.

$i$. 9 is one of the letters of the Latin alphabet.

$ii$. 0 is greater than 1.

$iii$. 9 upside down is 6.

$iv$. Nine upside down is not 6.

$v$. 9 is three times 3.

$vi$. 9 is a perfect square.

$vii$. The Persian word «نُه» (nine) has two letters.
--- راهنمایی 1
As with the two sentences “Saadi is from Shiraz” and “Saadi has four letters” in the text, see what kind of thing the sentence gives information about: a number, a written symbol (a shape) or a word.
--- پاسخ
$i$. The universe of discourse is written symbols (shapes). The sentence gives information about the shape “9”, not about the number nine (and of course it is false).

$ii$. The universe of discourse is numbers (and the proposition is false).

$iii$. The universe of discourse is written symbols. It speaks of the shape of the digit 9, which, turned upside down, gives the shape 6 (and the proposition is true).

$iv$. The universe of discourse is words. It speaks of the word “nine”, which upside down is not the shape 6 (and the proposition is true).

$v$. The universe of discourse is numbers (and the proposition is true).

$vi$. The universe of discourse is numbers (and the proposition is true, since $9=3^2$).

$vii$. The universe of discourse is words. The word “نُه” (nine) consists of the two letters “ن” and “ه” (and the proposition is true).
:::

::: تمرین #x1-7-4 [محض]
In the following expressions, identify the free and apparent (bound) occurrences of the variables. For the propositional predicates and pseudo-nouns, give instances of them, and change the apparent variables into other variables that have not appeared.

$i$. The fractional part of $a$.

$ii$. The fractional part of $a$, where $a+3=4.25$.

$iii$. $z<-1$ and for every $z$ we have $z^2+1>0$.

$iv$. For every $a$ there is a number $b$ such that $a+b=1$.

$v$. The sequence whose general term is $\frac1{2n+1}$.

$vi$. $\frac{2i+1}{i^2+1}$ and $\frac{2v+1}{i^2+1}$.

$vii$. $\sum_{i=1}^n\sum_{v=i}^m\frac{2v+1}{i^2+1}$, $\sum_{v=i}^m\frac{2v+1}{i^2+1}$ and $\sum_{i=1}^n\frac{2j}{j^2+1}$. (Assuming that $n$ and $m$ are two particular nouns.)
--- راهنمایی 1
A variable is free if the meaning of the expression depends on it. A variable that is bound by a quantifier, or plays the role of a “counter” in a sum or a sequence, or is uniquely determined by a condition, is apparent and can be replaced by another letter.
--- راهنمایی 2
Remember the convention of the text: the scope of a quantifier is the simple proposition immediately following it, unless parentheses extend it. In $vi$ and $vii$, pay attention to which letters really are counters of the sum.
--- پاسخ
$i$. The variable $a$ is free and the expression is a pseudo-noun. An instance: “the fractional part of 2.5”, which is a particular noun and equals 0.5. It has no apparent variable.

$ii$. The variable $a$ is apparent, since the condition $a+3=4.25$ determines it uniquely ($a=1.25$). So the expression is a particular noun (equal to 0.25). Changing the variable: “the fractional part of $b$, where $b+3=4.25$”.

$iii$. The variable $z$ in $z<-1$ is free, but the second $z$ is bound by the quantifier “for every”. So the expression is a propositional predicate. An instance: $z=-2$ gives the true proposition “$-2<-1$ and for every $z$ we have $z^2+1>0$”. Changing the apparent variable: “$z<-1$ and for every $w$ we have $w^2+1>0$”, that is, $z<-1\wedge\forall w(w^2+1>0)$.

$iv$. Both variables $a$ and $b$ are apparent and the expression is a proposition (true in the integers or the real numbers, since one can take $b=1-a$). Changing the variables: $\forall x\exists y(x+y=1)$.

$v$. The variable $n$ is apparent and the expression is a particular noun (the sequence $\frac13,\frac15,\frac17,\ldots$). Changing the variable: “the sequence whose general term is $\frac1{2k+1}$”.

$vi$. In $\frac{2i+1}{i^2+1}$ the variable $i$ is free, and in $\frac{2v+1}{i^2+1}$ both variables $i$ and $v$ are free. Both are pseudo-nouns. Instances: with $i=1$ the first expression becomes the particular noun $\frac32$, and with $i=1$ and $v=2$ the second expression becomes the particular noun $\frac52$. They have no apparent variables.

$vii$. In $\sum_{i=1}^n\sum_{v=i}^m\frac{2v+1}{i^2+1}$ both variables $i$ and $v$ are apparent, and since $n$ and $m$ are particular nouns, the expression is a particular noun. Changing the variables: $\sum_{k=1}^n\sum_{\ell=k}^m\frac{2\ell+1}{k^2+1}$.

In $\sum_{v=i}^m\frac{2v+1}{i^2+1}$ the variable $v$ is apparent and $i$ is free, so the expression is a pseudo-noun. An instance: $i=1$ gives the particular noun $\sum_{v=1}^m\frac{2v+1}2=\frac{m^2+2m}2$. Changing the apparent variable: $\sum_{u=i}^m\frac{2u+1}{i^2+1}$.

In $\sum_{i=1}^n\frac{2j}{j^2+1}$ the variable $i$ is apparent (and does not even appear in the general term) and $j$ is free, so the expression is a pseudo-noun, and in fact it equals $\frac{2nj}{j^2+1}$. An instance: $j=1$ gives the particular noun $\sum_{i=1}^n1=n$. Changing the apparent variable: $\sum_{k=1}^n\frac{2j}{j^2+1}$.
:::

::: تمرین #x1-7-5 [محض]
Are the following propositions equivalent?

If $x>0$ then for every $x$ we have $x^2>0$.
If $y>0$ then for every $y$ we have $y^2>0$.

Write these propositions in symbolic form.
--- راهنمایی 1
In each sentence, compare the variable of the antecedent with the variable that comes after “for every”. Which one is free and which one is bound?
--- راهنمایی 2
Think of the example in the text about “$x$ is a prime number” and “$y$ is a prime number”.
--- پاسخ
The symbolic forms of the two sentences are:
$$x>0\Rightarrow\forall x(x^2>0)\qquad\mbox{and}\qquad y>0\Rightarrow\forall y(y^2>0).$$
In both, the variable of the consequent is bound by the quantifier, and so the two consequents $\forall x(x^2>0)$ and $\forall y(y^2>0)$ are one and the same proposition. But the variable of the antecedent is free. So these two expressions are not propositions but propositional predicates, one depending on $x$ and the other on $y$.

Therefore the two are not equivalent, just as “$x$ is a prime number” and “$y$ is a prime number” do not mean the same thing. For instance, in the real numbers the consequent $\forall x(x^2>0)$ is false (since $0^2=0$). So the first sentence is just $\sim(x>0)$ and the second is just $\sim(y>0)$. If $x$ is 1 and $y$ is $-1$, the first is false and the second is true.
:::

::: تمرین #x1-7-6 [محض]
Let $p$ be the proposition “*he has passed the exam*” and $q$ the proposition “*he is happy*”. Write the following propositions in English.

$i$. $p\wedge q$.

$ii$. $\sim p\wedge q$.

$iii$. $p\Rightarrow \sim q$.

$iv$. $p\vee q$.

$v$. $\sim q\Rightarrow p$.

$vi$. $\sim(p\Rightarrow q)$.

$vii$. $\sim(q\Rightarrow p)$.

$viii$. $\sim q\Rightarrow\sim p$.
--- راهنمایی 1
The symbol $\sim$ acts only on the simple proposition immediately following it, unless parentheses are used. Read $\sim(p\Rightarrow q)$ as “it is not the case that if … then …”, or use $\sim(p\Rightarrow q)\equiv(p\wedge\sim q)$.
--- پاسخ
$i$. He has passed the exam and he is happy.

$ii$. He has not passed the exam and (but) he is happy.

$iii$. If he has passed the exam then he is not happy.

$iv$. He has passed the exam or he is happy (and both may hold).

$v$. If he is not happy then he has passed the exam. By the convention of the text about “unless”, one can say: he has passed the exam unless he is happy.

$vi$. It is not the case that if he has passed the exam then he is happy. Put more simply: he has passed the exam but he is not happy.

$vii$. It is not the case that if he is happy then he has passed the exam. Put more simply: he is happy but he has not passed the exam.

$viii$. If he is not happy then he has not passed the exam. (This is the contrapositive of $p\Rightarrow q$.)
:::

::: حاشیه-نقل‌قول
If I feel unhappy, I do mathematics to become happy. If I am happy, I do mathematics to keep happy.
گوینده: Paul Turán
سال‌ها: 28 Aug 1910 – 26 Sept 1976
:::

::: تمرین #x1-7-7 [محض]
Write the following propositions in symbolic form.

$i$. If he has passed the exam then he is happy.

$ii$. He is happy but has not passed the exam.

$iii$. His being happy is not a sufficient condition for passing the exam.

$iv$. A necessary condition for being happy is passing the exam.

$v$. He is happy and has passed the exam.

$vi$. Either he is not happy or he has not passed the exam.

$vii$. If he is happy then he has passed the exam.

$viii$. It is not the case that he is both happy and has passed the exam.

$ix$. Every round thing is a walnut.

$x$. It is not the case that every round thing is a walnut.

$xi$. For every number there exists a number greater than it.

$xii$. Between any two integers there exists an integer.

$xiii$. Between two consecutive integers there is no integer.

$xiv$. 1 is the smallest natural number.

$xv$. There is at least one thing that has property $F$.

$xvi$. There is only one thing that has property $F$.

$xvii$. There are at most two things that have property $F$.

$xviii$. There are at least two things that have property $F$.
--- راهنمایی 1
For $i$ to $viii$, let $p$ be “he has passed the exam” and $q$ be “he is happy”. Remember that in $p\Rightarrow q$ the proposition $p$ is the sufficient condition and $q$ the necessary condition, and that “or” occurring twice signals exclusive disjunction.
--- راهنمایی 2
For the rest, use quantifiers and follow the convention of the text: after $\forall$ bring a conditional and after $\exists$ a conjunction. For “only one”, “at most two” and “at least two”, make use of equality and inequality of variables (see the example “exactly two things” in the text).
--- پاسخ
Let $p$ be the proposition “he has passed the exam” and $q$ the proposition “he is happy”.

$i$. $p\Rightarrow q$.

$ii$. $q\wedge\sim p$.

$iii$. $\sim(q\Rightarrow p)$.

$iv$. $q\Rightarrow p$, since passing is a necessary condition for being happy, that is, passing is the consequent.

$v$. $q\wedge p$.

$vi$. $\sim q\,\underline{\vee}\sim p$. By the convention of the text, “or” occurring twice signals exclusive disjunction.

$vii$. $q\Rightarrow p$.

$viii$. $\sim(q\wedge p)$.

$ix$. Let $F$ be the property of being a walnut and $G$ the property of being round. We have $\forall x(G(x)\Rightarrow F(x))$.

$x$. $\sim\forall x(G(x)\Rightarrow F(x))$.

$xi$. With numbers as the universe of discourse: $\forall x\exists y(x<y)$.

$xii$. Let $Z(x)$ mean “$x$ is an integer”. We have
$$\forall x\forall y((Z(x)\wedge Z(y)\wedge x<y)\Rightarrow\exists z(Z(z)\wedge x<z\wedge z<y)).$$
(This proposition is false, since there is no integer between 1 and 2.)

$xiii$. $\forall x\forall y((Z(x)\wedge y=x+1)\Rightarrow\sim\exists z(Z(z)\wedge x<z\wedge z<y))$.

$xiv$. Let $N(x)$ mean “$x$ is a natural number”. We have $N(1)\wedge\forall x(N(x)\Rightarrow 1\leq x)$.

$xv$. $\exists x F(x)$.

$xvi$. $\exists x(F(x)\wedge\forall y(F(y)\Rightarrow y=x))$.

$xvii$. $\forall x\forall y\forall z((F(x)\wedge F(y)\wedge F(z))\Rightarrow(x=y\vee x=z\vee y=z))$. That is, of any three things that have property $F$, two are the same.

$xviii$. $\exists x\exists y(x\neq y\wedge F(x)\wedge F(y))$.
:::

::: تمرین #x1-7-8 [محض]
Find the [[negation|negations]] of the propositions of @x1-7-7 using the partner principle and write them in English.
--- راهنمایی 1
Start from the symbolic forms of the propositions of @x1-7-7.
--- راهنمایی 2
The pairing method: first turn each $A\Rightarrow B$ into $\sim A\vee B$ and take the negations in front of parentheses or quantifiers inside. Then interchange $\forall$ and $\exists$ and interchange $\wedge$ and $\vee$, remove every $\sim$, and put $\sim$ in front of every simple proposition that has no $\sim$ (for instance, $x=y$ becomes $x\neq y$).
--- پاسخ
With the notation of @x1-7-7 the negations are as follows.

$i$. $p\Rightarrow q\equiv\sim p\vee q$, and its partner is $p\wedge\sim q$: he has passed the exam but he is not happy.

$ii$. The partner of $q\wedge\sim p$ is $\sim q\vee p$: he is not happy or he has passed the exam.

$iii$. $\sim(q\Rightarrow p)\equiv q\wedge\sim p$, and its partner is $\sim q\vee p\equiv(q\Rightarrow p)$: if he is happy then he has passed the exam.

$iv$. $q\Rightarrow p\equiv\sim q\vee p$, and its partner is $q\wedge\sim p$: he is happy but he has not passed the exam.

$v$. The partner of $q\wedge p$ is $\sim q\vee\sim p$: he is not happy or he has not passed the exam.

$vi$. We have $\sim q\,\underline{\vee}\sim p\equiv(\sim q\vee\sim p)\wedge\sim(\sim q\wedge\sim p)\equiv(\sim q\vee\sim p)\wedge(q\vee p)$. Its partner is $(q\wedge p)\vee(\sim q\wedge\sim p)$, which is just $q\Leftrightarrow p$: he is happy if and only if he has passed the exam.

$vii$. As in $iv$: he is happy but he has not passed the exam.

$viii$. $\sim(q\wedge p)\equiv\sim q\vee\sim p$, and its partner is $q\wedge p$: he is happy and he has passed the exam.

$ix$. $\forall x(\sim G(x)\vee F(x))$, and its partner is $\exists x(G(x)\wedge\sim F(x))$: there is a round thing that is not a walnut.

$x$. $\sim\forall x(G(x)\Rightarrow F(x))\equiv\exists x(G(x)\wedge\sim F(x))$, and its partner is $\forall x(\sim G(x)\vee F(x))$: every round thing is a walnut.

$xi$. The partner of $\forall x\exists y(x<y)$ is $\exists x\forall y\sim(x<y)$: there is a number than which no number is greater.

$xii$. The form without conditionals is $\forall x\forall y(\sim Z(x)\vee\sim Z(y)\vee\sim(x<y)\vee\exists z(Z(z)\wedge x<z\wedge z<y))$, and its partner is
$$\exists x\exists y(Z(x)\wedge Z(y)\wedge x<y\wedge\forall z(\sim Z(z)\vee\sim(x<z)\vee\sim(z<y))).$$
That is: there are two integers between which there is no integer.

$xiii$. Taking the negation inside, the form without conditionals is $\forall x\forall y(\sim Z(x)\vee y\neq x+1\vee\forall z(\sim Z(z)\vee\sim(x<z)\vee\sim(z<y)))$, and its partner is
$$\exists x\exists y(Z(x)\wedge y=x+1\wedge\exists z(Z(z)\wedge x<z\wedge z<y)).$$
That is: there are two consecutive integers between which there is an integer.

$xiv$. $N(1)\wedge\forall x(\sim N(x)\vee 1\leq x)$, and its partner is $\sim N(1)\vee\exists x(N(x)\wedge\sim(1\leq x))$: 1 is not a natural number or there is a natural number less than 1.

$xv$. The partner of $\exists xF(x)$ is $\forall x\sim F(x)$: for everything, that thing does not have property $F$. Put more simply, nothing has property $F$.

$xvi$. $\exists x(F(x)\wedge\forall y(\sim F(y)\vee y=x))$, and its partner is $\forall x(\sim F(x)\vee\exists y(F(y)\wedge y\neq x))$: everything either does not have property $F$ or there is something else that also has property $F$. In other words, nothing has property $F$ or at least two things have property $F$.

$xvii$. $\forall x\forall y\forall z(\sim F(x)\vee\sim F(y)\vee\sim F(z)\vee x=y\vee x=z\vee y=z)$, and its partner
$$\exists x\exists y\exists z(F(x)\wedge F(y)\wedge F(z)\wedge x\neq y\wedge x\neq z\wedge y\neq z)$$
is: there are at least three things that have property $F$.

$xviii$. The partner of $\exists x\exists y(x\neq y\wedge F(x)\wedge F(y))$ is $\forall x\forall y(x=y\vee\sim F(x)\vee\sim F(y))$: there is at most one thing that has property $F$.
:::

::: تمرین #x1-7-9 [محض]
Write the following verses in symbolic form.

*If that Turk of Shiraz would take my heart in hand,*
*for his Hindu mole I would give Samarkand and Bukhara.*
*If you give me poison, I shall drink it like honey,*
*on condition that you do not hand me over to the rival.*

Then obtain their negations and write them in English.
--- راهنمایی 1
First rewrite each verse in plain language in the form “if … then …”. In the second verse, “on condition that” adds another condition to the antecedent.
--- راهنمایی 2
To negate, use $\sim(A\Rightarrow B)\equiv(A\wedge\sim B)$ and De Morgan's law.
--- پاسخ
First verse. Let $P$ be the proposition “that Turk of Shiraz takes my heart in hand”, $Q$ the proposition “I give Samarkand for his Hindu mole” and $R$ the proposition “I give Bukhara for his Hindu mole”. The symbolic form of the verse is:
$$P\Rightarrow(Q\wedge R).$$
Its negation:
$$\sim(P\Rightarrow(Q\wedge R))\equiv P\wedge\sim(Q\wedge R)\equiv P\wedge(\sim Q\vee\sim R).$$
That is: that Turk of Shiraz takes my heart in hand, but I do not give Samarkand or Bukhara for his Hindu mole.

Second verse. Let $S$ be the proposition “you give me poison”, $T$ the proposition “I drink that poison like honey” and $U$ the proposition “you hand me over to the rival”. The meaning of the verse is that if you give me poison and do not hand me over to the rival, then I drink it like honey. So
$$(S\wedge\sim U)\Rightarrow T.$$
Its negation:
$$\sim((S\wedge\sim U)\Rightarrow T)\equiv S\wedge\sim U\wedge\sim T.$$
That is: you give me poison and do not hand me over to the rival, but I do not drink it like honey.
:::

::: حاشیه-نقل‌قول
If I am given a formula, and I am ignorant of its meaning, it cannot teach me anything, but if I already know it what does the formula teach me?
گوینده: St. Augustine
سال‌ها: 354–430
:::

::: حاشیه-آزاد
Is studying the lesson a necessary condition or a sufficient condition for getting a good mark?
:::

::: تمرین #x1-7-10 [محض]
Using the [[rules of inference]], give reasons for the following judgments.

$i$. Kamyar passes the exam or gets a mark of 9. Kamyar does not get a mark of 9. Therefore Kamyar passes the exam.

$ii$. If it rains, the weather turns cold. The weather does not turn cold or it snows. It does not snow. Therefore it does not rain.

$iii$. If it rains, the grass turns green. If the grass turns green, the sheep do not perish. The sheep perish or the herders' situation improves. The herders' situation does not improve. Therefore it does not rain.

$iv$. If wages rise, prices go up. Prices do not go up. So wages do not rise.

$v$. If wages rise, prices go up. If prices go up, inflation increases. Therefore if wages rise, inflation increases.

$vi$. A sufficient condition for Parviz to have a good reputation among people is that, if he has capital, he has earned it honestly. Parviz does not have a good reputation among people. So Parviz has capital but has not earned it honestly.

$vii$. A necessary condition for it to be the case that, if someone works, he can continue his work, is that he has suitable food and housing. He does not have suitable food. So he works but cannot continue his work.

$viii$. If someone becomes a bank employee, then if he has four years of work experience, the bank gives him a loan for buying a house. The bank does not give him a loan. Therefore he is not a bank employee or he does not have four years of work experience.

$ix$. If we have capital, we buy a house with it. If we buy a house, we let it out. If we let it out, we make our living from the rent. If we make our living, we do not work. If we do not work, we fall ill. We do not fall ill, so we have no capital.

$x$. If the exam is held, then if he has studied the lesson he gets a good mark. The exam was held but he did not get a good mark. So he had not studied the lesson.
--- راهنمایی 1
In each argument, assign a letter to each simple sentence, write the premises and the conclusion in symbolic form, and then get from the premises to the conclusion using the rules of inference in the text (disjunctive syllogism, modus ponens, modus tollens, logical implication, De Morgan, …).
--- راهنمایی 2
“A sufficient condition for $A$ is $B$” means $B\Rightarrow A$, and “a necessary condition for $A$ is $B$” means $A\Rightarrow B$. Also remember that $\sim(A\Rightarrow B)\equiv A\wedge\sim B$.
--- پاسخ
$i$. Let $p$: “Kamyar passes the exam” and $q$: “Kamyar gets a mark of 9”. The premises are $p\vee q$ and $\sim q$. By commutativity we have $q\vee p$, and from $q\vee p$ and $\sim q$, $p$ follows by disjunctive syllogism.

$ii$. Let $b$: “it rains”, $s$: “the weather turns cold” and $f$: “it snows”. The premises are $b\Rightarrow s$, $\sim s\vee f$ and $\sim f$. By commutativity we have $f\vee\sim s$, and with $\sim f$ disjunctive syllogism gives $\sim s$. Now from $b\Rightarrow s$ and $\sim s$, $\sim b$ follows by modus tollens.

$iii$. Let $b$: “it rains”, $g$: “the grass turns green”, $t$: “the sheep perish” and $w$: “the herders' situation improves”. The premises are $b\Rightarrow g$, $g\Rightarrow\sim t$, $t\vee w$ and $\sim w$. From $w\vee t$ and $\sim w$ we get $t$ by disjunctive syllogism, and $\sim\sim t$ by double negation. From $g\Rightarrow\sim t$ and $\sim\sim t$ we get $\sim g$ by modus tollens, and then from $b\Rightarrow g$ and $\sim g$, $\sim b$ follows by modus tollens.

$iv$. Let $h$: “wages rise” and $k$: “prices go up”. From $h\Rightarrow k$ and $\sim k$, $\sim h$ follows by modus tollens.

$v$. Let $h$: “wages rise”, $k$: “prices go up” and $m$: “inflation increases”. The premises are $h\Rightarrow k$ and $k\Rightarrow m$. The conclusion is $h\Rightarrow m$, which we get from $h\Rightarrow k$ and $k\Rightarrow m$ by logical implication.

$vi$. Let $v$: “Parviz has a good reputation among people”, $c$: “Parviz has capital” and $d$: “Parviz has earned the capital honestly”. The first premise is $(c\Rightarrow d)\Rightarrow v$ and the second premise is $\sim v$. By modus tollens we get $\sim(c\Rightarrow d)$, which is equivalent to $c\wedge\sim d$. That is, Parviz has capital but has not earned it honestly.

$vii$. Let $k$: “he works”, $e$: “he can continue his work”, $g$: “he has suitable food” and $m$: “he has suitable housing”. The first premise is $(k\Rightarrow e)\Rightarrow(g\wedge m)$ and the second premise is $\sim g$. From $\sim g$ we get $\sim g\vee\sim m$ by addition, and $\sim(g\wedge m)$ by De Morgan. Now by modus tollens $\sim(k\Rightarrow e)$ follows, which is equivalent to $k\wedge\sim e$. That is, he works but cannot continue his work.

$viii$. Let $b$: “he is a bank employee”, $s$: “he has four years of work experience” and $l$: “the bank gives him a loan”. The premises are $b\Rightarrow(s\Rightarrow l)$ and $\sim l$. First note that
$$\begin{aligned}b\Rightarrow(s\Rightarrow l)&\equiv\sim b\vee(\sim s\vee l)\equiv(\sim b\vee\sim s)\vee l\\&\equiv\sim(b\wedge s)\vee l\equiv(b\wedge s)\Rightarrow l,\end{aligned}$$
where we have used $(A\Rightarrow B)\equiv(\sim A\vee B)$, associativity and De Morgan. Now from $(b\wedge s)\Rightarrow l$ and $\sim l$ we get $\sim(b\wedge s)$ by modus tollens, and $\sim b\vee\sim s$ follows by De Morgan.

$ix$. Let $c$: “we have capital”, $h$: “we buy a house”, $e$: “we let the house out”, $m$: “we make our living”, $k$: “we work” and $s$: “we fall ill”. The premises are $c\Rightarrow h$, $h\Rightarrow e$, $e\Rightarrow m$, $m\Rightarrow\sim k$, $\sim k\Rightarrow s$ and $\sim s$. Applying logical implication four times gives $c\Rightarrow s$, and with $\sim s$, $\sim c$ follows by modus tollens.

$x$. Let $a$: “the exam is held”, $t$: “he has studied the lesson” and $g$: “he gets a good mark”. The premises are $a\Rightarrow(t\Rightarrow g)$ and $a\wedge\sim g$. By simplification we have $a$ and $\sim g$. From $a$ and the first premise we get $t\Rightarrow g$ by modus ponens, and then with $\sim g$, $\sim t$ follows by modus tollens.
:::

::: تمرین #x1-7-11 [محض]
Construct the [[truth table|truth tables]] of the following propositions and check whether they are [[tautology|tautologies]].

$i$. $((p\Rightarrow q)\wedge(r\Rightarrow s))\Rightarrow((p\vee r)\Rightarrow(q\vee s))$.

$ii$. $((p\Rightarrow q)\wedge(r\Rightarrow s))\Rightarrow((p\wedge r)\Rightarrow(q\wedge s))$.

$iii$. $((p\Rightarrow q)\wedge(q\Rightarrow r))\Rightarrow(p\Rightarrow r)$.

$iv$. $((p\Rightarrow q)\wedge(p\Rightarrow \sim q))\Longleftrightarrow\sim p$.

$v$. $(((p\Rightarrow (q\wedge r))\wedge(r\Rightarrow(p\wedge q)))\vee(p\wedge\sim r))\Longleftrightarrow(r\Rightarrow q)$
--- راهنمایی 1
Construct the tables by the method of the text: four variables need 16 rows and three variables need 8 rows. To shorten the work, give each large part of the formula a name and make a separate column for it.
--- راهنمایی 2
In $i$ to $iii$ it is enough to check only the rows in which the antecedent is true. In $v$, look for a row in which $r$ and $q$ are true but $p$ is false.
--- پاسخ
$i$. Let $A$ be the proposition $(p\Rightarrow q)\wedge(r\Rightarrow s)$ and $B$ the proposition $(p\vee r)\Rightarrow(q\vee s)$.

$$\begin{array}{cccc|ccc} p & q & r & s & A & B & A\Rightarrow B \\ \hline 1 & 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 & 1 & 1 & 1 \\ 1 & 1 & 0 & 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 & 0 & 1 & 1 \\ 1 & 0 & 1 & 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 1 & 0 & 1 & 1 \\ 1 & 0 & 0 & 0 & 0 & 0 & 1 \\ 0 & 1 & 1 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 & 1 & 1 & 1 \\ 0 & 1 & 0 & 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 1 & 1 & 1 & 1 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \\ 0 & 0 & 0 & 0 & 1 & 1 & 1 \end{array}$$

The last column is 1 everywhere, so the formula is a tautology. This is exactly the rule of constructive dilemmas.

$ii$. Let $A$ be as above and $C$ the proposition $(p\wedge r)\Rightarrow(q\wedge s)$.

$$\begin{array}{cccc|ccc} p & q & r & s & A & C & A\Rightarrow C \\ \hline 1 & 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 0 & 0 & 0 & 1 \\ 1 & 1 & 0 & 1 & 1 & 1 & 1 \\ 1 & 1 & 0 & 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 & 0 & 0 & 1 \\ 1 & 0 & 1 & 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 1 & 0 & 1 & 1 \\ 1 & 0 & 0 & 0 & 0 & 1 & 1 \\ 0 & 1 & 1 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 & 1 & 1 & 1 \\ 0 & 1 & 0 & 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 1 & 1 & 1 & 1 \\ 0 & 0 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \\ 0 & 0 & 0 & 0 & 1 & 1 & 1 \end{array}$$

The last column is 1 everywhere, so the formula is a tautology. This is the second form of the rule of constructive dilemmas.

$iii$. Let $A$ be the proposition $(p\Rightarrow q)\wedge(q\Rightarrow r)$.

$$\begin{array}{ccc|ccc} p & q & r & A & p\Rightarrow r & A\Rightarrow(p\Rightarrow r) \\ \hline 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 0 & 0 & 0 & 1 \\ 1 & 0 & 1 & 0 & 1 & 1 \\ 1 & 0 & 0 & 0 & 0 & 1 \\ 0 & 1 & 1 & 1 & 1 & 1 \\ 0 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 \end{array}$$

The formula is a tautology. This is exactly the rule of logical implication.

$iv$. Let $A$ be the proposition $(p\Rightarrow q)\wedge(p\Rightarrow\sim q)$.

$$\begin{array}{cc|ccc} p & q & A & \sim p & A\Longleftrightarrow\sim p \\ \hline 1 & 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 & 1 \\ 0 & 1 & 1 & 1 & 1 \\ 0 & 0 & 1 & 1 & 1 \end{array}$$

The formula is a tautology. In other words $A\equiv\sim p$: if $p$ implies both $q$ and $\sim q$, then $p$ is false.

$v$. Let $A$ be the proposition $(p\Rightarrow(q\wedge r))\wedge(r\Rightarrow(p\wedge q))$ and $L$ the proposition $A\vee(p\wedge\sim r)$.

$$\begin{array}{ccc|cccc} p & q & r & A & L & r\Rightarrow q & L\Longleftrightarrow(r\Rightarrow q) \\ \hline 1 & 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 0 & 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 & 1 & 1 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 & 1 & 1 & 1 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{array}$$

This formula is not a tautology. In the row $v(p)=0$, $v(q)=1$ and $v(r)=1$ we have $v(r\Rightarrow(p\wedge q))=0$, and so $v(A)=0$, and since $v(p\wedge\sim r)=0$, we get $v(L)=0$. But $v(r\Rightarrow q)=1$. So the value of the biconditional in this row is 0. In the other seven rows its value is 1.
:::

::: تمرین #x1-7-12 [محض]
Give reasons for the following inference.

$$\begin{array}{ll} (1)P\Rightarrow Q & \\ (2)R\Rightarrow S & \\ (3)(Q\vee S)\Rightarrow\sim T & \\ (4)T & \\ \hline \\ \therefore \sim P\wedge\sim R & \end{array}$$
--- راهنمایی 1
Start with $(4)$ and $(3)$. Since $T$ is true, $\sim T$ is false. So what can be said about $Q\vee S$?
--- راهنمایی 2
From the negation of $Q\vee S$, obtain both $\sim Q$ and $\sim S$ by De Morgan, and then apply modus tollens twice.
--- پاسخ
This is the same inference that was carried out in the example of Section 1.4. Here we give another route, in which modus tollens is used:
$$\begin{array}{ll} (5)~\sim\sim T & \mbox{by (4) and double negation} \\ (6)~\sim(Q\vee S) & \mbox{by (3), (5) and modus tollens} \\ (7)~\sim Q\wedge\sim S & \mbox{by (6) and De Morgan} \\ (8)~\sim Q & \mbox{by (7) and simplification} \\ (9)~\sim S & \mbox{by (7), commutativity and simplification} \\ (10)~\sim P & \mbox{by (1), (8) and modus tollens} \\ (11)~\sim R & \mbox{by (2), (9) and modus tollens} \\ (12)~\therefore\sim P\wedge\sim R & \mbox{by (10), (11) and the definition of conjunction} \end{array}$$
In the last line we used the fact that if $v(\sim P)=v(\sim R)=1$ then $v(\sim P\wedge\sim R)=1\cdot1=1$.
:::

::: تمرین #x1-7-13 [محض]
Give reasons for the following inference.

$$\begin{array}{ll} (1)(P\wedge Q)\Rightarrow R & \\ (2)(P\Rightarrow R)\Rightarrow S & \\ (3)\sim Q\vee T & \\ \hline \\ \therefore ~Q\Rightarrow(S\wedge T) & \end{array}$$
:::

--- راهنمایی 1
The judgment is a conditional. As was said in the text, assume that its antecedent, $Q$, is true and prove that $S\wedge T$ is true.
--- راهنمایی 2
Assuming $Q$, we get from $(3)$ the proposition $T$. For $S$ it is enough to conclude from $(1)$ and $Q$ that $P\Rightarrow R$. To do this, write $(1)$ in the form $\sim P\vee\sim Q\vee R$.
--- پاسخ
We assume that $Q$ is true and prove that $S\wedge T$ is true.
$$\begin{array}{ll} (4)~Q & \mbox{hypothesis (antecedent of the judgment)} \\ (5)~\sim\sim Q & \mbox{by (4) and double negation} \\ (6)~T & \mbox{by (3), (5) and disjunctive syllogism} \\ (7)~\sim(P\wedge Q)\vee R & \mbox{by (1) and }(A\Rightarrow B)\equiv(\sim A\vee B) \\ (8)~(\sim P\vee\sim Q)\vee R & \mbox{by (7) and De Morgan} \\ (9)~\sim Q\vee(\sim P\vee R) & \mbox{by (8), commutativity and associativity} \\ (10)~\sim P\vee R & \mbox{by (9), (5) and disjunctive syllogism} \\ (11)~P\Rightarrow R & \mbox{by (10) and }(A\Rightarrow B)\equiv(\sim A\vee B) \\ (12)~S & \mbox{by (2), (11) and modus ponens} \\ (13)~S\wedge T & \mbox{by (6), (12) and the definition of conjunction} \end{array}$$
So, assuming that $Q$ is true, we have proved that $S\wedge T$ is true. If $Q$ is false, $Q\Rightarrow(S\wedge T)$ is true in any case. Therefore $\therefore~Q\Rightarrow(S\wedge T)$.

As was mentioned, [[reductio ad absurdum|proof by contradiction]] is a powerful tool for solving many mathematical problems. Here we give some examples of problems related to proof by contradiction. Some of the following exercises use concepts that lie outside the topics discussed in this chapter, but it is worth thinking about them in order to realise the importance of the method of solving problems by contradiction.

::: تمرین #x1-7-14 [محض]
Prove that if $n^2$ is an even number then $n$ is also even.
--- راهنمایی 1
Instead of the judgment, prove its contrapositive: if $n$ is odd then $n^2$ is odd. Or, by proof by contradiction, suppose that $n^2$ is even and $n$ is odd.
--- راهنمایی 2
Write the odd number in the form $n=2k+1$ and compute $n^2$.
--- پاسخ
Let $n$ be an integer, let $n^2$ be even, and (contrary hypothesis) let $n$ not be even. Then $n$ is odd and there is an integer $k$ such that $n=2k+1$. So
$$n^2=4k^2+4k+1=2(2k^2+2k)+1,$$
that is, $n^2$ is odd. This contradicts $n^2$ being even, since no integer is both even and odd. Therefore $n$ is even.
:::

::: تمرین #x1-7-15 [محض]
Prove that if $n$ is an arbitrary natural number then $2n-1$ is odd.
--- راهنمایی 1
Suppose that $2n-1$ is even, that is, $2n-1=2k$ for some integer $k$. What does this equality give about the number 1?
--- پاسخ
Let $n$ be a natural number and (contrary hypothesis) let $2n-1$ not be odd. Then $2n-1$ is even and there is an integer $k$ such that $2n-1=2k$. So $1=2(n-k)$, and hence 1 is an even number. But 1 is not even, since if $1=2m$ with $m$ an integer, then $m\geq1$ gives $2m\geq2$ and $m\leq0$ gives $2m\leq0$. This contradiction shows that $2n-1$ is odd.

One can also argue directly: $2n-1=2(n-1)+1$ and $n-1$ is an integer, so $2n-1$ is odd.
:::

::: تمرین #x1-7-16 [محض]
Prove that there is no largest natural number.
--- راهنمایی 1
Suppose that a largest natural number, say $N$, exists. Think about $N+1$.
--- پاسخ
Contrary hypothesis: there is a natural number $N$ such that for every natural number $n$ we have $n\leq N$. Since $N$ is natural, $N+1$ is also a natural number. So by the hypothesis $N+1\leq N$, and hence $1\leq0$, which is false. Therefore there is no largest natural number.
:::

::: تمرین #x1-7-17 [محض]
Prove that there is no smallest positive real number.
--- راهنمایی 1
Suppose that $\varepsilon$ is the smallest positive real number. Think about $\frac\varepsilon2$.
--- پاسخ
Contrary hypothesis: there is a real number $\varepsilon>0$ such that for every real number $x>0$ we have $\varepsilon\leq x$. The number $\frac\varepsilon2$ is real and positive, so by the hypothesis $\varepsilon\leq\frac\varepsilon2$. Multiplying both sides by 2 we get $2\varepsilon\leq\varepsilon$, and hence $\varepsilon\leq0$, which contradicts $\varepsilon$ being positive. Therefore there is no smallest positive real number.
:::

::: تمرین #x1-7-18 [محض]
Prove that $\sqrt2$ is an irrational number.
--- راهنمایی 1
Suppose that $\sqrt2=\frac ab$, where $a$ and $b$ are integers, $b\neq0$ and the fraction is in lowest terms (that is, $a$ and $b$ are not both even).
--- راهنمایی 2
From $a^2=2b^2$ and @x1-7-14 conclude that $a$ is even, then repeat the same for $b$.
--- پاسخ
Contrary hypothesis: $\sqrt2$ is rational. Then there are integers $a$ and $b\neq0$ such that $\sqrt2=\frac ab$. By reducing the fraction we may assume that $a$ and $b$ are not both even (if both are even, we divide the numerator and the denominator by 2, and since $|b|$ cannot become smaller indefinitely, this process stops after a few steps).

From $\sqrt2=\frac ab$ we have $a^2=2b^2$. So $a^2$ is even, and by @x1-7-14 the number $a$ is even. Therefore $a=2c$ for some integer $c$, and so $4c^2=2b^2$, that is, $b^2=2c^2$. So $b^2$ is even, and again by @x1-7-14 the number $b$ is even too. This contradicts the assumption “$a$ and $b$ are not both even”. Therefore $\sqrt2$ is irrational.
:::

::: تمرین #x1-7-19 [محض]
Prove that a cube cannot be made up of finitely many smaller cubes of different sizes.
--- راهنمایی 1
Suppose that the cube has been divided into several smaller cubes of different sizes. The cubes that lie on the bottom face divide the bottom (a square) into squares of different sizes. Consider the smallest of these squares. Can this square touch the edge of the bottom?
--- راهنمایی 2
Show that the smallest square does not touch the edge of the bottom and that its neighbours are larger than it. So the cube corresponding to it sits in a “well”, and on top of it there must be cubes that are smaller still. Repeat this.
--- پاسخ
First we prove an auxiliary claim about squares.

Auxiliary claim. If a square is divided into at least two smaller squares of different sizes, then the smallest square of this division touches no side of the large square.

Proof by contradiction. Suppose that the smallest square $s$ (with side $a$) touches a side of the large square. By rotating the figure we may assume that $s$ sits on the bottom side of the large square. The points just to the right of the right side of $s$ and near the bottom belong to a square of the division that also sits on the bottom side, and since it is larger than $s$, it rises higher than $s$. The same holds on the left (if $s$ is in a corner, then in place of this square there is the side of the large square itself, which also rises higher than $s$, since the side of the large square is longer than $a$). So above $s$ there are two “walls” taller than $s$. The squares that cover the points just above the top side of $s$ must have their bottoms exactly on the top side of $s$ and must not stick out beyond the walls. So the side of each of them is at most $a$. None of them can have side equal to $a$, since the sizes are different. So there is a square smaller than $s$, which is a contradiction.

Now the main claim. Contrary hypothesis: a cube has been divided into finitely many smaller cubes of different sizes. Since each cube is smaller than the large cube, we have at least two cubes. The cubes that lie on the bottom face divide the bottom into at least two squares of different sizes. By the auxiliary claim, the smallest of them does not touch the edges of the bottom and is surrounded on all four sides by larger squares. So the corresponding cube $c_1$ is surrounded on all four sides by cubes that are taller than it. The top face of $c_1$ (which is below the top face of the large cube) must be covered by cubes that stand on it and do not stick out beyond the walls. These cubes divide the top face of $c_1$ into squares of different sizes, and since none of them is the same size as $c_1$, there are at least two of them.

Now we apply the same argument to the top face of $c_1$ and obtain a cube $c_2$ that is smaller than $c_1$ and is surrounded on all four sides by cubes taller than itself. Repeating this gives a sequence $c_1,c_2,c_3,\ldots$ of cubes of the division, each smaller than the previous one, and hence all different. This contradicts the number of cubes being finite. Therefore no such division exists.
:::

::: حاشیه-آزاد
That is, all three labels have been put on wrongly.
:::

::: تمرین #x1-7-20 [محض]
We have three boxes whose insides cannot be seen, with labels on them reading apples, oranges and apples-oranges. We know that the labels have been mixed up. You are allowed to take just one fruit out of one of the boxes and look at it. How can you put the labels on correctly?
--- راهنمایی 1
All the labels are wrong. What can the box labelled “apples-oranges” contain?
--- پاسخ
We take one fruit out of the box labelled “apples-oranges”. Since the label of this box is wrong, this box is not mixed and contains only one kind of fruit. So the kind of fruit that comes out determines the contents of this box.

Suppose the fruit is an apple. Then this box is the apple box. The box labelled “oranges” contains neither oranges (its label is wrong) nor apples (the apple box has been found). So it is the mixed box. Consequently the box labelled “apples” is the orange box. If the fruit is an orange, then in the same way the “apples-oranges” box is the orange box, the “apples” box is the mixed box and the “oranges” box is the apple box.

Note that taking a fruit out of the “apples” or “oranges” box is not enough. For instance, if an orange comes out of the “apples” box, we do not know whether this box is the orange box or the mixed one.
:::

::: تمرین #x1-7-21 [محض]
A person is imprisoned in a room that has two doors. One of the doors leads to freedom and the other to death. Each door has a guard. One of the guards always tells the truth and the other always lies. The prisoner is allowed to ask only one question of one of the two guards in order to find the way to freedom. What question should this person ask?
--- راهنمایی 1
Ask a question to which both guards give the same answer. To do this, frame the question so that the answers of both the truth-teller and the liar are involved in it.
--- راهنمایی 2
Ask one of the guards which door the other guard would point to.
--- پاسخ
The prisoner points to one of the guards and asks: “If I asked the other guard which door leads to freedom, which door would he point to?” Then he does not go through the door pointed to in the answer, but leaves by the other door.

Reason. If he has asked the truthful guard, the other guard is the liar and would point to the door of death, and the truth-teller reports this honestly. If he has asked the lying guard, the other guard is the truth-teller and would point to the door of freedom, but the liar lies about his answer and points to the door of death. So in both cases the door pointed to is the door of death.
:::

::: حاشیه-آزاد
If the answers these three people give to your questions are ja or da, and you do not know which one means yes and which one means no, then determine the identity of all three people with three questions. (This problem is known as the hardest logic puzzle ever.)
:::

::: تمرین #x1-7-22 [محض]
Three people live on an island: one of them always tells the truth (the truth-teller), another always lies (the liar), and the third, at random, sometimes tells the truth and sometimes lies (the villain). You may ask these people only three yes–no questions in order to identify the villain. How can you do this?
--- راهنمایی 1
First, with one question, find someone you are sure is not the villain. Ask a question to which the truth-teller and the liar give the same answer, for instance a question in the form of a biconditional, “Are you the truth-teller if and only if …?”.
--- راهنمایی 2
Once you have found someone who is not the villain, determine with a simple question (for instance, “Is $2+2=4$?”) whether he is the truth-teller or the liar, and with the third question ask him who the villain is.
--- پاسخ
Call the people $A$, $B$ and $C$.

First question, to $A$: “Is it the case that you are the truth-teller if and only if $B$ is the villain?” If $A$ is the truth-teller, the first part is true, and he truthfully gives the value of “$B$ is the villain”. If $A$ is the liar, the first part is false, so the value of the whole question is the negation of “$B$ is the villain”, and by lying he again gives the value of “$B$ is the villain”. So if $A$ is not the villain, the answer “yes” means $B$ is the villain and the answer “no” means $B$ is not the villain.

If the answer is “yes”, $C$ is not the villain: if $A$ is not the villain, his answer is true and $B$ is the villain, so $C$ is not the villain. If $A$ is the villain, $C$ is not the villain either, since there is only one villain. If the answer is “no”, then in the same way $B$ is not the villain. So after the first question we know someone who is not the villain. Call him $X$ and call the other person among $B$ and $C$ $Y$.

Second question, to $X$: “Is $2+2=4$?” The answer “yes” means $X$ is the truth-teller and the answer “no” means $X$ is the liar.

Third question, to $X$: “Is $A$ the villain?” Since we know what kind of person $X$ is, we learn the true value of the answer. If $A$ is the villain we are done; otherwise, since $X$ is not the villain, $Y$ is the villain.
:::

::: تمرین #x1-7-23 [محض]
Four people have been sentenced to prison, but there is room in the prison for only three. So the jailer decides to set a puzzle and tells them that if they can answer the puzzle they will be released from prison, but if they cannot answer it, all four of them will be executed. He brings two red hats and two blue hats and tells the four of them that three must stay in the prison (whom we call $A$, $B$ and $C$) and one must leave the room (whom we call $D$). Then he blindfolds all four and puts a hat on the head of each of them. The jailer places $A$, $B$ and $C$ in a queue and removes their blindfolds. $C$ can see the hats of $B$ and $A$ but cannot see his own hat, $B$ can see the hat of $A$ but cannot see his own hat, and $A$ cannot see his own hat either. Naturally $D$ cannot see anyone's hat, and they cannot see $D$'s hat either. If one of the four announces the colour of his own hat correctly and with certainty, all of them are released. Apart from announcing the colour of their own hats, they are not allowed any conversation. Explain how these people can free themselves from prison.
--- راهنمایی 1
They are released if one of them states the colour of his own hat correctly and with certainty. $C$ sees the two hats of $A$ and $B$. If these two are the same colour, what does $C$ know?
--- راهنمایی 2
If $C$ stays silent for a while, what does $B$ conclude from his silence?
--- پاسخ
By the statement of the puzzle, if one of the four people announces the colour of his own hat correctly and with certainty, all are released, and apart from announcing the colour of their own hats they are not allowed any conversation.

There are two cases. If the hats of $A$ and $B$ are the same colour, say both red, then $C$, who sees them, knows that both red hats have been used and that his own hat is blue. So he immediately announces the colour of his hat.

If the hats of $A$ and $B$ are not the same colour, $C$ cannot know the colour of his own hat and stays silent. $B$ knows this reasoning. So from the silence of $C$ he concludes that his hat is not the same colour as the hat of $A$. He sees the hat of $A$, and so he announces the colour of his own hat (the colour other than that of $A$'s hat).

So in any case one of $C$ or $B$ announces the colour of his own hat correctly and all are released. Note that $D$ and $A$ need not do anything.
:::

::: تمرین #x1-7-24 [محض]
Which of the following sentences is true?

- The number of false sentences here is $1$.

- The number of false sentences here is $2$.

- The number of false sentences here is $3$.

- The number of false sentences here is $4$.
--- راهنمایی 1
These four sentences are pairwise incompatible. So at most one of them is true.
--- راهنمایی 2
Is it possible that none of them is true? If exactly one is true, how many sentences are false?
--- پاسخ
The number of false sentences is a unique number, so at most one of the four sentences is true.

If no sentence is true, all four sentences are false, and so the fourth sentence (“the number of false sentences is 4”) is true, which is a contradiction. So exactly one sentence is true and three sentences are false. Therefore the true sentence is the third one. This answer is consistent: the third sentence is true and the other three sentences are false.
--- جواب عددی: 3 | کادر: «number of the true sentence»
:::

::: تمرین #x1-7-25 [محض]
Four people named $A$, $B$, $C$ and $D$ are playing ball in a room when suddenly the ball hits an expensive vase and breaks it.

- $A$ says: It wasn't me!

- $B$ says: It was $D$'s fault!

- $C$ says: No! It was $B$'s own fault!

- $D$ says: $B$ is lying!

If we know that only one of these people is telling the truth, then who broke the vase?
--- راهنمایی 1
Look carefully at what $B$ and $D$ say. These two are negations of each other.
--- پاسخ
$B$'s statement is “it was $D$'s fault” and $D$'s statement is “$B$ is lying”, that is, “it was not $D$'s fault”. These two are negations of each other, so exactly one of them is true. Since only one person is telling the truth, $A$ and $C$ are both lying. $A$'s statement being a lie means that it was $A$. So $A$ broke the vase.

Check: if $A$ broke the vase, $A$'s statement is false, $B$'s statement is false, $C$'s statement is false and $D$'s statement is true. So exactly one person has told the truth.
:::

::: حاشیه-آزاد
If there are more digits, can you guess the number by the same method?
:::

::: تمرین #x1-7-26 [محض]
The two-player game ⟦ix-80⟧⟦/⟧⟦ix-81⟧⟦/⟧ *Right and Proper* is played as follows: first one person thinks of a four-digit number with distinct digits, and then the other person has to guess that number. The second person may write a four-digit number on paper, and the first person replies by saying how many digits are right (but not in their place) and how many are proper (that is, both right and in their place). Teach the second person a method by which he can find the first person's number. The game can also be played with each of the two people thinking of a number, and each trying, with the numbers he says, to find the other's number. Whoever finds the other's number sooner wins.
--- راهنمایی 1
The sum of the two numbers “right” and “proper” equals the number of digits that the guess and the hidden number have in common. With a few guesses that have no digits in common (for instance, 1234 and 5678), find out which groups the digits of the hidden number come from.
--- راهنمایی 2
A general method: consider the list of all possible numbers and, after each answer, cross out the numbers that are not consistent with the answers. Always guess a number from among the remaining ones.
--- پاسخ
One sample method is as follows.

Stage one, finding the digits. First guess 1234 and then 5678. In each answer, the sum of the numbers of “right” and “proper” equals the number of digits of the hidden number that lie in that group. If these two sums are $t_1$ and $t_2$, the other $4-t_1-t_2$ digits are from among 9 and 0. Then, by swapping one digit of one group with a digit of another group (for instance, guessing 1235) and seeing how the sum above changes, find out which digits are really in the number.

Stage two, finding the places of the digits. Once you know the four digits, guess numbers with these same digits in different orders. The number of “proper” shows how many digits are in the right place. By swapping the places of two digits and comparing the answers, the place of each digit is determined.

A general, logical method. The four-digit numbers with distinct digits are finitely many. After each answer, eliminate the numbers that, had they been the hidden number, would have given a different answer, and choose the next guess from among the remaining numbers. Each wrong guess eliminates at least itself (since only the hidden number itself gives the answer “four proper”), and the hidden number is never eliminated. So this method is bound to reach the hidden number after finitely many guesses. By choosing the guesses so that after each answer as few numbers as possible remain, five or six guesses are usually enough.
:::

::: حاشیه-آزاد
This game is known as Bulls and Cows or Cows and Bulls, but we preferred to choose this name for it.
:::

::: تمرین #x1-7-27 [محض]
Mrs $Y$ has three children named $A$, $B$ and $C$. She says: $A$ is the youngest of all, unless $B$ is the youngest of all, and if $C$ is not my youngest child, then $A$ is my eldest child. Which are the youngest and the eldest children of Mrs $Y$?
--- راهنمایی 1
By the convention of the text, “$p$ unless $q$” means $\sim q\Rightarrow p$. So the first sentence means “if $B$ is not the youngest then $A$ is the youngest”.
--- راهنمایی 2
Check three cases: the youngest child is $A$, is $B$, or is $C$.
--- پاسخ
Mrs $Y$'s statement is: $(\sim b\Rightarrow a)\wedge(\sim c\Rightarrow a')$, where $a$, $b$ and $c$ mean, respectively, that $A$, $B$ and $C$ is the youngest child, and $a'$ means that $A$ is the eldest child. Exactly one of $a$, $b$ and $c$ is true.

If $A$ is the youngest, then $C$ is not the youngest, and by the second sentence $A$ is also the eldest. This is impossible, since there are three children.

If $C$ is the youngest, then $B$ is not the youngest, and by the first sentence $A$ is the youngest, which contradicts $C$ being the youngest.

So $B$ is the youngest child. In this case the first sentence is true (its antecedent is false), and since $C$ is not the youngest, by the second sentence $A$ is the eldest child. Therefore the youngest child is $B$ and the eldest child is $A$ ($C$ is the middle child).
:::

::: حاشیه-آزاد
What if there are more cards?
:::

::: تمرین #x1-7-28 [محض]
Four cards are placed on a table; on one side of each a number is written and the other side is coloured. The cards are placed so that you can see the numbers $3$ and $8$ and the colours red and brown. Someone claims that if an even number is written on one side of a card, then the colour of its other side is one of the primary colours. Can you check the truth of this person's claim by turning over only one card?
--- راهنمایی 1
The claim is a conditional: “if the number is even then the colour is primary”. This claim is false only if there is a card with an even number and a non-primary colour.
--- راهنمایی 2
For each card, ask: could there be something on the back of this card that refutes the claim? (The primary colours are red, yellow and blue. Brown is not a primary colour.)
--- پاسخ
No, the claim cannot be checked by turning over only one card. Two cards must be turned over: the 8 card and the brown card.

The claim fails for a card only when one side of it is an even number and its other side is a non-primary colour. Whatever colour is on the back of the 3 card, it does not refute the claim, since the antecedent of the conditional is false. Whatever number is on the back of the red card, it does not refute the claim, since the consequent is true. But the back of the 8 card may be a non-primary colour, and the back of the brown card may be an even number (this is just the contrapositive of the claim: if the colour is not primary, the number is not even). Each of these two cards on its own may refute the claim, even if the other does not. So both must be turned over.
:::

::: حاشیه-آزاد
This problem is known as the Wason selection task.
:::

# Chapter 2 · Sets

## 2.1 Introduction



::: حاشیه-آزاد
Does the set of all sets that do not contain themselves contain itself?
:::

In this chapter we introduce sets and the algebra between them. We described logic as the language of mathematics and the guarantor of the soundness of reasoning; sets we may regard as the main tool of mathematics. If we liken mathematics to a game such as chess, then sets can be thought of as the pieces of this game and logic as the rules that govern it. But once we know the rules of the game and the pieces, what matters is that we acquire, or invent, the practice needed to find winning tricks, and this is exactly what makes this seemingly small number of rules and pieces yield an immense treasury of findings, which are attractive as a game and, at the same time, give us mastery over scientific problems, so that we can also benefit from their applications.

::: حاشیه-نقل‌قول
We must know. We will know. **Wir müssen wissen. Wir werden wissen.**
گوینده: David Hilbert
سال‌ها: 23 Jan 1862 – 14 Feb 1943
:::

Introducing sets enables us to deal with particular sets, and this in turn leads to the definition of further concepts that depend on those sets. The definition of a set is so important that one might perhaps say that the realm which ⟦ix-82⟧⟦/⟧ *Cantor* created for us is a beautiful paradise from which no one can expel us.

::: حاشیه-آزاد
The sentence is ⟦ix-324⟧⟦/⟧ *Hilbert's*.
:::

Once we have learnt the concept of a set, we can talk about operations between sets. This is like what we did in the previous chapter after learning about [[proposition|propositions]], which we called the algebra of propositions. So here, too, we can speak of the *algebra of sets*. This enables us to build new sets from given ones. Naturally, in this way we shall also come across set identities.

## 2.2 Preliminary Concepts



The set is one of the primitive concepts, and if we wanted to define it precisely we would be forced to use words equivalent to it in order to define it. Our intuitive understanding of the definition of a set is that any *collection* of things is called a set; but is this definition precise enough? How can this collection be specified, and how can one decide whether a particular thing lies in the set or not?

::: تعریف
Any completely specified collection of pairwise distinct objects is called a ⟦ix-83⟧⟦/⟧ *set*, and each of these objects is called a ⟦ix-84⟧⟦/⟧ *member* or an ⟦ix-85⟧⟦/⟧ *element* of that set.
:::

Sets are usually denoted by letters $A$, $B$ and the like, and their members by letters $a$, $b$ and the like.

::: حاشیه-آزاد
*First: Why is the truth of this proposition obvious? Second: That depends on what your definition of **is** is!*
:::

The issue is not the interpretation or definition of the word collection in the above definition; what matters are the phrases *completely specified* and *pairwise distinct*. We cannot define the word collection, because our definition would go on for ever, but we are obliged to make completely clear what we mean by the other two phrases. But how can one *completely specify* what *completely specified* means?

What is meant is that, for an object such as $a$ and a set such as $A$, the sentence “*$a$ is a member of $A$*” is a [[proposition]]. Of course, this does not mean that we can explicitly determine whether or not $a$ is a member of $A$; rather, it means that the [[truth value]] of this proposition is determinable. For instance, we may not know whether the hundred-thousandth decimal digit of the number $\pi$ is 1 or not, but if $A$ is the set of numbers whose hundred-thousandth decimal digit is 1, then in the end $\pi$ either is or is not a member of $A$.

::: حاشیه-آزاد
For we saw in the definition of a proposition that the truth or falsity of a proposition may be unknown to us.
:::

If $A$ is a set and $a$ is a member of $A$, we write ⟦sym-17⟧⟦/⟧$a\in A$ and read “*$a$ is a member of $A$*” or “*$a$ belongs to $A$*”. Otherwise we write $a\notin A$ and read “*$a$ is not a member of $A$*” or “*$a$ does not belong to $A$*”. We usually place the members of a set such as $A$ between the two signs $\}$ and ⟦sym-18⟧⟦/⟧$\{$ and separate them from one another by $,$. Several points are important here. First, this is possible when we are dealing with finitely many members; otherwise we must specify the members of the set by means of a property or a propositional predicate. In such a case, if for example we use the property $F$ to describe the members of the set $A$, we say that $A$ is the set of all $a$ such that $F(a)$, that is, of the $a$ that have the property $F$. In this case we write
$$A=\{a:F(a)\}.$$
Second, the order in which the members of a set are written does not matter, and by the definition of a set, in view of the phrase *pairwise distinct*, writing them repeatedly must be avoided. For instance, $A=\{1,2,3\}$ is the same as $A=\{1,3,2\}$, and these two do not differ at all from $A=\{1,1,2,3,3,3\}$; the third representation is not allowed.

::: حاشیه-آزاد
This notation was invented by Peano.
:::

Third, since we sometimes deal with sets whose members are written in Persian words, we must pay attention to the kind of *comma* written to separate the members; the Persian comma has the form **،** and the mathematical comma the form **,**. This matters a great deal in mathematical writing, especially when the order in which things are written is important. For instance, imagine being told that the marks of you, Kamyar and Benyamin are $10,19,19$ respectively. Does it not matter to you in which order these marks are to be read? The only thing that determines the order is that the commas between them are mathematical, and so we must read them from the left; but had it been written with Persian commas, as 19، 19، 10, we would have had to read them from right to left.

::: حاشیه-آزاد
Why, in this example, does $A_1$ have thirteen members and $A_2$ four? Because each season has thirteen weeks and each year four seasons!
:::

Fourth, the members of a set may themselves be sets. In such a case it is better to denote the set by a different kind of letter, such as ⟦sym-19⟧⟦/⟧$\mathcal{A}$. For instance, we write ${\mathcal{A}}=\{A_1,A_2\}$, where
$$\begin{eqnarray*} A_1&=&\{1,2,3,4,5,6,7,8,9,10,11,12,13\},\\ A_2&=&\{ \clubsuit , \diamondsuit , \heartsuit , \spadesuit \}.\end{eqnarray*}$$
We can now regard the *universe of discourse* as the set of all objects under discussion, and so we have tacitly accepted the ⟦ix-86⟧⟦/⟧ *axiom* that *there exists a set*. From now on we denote the universe of discourse by the letter ⟦sym-20⟧⟦/⟧$\mathcal{V}$ and shall not use this letter for any other set.

::: حاشیه-آزاد
Axioms are usually highly self-evident statements for which, precisely because they are self-evident, we cannot give reasons, and which we accept on an intuitive feeling. So one may also decline to accept them, or accept their [[negation|negations]]. One must then see what system this produces and what consequences it entails.
:::

::: حاشیه-آزاد
Note that this letter is different from the letter $V$.
:::

Now that $\mathcal{V}$ exists, the set $\{a:a\in{\mathcal{V}}\wedge a\neq a\}$ will exist too. We call this set the ⟦ix-87⟧⟦/⟧ *empty set* and denote it by ⟦sym-21⟧⟦/⟧$\phi$. But is the empty set unique? It seems a simple question, and obviously the answer is yes, but it is often precisely these simple questions that require a deep look. Must we accept that the empty set is unique, or can we give a reason for it?

::: حاشیه-آزاد
Sometimes, instead of $\{a:a\in A\wedge F(a)\}$ we write $\{a\in A:F(a)\}$.
:::

::: حاشیه-آزاد
Do not confuse this symbol with the Greek letter $\varphi$. In fact, this symbol is meant to show that the empty set has no members. Had we chosen, say, the symbol *O*, it would have had something inside it, and with the line we draw through it we are in fact declaring that it does not have even that.
:::

::: حاشیه-آزاد
*A mathematician was asked: What is $\pi$? He put on a thoughtful face and replied: It is exactly equal to $\pi$!*
:::

First we must make clear what being unique means, and for this we must understand *being equal* and *being distinct*. In general, one can say that $x$ and $y$ are equal if the two are different names for one and the same object. According to an axiom called the ⟦ix-88⟧⟦/⟧ *axiom of extension*, the sets $A$ and $B$ are equal if and only if every member of $A$ is a member of $B$ and every member of $B$ is a member of $A$.

Hence, since the empty set has no members, if we have two empty sets such as $A$ and $B$, then, by the falsity of the antecedent, every member of $A$ is a member of $B$ and vice versa. Therefore the empty set is unique.

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$. We say that $A$ is a ⟦ix-89⟧⟦/⟧ *subset* of $B$, or $B$ is a ⟦ix-90⟧⟦/⟧ *superset* of $A$, and write ⟦sym-22⟧⟦/⟧$A\subseteq B$ or $B\supseteq A$, if every member of $A$ is a member of $B$.
:::

Note that under this definition $A$ and $B$ may be equal. Moreover, since the empty set has no members, by the falsity of the antecedent we may conclude that the empty set is a subset of every set.

The above definition can also be written symbolically as follows:
$$A\subseteq B\Longleftrightarrow \forall a(a\in A\Rightarrow a\in B).$$
Pay attention to the way this expression is written.

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$. If $A\subseteq B$ but $A\neq B$, then we say that $A$ is a ⟦ix-91⟧⟦/⟧ *proper subset* of $B$ and write ⟦sym-23⟧⟦/⟧$A\subset B$.
:::

::: حاشیه-آزاد
*When a mathematician says $a$, he writes $b$ but means $c$, whereas $d$ is correct... although when the book is printed we see that $e$ has been printed!*
:::

Sometimes, for extra emphasis, instead of $A\subset B$ we write ⟦sym-24⟧⟦/⟧$A~ \subsetneqq ~B$. In this way we show that we have *not forgotten* the line under $\subseteq$ but have deliberately left it out.

::: تعریف
Let $A$ be an arbitrary set in $\mathcal{V}$. The set of all subsets of $A$ is called the ⟦ix-92⟧⟦/⟧ *power set* of the set $A$ and is denoted by ⟦sym-25⟧⟦/⟧${\mathcal{P}}(A)$.
:::

::: حاشیه-آزاد
We shall see later that the notation $2^A$ is also used, and this notation will justify the term power.
:::

An axiom called the ⟦ix-93⟧⟦/⟧ *axiom of power sets* guarantees the existence of the power set of an arbitrary set.

Since $\phi\subseteq A$, we have $\phi\in{\mathcal{P}}(A)$, and so the power set of any set is always non-empty. We also have ${\mathcal{P}}(\phi)=\{\phi\}$. Note that $\{\phi\}$ differs from $\phi$.

::: مثال
For $A=\{a,b\}$ we have
$${\mathcal{P}}(A)=\{\phi,\{a\},\{b\},A\}.$$
and so, for the two-element set $A$, ${\mathcal{P}}(A)$ has 4 members.
:::

::: حاشیه-آزاد
This can easily be generalised. If $A$ has $n$ members $a_1$, $\ldots$, $a_n$, then in an arbitrary subset of $A$ each of the $a_i$ either appears or does not. Since we have $n$ independent tasks, each of which can be done in two ways, by a principle called the *multiplication principle* the whole can be done in $2^n$ ways. This will justify the term *power* to some extent.
:::

It would not be a bad idea to look at the proof of a simple theorem together.

::: حاشیه-آزاد
*The professors of the faculty have decided to form a committee whose members are people able to solve problems that nobody in the faculty can solve. Forming this committee has become a problem in the faculty!*
:::

::: قضیه #st2
Let $A$, $B$ and $C$ be arbitrary sets in $\mathcal{V}$. Then

$i$. $A\subseteq A$;

$ii$. $A=B$ if and only if $A\subseteq B$ and $B\subseteq A$;

$iii$. if $A\subseteq B$ and $B\subseteq C$, then $A\subseteq C$.
:::

::: اثبات @st2
$i$ is obvious, and $ii$ is another statement of the axiom of extension. To prove $iii$, let $a$ be an arbitrary member of $A$. Then, since $A\subseteq B$, we have $a\in B$, and since $B\subseteq C$, we have $a\in C$. Hence $A\subseteq C$.
:::

::: حاشیه-آزاد
Pay attention to this method of reasoning. When we want to prove a statement about a variable $a$ that is bound by a [[universal quantifier]], we may regard it as *arbitrary but fixed* and give the argument for the particular noun $a$.
:::

We saw earlier that sets can also be specified by properties. But does every property specify a set, and is every set specified by a property? An axiom called the ⟦ix-94⟧⟦/⟧ *axiom of specification*, or of ⟦ix-95⟧⟦/⟧ *separation*, states that corresponding to each set such as $A$ in $\mathcal{V}$ and each property such as $F$, there exists a set such as $B$ whose members are exactly those elements of $A$ that have the property $F$.

The question that arises is whether the property of *not being a member of oneself* specifies a set. In other words, is $A=\{x: x\notin A\}$ a set? For if $x\in A$, then by the definition of $A$ we must have $x\notin A$, and if $x\notin A$, then we must have $x\in A$. Note that this is a contradiction, and differs from $A$ being empty. Does this not violate the axiom of specification? The point is that the property $F$ must be specified before the set $A$ is defined. In fact, here we have defined a set by means of itself, and that is not allowed.

We end this section here and turn to the operations between sets.

## 2.3 The Algebra of Sets



::: حاشیه-نقل‌قول
For the things we have to learn before we can do them, we learn by doing them.
گوینده: Aristotle
سال‌ها: 384 BC – 322 BC
:::

Now that we are acquainted with the concept of a set, we can turn to the algebra between [[set|sets]]. For this we need to accept new axioms. What we know so far is that there exists a set, which in turn gave us the existence of the [[empty set]]. We also saw that by means of any property such as $F$ we can define a set. Let $A$ and $B$ be two sets. With what we have accepted and learnt so far, can we conclude that $\{A,B\}$ exists as well?

::: حاشیه-نقل‌قول
The library is the mathematician's laboratory.
گوینده: Paul Richard Halmos
سال‌ها: 3 March 1916 – 2 Oct 2006
:::

To prove this we need a new axiom called the ⟦ix-96⟧⟦/⟧ *axiom of pairing*. This axiom states that *for any two sets there exists a set to which both of them belong*. Formally, we can say
$$\forall A\forall B(A,B\in{\mathcal{V}}\Rightarrow\exists{\mathcal{A}}({\mathcal{A}}\in{\mathcal{V}}\wedge A,B\in{\mathcal{A}})).$$
Now, by the [[axiom of specification]], we can conclude that the set
$$\{x\in{\mathcal{A}}:x=A\vee x=B\}$$
exists too, and by the [[axiom of extension]] this set is unique, namely $\{A,B\}$. Thus, if $A$ and $B$ are chosen to be the same, we can conclude that for every $A$ in $\mathcal{V}$ the set $\{A\}$ exists as well. Note that $A$ and $\{A\}$ are very different from each other. Hence we now know that $\phi$, $\{\phi\}$, $\{\{\phi\}\}$ and the like exist, and so we have plenty of sets at hand.

::: حاشیه-آزاد
Sometimes, for brevity, instead of $a\in A\wedge b\in A$ we write $a,b\in A$.
:::

::: حاشیه-آزاد
In Halmos's words, a box that contains a hat is different from the hat itself.
:::

Although from two sets $A$ and $B$ we can build the new set $\{A,B\}$, we still cannot conclude that there exists a set consisting of the *members* of these two sets. For instance, if we know that the sets $\{1\}$ and $\{2\}$ exist, by the axiom of pairing $\{\{1\},\{2\}\}$ will exist too; but is the existence of $\{1,2\}$ also provable from what we have accepted? For this we need a new axiom.

::: حاشیه-آزاد
A question that often arises here is how we can *prove* that, with what we have accepted, such-and-such a statement is *not provable*. Perhaps it is our inability to find a proof that has led us intuitively to expect that we need a new axiom. The truth is that we shall not so easily let a new axiom into the treasury of our mathematics, because doing so weakens its solidity. With the first axiom we have no difficulty, but once the first axiom has been accepted, when we come across a new [[proposition]] that we can neither prove nor refute, we must prove its *unprovability* and its *irrefutability*. This is a delicate and professional task which, in this first encounter with set theory, we do not intend to undertake; we merely mention that you may rest assured it has certainly been done. In fact, to prove this, two different models of the symbolic forms of the concepts are presented, in the first of which all the axioms hold, and in the second all the axioms except one particular axiom. In this way it is proved that that particular axiom is neither provable nor refutable.
:::

An axiom called the ⟦ix-97⟧⟦/⟧ *axiom of union* states that *for every set of sets there exists a set containing all the elements that belong to at least one of the sets of the given collection.* The formal statement of this axiom is as follows:
$$\forall{\mathcal{A}}({\mathcal{A}}\in{\mathcal{V}}\Rightarrow\exists B(B\in{\mathcal{V}}\wedge\forall a (\exists A(A\in{\mathcal{A}}\wedge a\in A)\Rightarrow a\in B))).$$
Now, by the axiom of specification, we can conclude that the set $\{a:\exists A(A\in{\mathcal{A}}\wedge a\in A)\}$ exists.

::: تعریف
Let $\mathcal{A}$ be a set of sets in $\mathcal{V}$. The set
$$\{a:\exists A(A\in{\mathcal{A}}\wedge a\in A)\}$$
is called the ⟦ix-98⟧⟦/⟧ *union* of the members of $\mathcal{A}$ and is denoted by $\bigcup_{A\in{\mathcal{A}}}A$ or $\bigcup{\mathcal{A}}$. In the case ${\mathcal{A}}=\{A,B\}$ we denote the union of the members of $\mathcal{A}$ by ⟦sym-26⟧⟦/⟧$A\cup B$.
:::

The axiom of extension guarantees that the union of a set of sets is unique.

::: حاشیه-نقل‌قول
Self-evidence must not be confused with provability.
گوینده: Ernst Friedrich Ferdinand Zermelo
سال‌ها: 27 July 1871 – 21 May 1953
:::

::: مثال
Let
$$A=\{1,2,3\},\hspace{1cm}B=\{2,3,4\}.$$
Then $A\cup B=\{1,2,3,4\}$.
:::

::: قضیه #st3
Let $A$, $B$ and $C$ be arbitrary sets in $\mathcal{V}$. Then

$i$. $A\cup\phi=A$;

$ii$. $A\cup B=B\cup A$ (commutativity);

$iii$. $A\cup(B\cup C)=(A\cup B)\cup C$ (associativity);

$iv$. $A,B\subseteq A\cup B$;

$v$. $A\cup B=B$ if and only if $A\subseteq B$.
:::

::: حاشیه-آزاد
This is the abbreviated form of $(A\subseteq A\cup B)\wedge (B\subseteq A\cup B)$.
:::

::: اثبات @st3
$i$, $ii$, $iii$ and $iv$ are clear. We prove $v$. Suppose $A\cup B=B$ and let $a$ be an arbitrary member of $A$. Then $a\in A\cup B=B$, and so $a\in B$. Therefore $A\subseteq B$.

Conversely, suppose $A\subseteq B$. By $iv$ we know that $B\subseteq A\cup B$. On the other hand,
$$A\cup B\subseteq B\cup B=B.$$
and the result follows by the axiom of extension.
:::

::: تعریف
Let $\mathcal{A}$ be a set of sets in $\mathcal{V}$. The set
$$\{a:\forall A(A\in{\mathcal{A}}\Rightarrow a\in A)\}$$
is called the ⟦ix-99⟧⟦/⟧ *intersection* or ⟦ix-100⟧⟦/⟧ *meet* of the members of $\mathcal{A}$ and is denoted by $\bigcap_{A\in{\mathcal{A}}}A$ or $\bigcap{\mathcal{A}}$. In the special case ${\mathcal{A}}=\{A,B\}$ we denote the intersection of the members of $\mathcal{A}$ by ⟦sym-27⟧⟦/⟧$A\cap B$.
:::

::: حاشیه-آزاد
Could we have accepted the existence of the intersection and proved the existence of the union on that basis?
:::

Why does the intersection exist? Must we accept a new axiom? Fortunately there is no need. Since the union exists, by the axiom of specification it can be proved that the intersection exists too, and the axiom of extension will guarantee its uniqueness.

::: مثال
Let
$$A=\{1,2,3\},\hspace{1cm}B=\{2,3,4\}.$$
Then $A\cap B=\{2,3\}$.
:::

::: حاشیه-آزاد
If $\mathcal{M}$ is the set of all sets, then its complement is empty, and since the empty set exists, the set of all sets exists too. Is this argument correct?
:::

::: قضیه
Let $A$, $B$ and $C$ be arbitrary sets in $\mathcal{V}$. Then

$i$. $A\cap{\mathcal{V}}=A$;

$ii$. $A\cap B=B\cap A$ (commutativity);

$iii$. $A\cap(B\cap C)=(A\cap B)\cap C$ (associativity);

$iv$. $A\cap B\subseteq A,B$;

$v$. $A\cap B=B$ if and only if $B\subseteq A$;

$vi$. $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$ and
$$A\cap(B\cup C)=(A\cap B)\cup(A\cap C).$$
$\square$
:::

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$. The set
$$\{a\in A:a\notin B\}$$
is called the ⟦ix-101⟧⟦/⟧ *difference* of $B$ from $A$ and is denoted by ⟦sym-28⟧⟦/⟧$A\setminus B$. In the special case $A=\mathcal{V}$, instead of ${\mathcal{V}}\setminus B$ we write ⟦sym-29⟧⟦/⟧$B^c$ and call it the ⟦ix-102⟧⟦/⟧ *complement* of $B$.
:::

Once again the axiom of specification helps us show that the difference of two sets exists, and the axiom of extension will guarantee its uniqueness.

::: مثال
Let
$$A=\{1,2,3\},\hspace{1cm}B=\{2,3,4\}.$$
Then $A\setminus B=\{1\}$ and $B\setminus A=\{4\}$.
:::

This example shows that $A\setminus B$ and $B\setminus A$ are not necessarily equal. In fact, these two sets are equal if and only if $A=B$, in which case
$$A\setminus B=B\setminus A=\phi.$$
Try to prove this.

::: حاشیه-آزاد
Prove De Morgan's laws for an arbitrary number of sets.
:::

::: قضیه
Let $A$, $B$ and $C$ be arbitrary sets in $\mathcal{V}$. Then

$i$. $(A^c)^c=A$;

$ii$. $\phi^c={\mathcal{V}}$ and ${\mathcal{V}}^c=\phi$;

$iii$. $A\cup A^c={\mathcal{V}}$ and $A\cap A^c=\phi$;

$iv$. $A\subseteq B$ if and only if $B^c\subseteq A^c$;

$v$. $(A\cup B)^c=A^c\cap B^c$ and $(A\cap B)^c=A^c\cup B^c$ (De Morgan's laws);

$vi$. $A\setminus B=A\cap B^c$;

$vii$. $A\subseteq B$ if and only if $A\setminus B=\phi$;

$viii$. $A\setminus(A\setminus B)=A\cap B$;

$ix$. $A\cap(B\setminus C)=(A\cap B)\setminus(A\cap C)$;

$x$. $A\cap B\subseteq (A\cap C)\cup(B\cap C^c)$;

$xi$. $(A\cup C)\cap (B\cup C^c)\subseteq A\cup B$. $\square$
:::

::: حاشیه-آزاد
These laws can also be stated for a set of sets.
:::

In the next section we review what we have learnt in this chapter by examining some examples. Remember that the most important thing in learning is repeating what has been learnt and practising mathematical writing.

## 2.4 Exercises



::: حاشیه-آزاد
Let $A$ be the [[set]] of all $n$ that **are natural and cannot be defined in fewer than fourteen words**. Does this set have a least member? Such a number is **the least natural number that cannot be defined in fewer than fourteen words**, yet this very sentence is a definition of the number in fewer than fourteen words!
:::

::: تمرین #x2-4-1 [محض]
Which of the following phrases specify a set?

$i$. Very large numbers.

$ii$. Children whose eyes are green.

$iii$. Prime numbers.

$iv$. Interesting numbers.

$v$. Irrational numbers of the form $\sqrt{a}$ whose thousandth digit in decimal representation is odd.

$vi$. Kind people.
--- راهنمایی 1
By the definition, a collection of objects is a set when, for every object $a$, the sentence "$a$ is a member of this collection" is a proposition, that is, its truth value is determined; we need not know it. For each phrase, ask whether the criterion for membership is precise or depends on the speaker's taste.
--- پاسخ
$i$. It does not determine a set. "Very large" has no precise criterion. It is not clear whether, say, $10^{6}$ is very large, and the answer depends on who is asked.

$ii$. It determines a set, provided that "child" (for instance, with a fixed age limit) and "having green eyes" are taken as precise. Then for every person it is determined whether they belong to the collection or not.

$iii$. It determines a set. A prime number has a precise definition, and every number either is prime or is not.

$iv$. It does not determine a set. "Interesting" is a matter of taste, and membership of a number in this collection is not a proposition.

$v$. It determines a set. Every irrational number has a definite decimal expansion, and its thousandth digit either is odd or is not. It does not matter that we have not computed that digit. This is exactly like the example of the hundred-thousandth digit of $\pi$ in the text.

$vi$. It does not determine a set. "Kind" has no precise criterion.
:::

::: تمرین #x2-4-2 [محض]
Construct a set with 5 members such that, of any two of its members, one is a member of the other.
--- راهنمایی 1
Start with $\phi$, and at each step build a set whose members are all the sets built so far.
--- راهنمایی 2
Put $a_0=\phi$, $a_1=\{a_0\}$, $a_2=\{a_0,a_1\}$, and so on. Show that if $i<j$ then $a_i\in a_j$.
--- پاسخ
Put
$$\begin{aligned} a_0&=\phi,\\ a_1&=\{a_0\}=\{\phi\},\\ a_2&=\{a_0,a_1\}=\{\phi,\{\phi\}\},\\ a_3&=\{a_0,a_1,a_2\},\\ a_4&=\{a_0,a_1,a_2,a_3\}.\end{aligned}$$
These sets exist by the axiom of pairing and the axiom of union (for instance, $a_2=\{a_0\}\cup\{a_1\}$). The required set is $A=\{a_0,a_1,a_2,a_3,a_4\}$.

First note that these five sets are pairwise distinct. Indeed, $a_j$ has exactly $j$ members, since its members are $a_0,\ldots,a_{j-1}$, and (by induction along the same construction) these are distinct. So $A$ really has five members.

Now if $a_i$ and $a_j$ are two distinct members of $A$, we may assume $i<j$. By construction, $a_j$ contains every $a_k$ with $k<j$, so $a_i\in a_j$. Hence, of any two members of $A$, one is a member of the other.
:::

::: تمرین #x2-4-3 [محض]
Construct a set with 4 members such that each of its members is also a [[subset]] of it.
--- راهنمایی 1
Use the sets $a_0,a_1,a_2,a_3$ of @x2-4-2. Which sets are the members of each $a_j$?
--- پاسخ
With the notation of @x2-4-2, put
$$A=\{a_0,a_1,a_2,a_3\}=\{\phi,\{\phi\},\{\phi,\{\phi\}\},\{\phi,\{\phi\},\{\phi,\{\phi\}\}\}\}.$$
This set has four distinct members. Each member $a_j$ equals $\{a_0,\ldots,a_{j-1}\}$, and every $a_k$ with $k<j\leq 3$ is a member of $A$. So $a_j\subseteq A$. For $a_0=\phi$ the claim also holds, since the empty set is a subset of every set. Hence every member of $A$ is also a subset of $A$.
:::

::: تمرین #x2-4-4 [محض]
Prove that the necessary and sufficient condition for $A\subset B$ is that $A\subseteq B$ and $A\neq B$.
--- راهنمایی 1
Reread the definition of a proper subset in the text.
--- پاسخ
By the book's definition, $A\subset B$ means $A\subseteq B$ but $A\neq B$. So the statement is exactly the definition and there is nothing left to prove.

Another form of the same condition, useful in practice, is this: if $A\subseteq B$, then $A\neq B$ if and only if there is some $b\in B$ with $b\notin A$. Indeed, assuming $A\subseteq B$, by @st2 we have $A=B$ if and only if $B\subseteq A$. So $A\neq B$ if and only if $B\not\subseteq A$, that is, some member of $B$ is not in $A$. Therefore $A\subset B$ if and only if $A\subseteq B$ and $\exists b(b\in B\wedge b\notin A)$.
:::

::: تمرین #x2-4-5 [محض]
Prove that for every set such as $A$ the set ${\mathcal{P}}(A)$ is non-empty.
--- راهنمایی 1
Which set is a subset of every set?
--- پاسخ
The empty set has no members. So the proposition $\forall a(a\in\phi\Rightarrow a\in A)$ is true because its antecedent is always false, and hence $\phi\subseteq A$. By the definition of the power set, $\phi\in{\mathcal{P}}(A)$. So ${\mathcal{P}}(A)$ has at least one member and is non-empty.
:::

::: تمرین #x2-4-6 [محض]
Find the [[power set]] of $\{\phi,\{1,\phi\},\{\phi,\{1,\phi\}\}\}$.
--- راهنمایی 1
For simplicity, name the three members of the set $a=\phi$, $b=\{1,\phi\}$ and $c=\{\phi,\{1,\phi\}\}$, and first check that these three are pairwise distinct.
--- راهنمایی 2
The power set of a three-element set has $2^3=8$ members. List the subsets by their number of members.
--- پاسخ
Let $S=\{a,b,c\}$, where $a=\phi$, $b=\{1,\phi\}$ and $c=\{\phi,\{1,\phi\}\}=\{a,b\}$. These three sets are distinct: $a$ has no members while $b$ and $c$ do, and $1\in b$ but $1\notin c$, since the only members of $c$ are $\phi$ and $\{1,\phi\}$. So $S$ has three members, and its subsets are
$$\begin{aligned} {\mathcal{P}}(S)=\{&\phi,\ \{\phi\},\ \{\{1,\phi\}\},\ \{\{\phi,\{1,\phi\}\}\},\\ &\{\phi,\{1,\phi\}\},\ \{\phi,\{\phi,\{1,\phi\}\}\},\ \{\{1,\phi\},\{\phi,\{1,\phi\}\}\},\\ &\{\phi,\{1,\phi\},\{\phi,\{1,\phi\}\}\}\}.\end{aligned}$$
That is, ${\mathcal{P}}(S)=\{\phi,\{a\},\{b\},\{c\},\{a,b\},\{a,c\},\{b,c\},S\}$, which has 8 members. Note that $\{a,b\}=\{\phi,\{1,\phi\}\}$ is $c$ itself. So $c$ is both a member and a subset of $S$.
:::

::: تمرین #x2-4-7 [محض]
Suppose the [[proposition]] $\forall x((x\in{\mathcal{V}}\wedge F(x))\Rightarrow G(x))$ is a true proposition. Prove that $\{x\in{\mathcal{V}}:F(x)\}\subseteq\{x\in{\mathcal{V}}:G(x)\}$, and conclude that if the proposition
$$\forall x(x\in{\mathcal{V}}\Rightarrow (F(x)\Longleftrightarrow G(x)))$$
is true, then $\{x\in{\mathcal{V}}:F(x)\}=\{x\in{\mathcal{V}}:G(x)\}$. Is this condition necessary and sufficient?
--- راهنمایی 1
To prove the inclusion, take an arbitrary member of $\{x\in{\mathcal{V}}:F(x)\}$ and use the hypothesis. For the equality, use @st2.
--- راهنمایی 2
For the last question, suppose the two sets are equal and let $x\in{\mathcal{V}}$ be arbitrary. If $F(x)$ is true, which set is $x$ in?
--- پاسخ
Let $x$ be an arbitrary member of $\{x\in{\mathcal{V}}:F(x)\}$. Then $x\in{\mathcal{V}}$ and $F(x)$ is true, that is, $x\in{\mathcal{V}}\wedge F(x)$ is true. By the hypothesis, $G(x)$ is also true. Since $x\in{\mathcal{V}}$, we get $x\in\{x\in{\mathcal{V}}:G(x)\}$. Therefore
$$\{x\in{\mathcal{V}}:F(x)\}\subseteq\{x\in{\mathcal{V}}:G(x)\}.$$

Now suppose $\forall x(x\in{\mathcal{V}}\Rightarrow (F(x)\Longleftrightarrow G(x)))$ is true. Then both $\forall x((x\in{\mathcal{V}}\wedge F(x))\Rightarrow G(x))$ and $\forall x((x\in{\mathcal{V}}\wedge G(x))\Rightarrow F(x))$ are true. By the first part (once with $F$ and $G$, and once with them interchanged), each of the two sets is a subset of the other, and by @st2 the two sets are equal.

The condition is necessary and sufficient. Suppose $\{x\in{\mathcal{V}}:F(x)\}=\{x\in{\mathcal{V}}:G(x)\}$ and let $x\in{\mathcal{V}}$ be arbitrary. If $F(x)$ is true, then $x$ is in the first set, hence in the second, so $G(x)$ is true. Likewise $G(x)$ implies $F(x)$. Therefore $F(x)\Longleftrightarrow G(x)$ holds for every $x\in{\mathcal{V}}$. In the same way, the condition $\forall x((x\in{\mathcal{V}}\wedge F(x))\Rightarrow G(x))$ is also necessary and sufficient for the inclusion.
:::

::: تمرین #x2-4-8 [محض]
Let $A=\{a,b\}$. Determine the sets ${\mathcal{P}}(A)$ and ${\mathcal{P}}({\mathcal{P}}(A))$.
--- راهنمایی 1
${\mathcal{P}}(A)$ is given in the text. ${\mathcal{P}}(A)$ has four members, so ${\mathcal{P}}({\mathcal{P}}(A))$ should have $2^4=16$ members. List the subsets by their number of members.
--- پاسخ
(We assume $a\neq b$.) We have ${\mathcal{P}}(A)=\{\phi,\{a\},\{b\},A\}$. We list the subsets of this four-element set by their number of members:

No members: $\phi$.

One member: $\{\phi\}$, $\{\{a\}\}$, $\{\{b\}\}$, $\{A\}$.

Two members: $\{\phi,\{a\}\}$, $\{\phi,\{b\}\}$, $\{\phi,A\}$, $\{\{a\},\{b\}\}$, $\{\{a\},A\}$, $\{\{b\},A\}$.

Three members: $\{\phi,\{a\},\{b\}\}$, $\{\phi,\{a\},A\}$, $\{\phi,\{b\},A\}$, $\{\{a\},\{b\},A\}$.

Four members: ${\mathcal{P}}(A)=\{\phi,\{a\},\{b\},A\}$.

So ${\mathcal{P}}({\mathcal{P}}(A))$ is the set of these 16 sets (with $A=\{a,b\}$ throughout).
:::

::: تمرین #x2-4-9 [محض]
Prove that $A\subseteq B$ if and only if ${\mathcal{P}}(A)\subseteq{\mathcal{P}}(B)$.
--- راهنمایی 1
For one direction use @st2 (part $iii$); for the other, use the fact that $A\in{\mathcal{P}}(A)$.
--- پاسخ
Suppose $A\subseteq B$ and let $C\in{\mathcal{P}}(A)$ be arbitrary. Then $C\subseteq A$, and since $A\subseteq B$, by @st2 we have $C\subseteq B$, that is, $C\in{\mathcal{P}}(B)$. Therefore ${\mathcal{P}}(A)\subseteq{\mathcal{P}}(B)$.

Conversely, suppose ${\mathcal{P}}(A)\subseteq{\mathcal{P}}(B)$. By @st2, $A\subseteq A$, so $A\in{\mathcal{P}}(A)$ and hence $A\in{\mathcal{P}}(B)$. This means $A\subseteq B$.
:::

::: تمرین #x2-4-10 [محض]
Prove that $A\subset B$ if and only if ${\mathcal{P}}(A)\subset{\mathcal{P}}(B)$.
--- راهنمایی 1
Use @x2-4-9. To show that ${\mathcal{P}}(A)\neq{\mathcal{P}}(B)$, look at the member $B$ of ${\mathcal{P}}(B)$.
--- پاسخ
Suppose $A\subset B$. Since $A\subseteq B$, by @x2-4-9 we have ${\mathcal{P}}(A)\subseteq{\mathcal{P}}(B)$. On the other hand, $B\in{\mathcal{P}}(B)$. If $B\in{\mathcal{P}}(A)$, then $B\subseteq A$, and together with $A\subseteq B$, @st2 would give $A=B$, contradicting $A\neq B$. So $B\notin{\mathcal{P}}(A)$, and hence ${\mathcal{P}}(A)\neq{\mathcal{P}}(B)$. Therefore ${\mathcal{P}}(A)\subset{\mathcal{P}}(B)$.

Conversely, suppose ${\mathcal{P}}(A)\subset{\mathcal{P}}(B)$. Since ${\mathcal{P}}(A)\subseteq{\mathcal{P}}(B)$, by @x2-4-9 we have $A\subseteq B$. If $A=B$, then ${\mathcal{P}}(A)={\mathcal{P}}(B)$, which is impossible. So $A\neq B$, and hence $A\subset B$.
:::

::: حاشیه-آزاد
Generalise the statements that are true.
:::

::: تمرین #x2-4-11 [محض]
Of the following statements, prove those that are true and refute the rest by giving a counter-example.

$i$. $(A\setminus B)\cap B=\phi$.

$ii$. $A\setminus(B\setminus C)=(A\setminus B)\cup C$.

$iii$. If $A\cup B=A$, then $B=\phi$.

$iv$. If $A\subset B$, then $A\cup C\subset B\cup C$.
--- راهنمایی 1
For each statement, first try small sets such as $\phi$ and $\{1\}$. If the statement seems true, prove it by taking an arbitrary member.
--- راهنمایی 2
In $ii$, consider the case $A=\phi$. In $iii$ and $iv$, use @st3 (part $v$).
--- پاسخ
$i$. True. If $x\in(A\setminus B)\cap B$, then $x\in A\setminus B$, so $x\notin B$, and also $x\in B$. This is a contradiction. So $(A\setminus B)\cap B$ has no members and equals $\phi$.

$ii$. False. Let $A=B=\phi$ and $C=\{1\}$. Then $A\setminus(B\setminus C)=\phi$ but $(A\setminus B)\cup C=\{1\}$. (In general only the inclusion $A\setminus(B\setminus C)\subseteq(A\setminus B)\cup C$ holds; in fact $A\setminus(B\setminus C)=(A\setminus B)\cup(A\cap C)$.)

$iii$. False. Let $A=B=\{1\}$. Then $A\cup B=A$ but $B\neq\phi$. (By @st3, $A\cup B=A$ only gives $B\subseteq A$.)

$iv$. False. Let $A=\phi$, $B=\{1\}$ and $C=\{1\}$. Then $A\subset B$, but $A\cup C=\{1\}=B\cup C$, so $A\cup C\not\subset B\cup C$. (What is true is that $A\subseteq B$ implies $A\cup C\subseteq B\cup C$.)
:::

::: تمرین #x2-4-12 [محض]
Prove that the necessary and sufficient condition for $A\subseteq B$ is that $B^c\subseteq A^c$. Conclude that the necessary and sufficient condition for $A=B$ is that $A^c=B^c$.
--- راهنمایی 1
For one direction, take an arbitrary member of $B^c$ and suppose it is in $A$. For the other, apply the same result to $B^c$ and $A^c$, after first showing that $(X^c)^c=X$.
--- پاسخ
Suppose $A\subseteq B$ and $x\in B^c$. Then $x\in{\mathcal{V}}$ and $x\notin B$. If $x\in A$, then $x\in B$, a contradiction. So $x\notin A$, and hence $x\in A^c$. Therefore $B^c\subseteq A^c$.

For the converse, first note that $(X^c)^c=X$ for every set $X$ in $\mathcal{V}$. Indeed, $x\in(X^c)^c$ means $x\in{\mathcal{V}}$ and $\sim(x\in{\mathcal{V}}\wedge x\notin X)$, and since $x\in{\mathcal{V}}$ is true, this is equivalent to $x\in X$ (every member of $X$ is in $\mathcal{V}$).

Now suppose $B^c\subseteq A^c$. Applying the first part to the sets $B^c$ and $A^c$ gives $(A^c)^c\subseteq(B^c)^c$, that is, $A\subseteq B$.

For the consequence, by @st2 and what we have proved,
$$A=B\Longleftrightarrow (A\subseteq B\wedge B\subseteq A)\Longleftrightarrow (B^c\subseteq A^c\wedge A^c\subseteq B^c)\Longleftrightarrow A^c=B^c.$$
:::

::: تمرین #x2-4-13 [محض]
Let $A=\{x:2x=6\}$ and $a=3$. Is $a=A$?
--- راهنمایی 1
First write $A$ by listing its members.
--- پاسخ
The only number satisfying $2x=6$ is $x=3$, so $A=\{3\}$. Hence $a=3$ is a member of $A$, that is, $a\in A$, but $a\neq A$. The number $3$ differs from the set whose only member is $3$, just as a box containing a hat differs from the hat itself. So the answer is no.
:::

::: تمرین #x2-4-14 [محض]
Is $\{\{2,3\}\}$ the same as $\{2,3\}$?
--- راهنمایی 1
Count the members of each of the two sets.
--- پاسخ
No. The set $\{\{2,3\}\}$ has only one member, namely the set $\{2,3\}$, whereas $\{2,3\}$ has two members, $2$ and $3$. For instance, $2\in\{2,3\}$ but $2\notin\{\{2,3\}\}$, since the number $2$ is not equal to the set $\{2,3\}$. So by the axiom of extension the two sets are not equal. In fact, $\{2,3\}\in\{\{2,3\}\}$.
:::

::: تمرین #x2-4-15 [محض]
Let
$$A=\{2,\{4,5\},4\}.$$
Which of the following statements are true?

$i$. $\{4,5\}\subseteq A$.

$ii$. $\{4,5\}\in A$.

$iii$. $\{\{4,5\}\}\subseteq A$.

$iv$. $5\in A$.

$v$. $\{5\}\in A$.

$vi$. $\{5\}\subseteq A$.
--- راهنمایی 1
The members of $A$ are exactly three things: $2$, $\{4,5\}$ and $4$. For "$\in$", ask whether the object is one of these three; for "$\subseteq$", ask whether every member of the object is one of these three.
--- پاسخ
$i$. False. $5\in\{4,5\}$ but $5\notin A$.

$ii$. True. $\{4,5\}$ is one of the members of $A$.

$iii$. True. The only member of $\{\{4,5\}\}$ is the set $\{4,5\}$, which is a member of $A$.

$iv$. False. $5$ is none of the three members of $A$.

$v$. False. $\{5\}$ is none of the three members of $A$.

$vi$. False. $5\notin A$.

So only statements $ii$ and $iii$ are true.
:::

::: حاشیه-آزاد
How does this statement differ from the sentence “*for every $A$, the necessary and sufficient condition for $A\cup B=A$ is that $B=\phi$*”?
:::

::: تمرین #x2-4-16 [محض]
Prove that the necessary and sufficient condition for having $A\cup B=A$ for every set such as $A$ is that $B=\phi$.
--- راهنمایی 1
For the necessity, apply the hypothesis to a suitable set $A$. Try $A=\phi$.
--- پاسخ
If $B=\phi$, then by @st3, for every set $A$ we have $A\cup B=A\cup\phi=A$.

Conversely, suppose that $A\cup B=A$ for every set $A$. Putting $A=\phi$ and using @st3 (commutativity and part $i$), we get $B=B\cup\phi=\phi\cup B=\phi$.

Note that the quantifier "for every $A$" governs the whole condition $A\cup B=A$. If we say instead "for every $A$, $A\cup B=A$ if and only if $B=\phi$", we get a false statement; a counterexample is given in @x2-4-11 (part $iii$).
:::

::: تمرین #x2-4-17 [محض]
Find the sets ${\mathcal{P}}(\phi)$, ${\mathcal{P}}({\mathcal{P}}(\phi))$ and ${\mathcal{P}}({\mathcal{P}}({\mathcal{P}}(\phi)))$.
--- راهنمایی 1
${\mathcal{P}}(\phi)=\{\phi\}$ is given in the text. Each time, compute the power set of the set just obtained. The numbers of members are 1, 2 and 4.
--- پاسخ
The only subset of $\phi$ is $\phi$ itself, so ${\mathcal{P}}(\phi)=\{\phi\}$.

The one-element set $\{\phi\}$ has two subsets, so ${\mathcal{P}}({\mathcal{P}}(\phi))=\{\phi,\{\phi\}\}$.

The two-element set $\{\phi,\{\phi\}\}$ has four subsets, so
$${\mathcal{P}}({\mathcal{P}}({\mathcal{P}}(\phi)))=\{\phi,\{\phi\},\{\{\phi\}\},\{\phi,\{\phi\}\}\}.$$
:::

::: تمرین #x2-4-18 [محض]
Find the set ${\mathcal{P}}(\{x,\{y,z\}\})$.
--- راهنمایی 1
The set $\{x,\{y,z\}\}$ has two members: $x$ and $\{y,z\}$. Do not look inside $\{y,z\}$.
--- پاسخ
If $x\neq\{y,z\}$, the given set has two members, $x$ and $\{y,z\}$, and
$${\mathcal{P}}(\{x,\{y,z\}\})=\{\phi,\{x\},\{\{y,z\}\},\{x,\{y,z\}\}\}.$$
Note that, for instance, $\{y\}$ and $\{x,y\}$ are not members of this power set, since $y$ is not a member of $\{x,\{y,z\}\}$ (except in the special case $y=x$).

If $x=\{y,z\}$, the given set is just $\{x\}$, and its power set is $\{\phi,\{x\}\}$.
:::

::: تمرین #x2-4-19 [محض]
Prove or refute the following equalities.

$i$. ${\mathcal{P}}(A\cup B)={\mathcal{P}}(A)\cup{\mathcal{P}}(B)$.

$ii$. ${\mathcal{P}}(A\cap B)={\mathcal{P}}(A)\cap{\mathcal{P}}(B)$.
--- راهنمایی 1
In $i$, try two distinct one-element sets, and look at $A\cup B$ as a subset of $A\cup B$.
--- راهنمایی 2
In $ii$, use the fact that $C\subseteq A\cap B$ if and only if $C\subseteq A$ and $C\subseteq B$.
--- پاسخ
$i$. False in general. Let $A=\{1\}$ and $B=\{2\}$. Then $\{1,2\}\in{\mathcal{P}}(A\cup B)$, but $\{1,2\}\notin{\mathcal{P}}(A)=\{\phi,\{1\}\}$ and $\{1,2\}\notin{\mathcal{P}}(B)=\{\phi,\{2\}\}$. So $\{1,2\}\notin{\mathcal{P}}(A)\cup{\mathcal{P}}(B)$. (The inclusion ${\mathcal{P}}(A)\cup{\mathcal{P}}(B)\subseteq{\mathcal{P}}(A\cup B)$ always holds, and equality occurs only when $A\subseteq B$ or $B\subseteq A$.)

$ii$. True. First we prove that $C\subseteq A\cap B$ if and only if $C\subseteq A$ and $C\subseteq B$. If $C\subseteq A\cap B$, then since $A\cap B\subseteq A$ and $A\cap B\subseteq B$, @st2 gives $C\subseteq A$ and $C\subseteq B$. Conversely, if $C\subseteq A$, $C\subseteq B$ and $x\in C$, then $x\in A$ and $x\in B$, so $x\in A\cap B$. Now
$$C\in{\mathcal{P}}(A\cap B)\Longleftrightarrow C\subseteq A\cap B\Longleftrightarrow (C\subseteq A\wedge C\subseteq B)\Longleftrightarrow C\in{\mathcal{P}}(A)\cap{\mathcal{P}}(B),$$
and by the axiom of extension ${\mathcal{P}}(A\cap B)={\mathcal{P}}(A)\cap{\mathcal{P}}(B)$.
:::

::: تمرین #x2-4-20 [محض]
Prove that $A\setminus B=A\setminus(A\cap B)$.
--- راهنمایی 1
Write membership of $x$ in each side in the language of propositions. With $p$ for $x\in A$ and $q$ for $x\in B$, you get two compound propositions whose equivalence you must show.
--- پاسخ
Let $x$ be an arbitrary object and let $p$ and $q$ be the propositions $x\in A$ and $x\in B$ respectively. Then
$$\begin{aligned} x\in A\setminus(A\cap B)&\Longleftrightarrow p\wedge\sim(p\wedge q)\\ &\Longleftrightarrow p\wedge(\sim p\vee\sim q)\\ &\Longleftrightarrow (p\wedge\sim p)\vee(p\wedge\sim q)\\ &\Longleftrightarrow p\wedge\sim q\\ &\Longleftrightarrow x\in A\setminus B.\end{aligned}$$
In this chain we used De Morgan's law, the distributivity of $\wedge$ over $\vee$, and the fact that $p\wedge\sim p$ is always false. By the axiom of extension, $A\setminus B=A\setminus(A\cap B)$.
:::

::: تمرین #x2-4-21 [محض]
Write the set $A\cup B$ as the [[union]] of two disjoint sets.
--- راهنمایی 1
Split the members of $A\cup B$ into two groups: those in $A$ and those not in $A$.
--- پاسخ
We have $A\cup B=A\cup(B\setminus A)$ and $A\cap(B\setminus A)=\phi$.

For the equality: since $B\setminus A\subseteq B$, every member of $A\cup(B\setminus A)$ is in $A\cup B$. Conversely, if $x\in A\cup B$, either $x\in A$, and then $x\in A\cup(B\setminus A)$, or $x\notin A$, and then $x\in B$, so $x\in B\setminus A$. In both cases $x\in A\cup(B\setminus A)$, and by @st2 the equality holds.

For disjointness: if $x\in A\cap(B\setminus A)$, then $x\in A$ and $x\notin A$, a contradiction.

(Writing $A\cup B=(A\setminus B)\cup B$ is also correct.)
:::

::: تمرین #x2-4-22 [محض]
Suppose $A_1\in A_2\in\ldots\in A_n$. Prove that $A_n\notin A_1$.
--- راهنمایی 1
This statement does not follow from the axioms the book has accepted so far. Another axiom is needed, called the *axiom of regularity* (or axiom of foundation): every non-empty set $X$ has a member $y$ with $y\cap X=\phi$.
--- راهنمایی 2
If $A_n\in A_1$, apply the axiom of regularity to the set $X=\{A_1,\ldots,A_n\}$. Which member of $X$ does each $A_i$ contain?
--- پاسخ
$A_1\in A_2\in\ldots\in A_n$ means that $A_i\in A_{i+1}$ for every $i<n$. The axioms stated in the book so far (extension, specification, pairing, union, power sets) are not enough to prove this statement. Read as a statement to be proved using the *axiom of regularity*, which is accepted in the usual set theory, the argument is as follows. The axiom of regularity says that every non-empty set $X$ has a member $y$ with $y\cap X=\phi$.

Suppose, for a contradiction, that $A_n\in A_1$, and put $X=\{A_1,\ldots,A_n\}$, which is non-empty. Every member of $X$ has a member in common with $X$: for $2\leq i\leq n$ we have $A_{i-1}\in A_i$ and $A_{i-1}\in X$, so $A_{i-1}\in A_i\cap X$; and $A_n\in A_1$ and $A_n\in X$, so $A_n\in A_1\cap X$. (When $n=1$, the assumption is $A_1\in A_1$, and $A_1\in A_1\cap X$.) So no member of $X$ is disjoint from $X$, which contradicts the axiom of regularity. Hence $A_n\notin A_1$.
:::

::: تمرین #x2-4-23 [محض]
Let $\mathcal{A}$ be a non-empty set of sets. Prove that there exists a unique set $M$ such that
$$\forall x(x\in M\Longleftrightarrow \forall A(A\in{\mathcal{A}}\Rightarrow x\in A)).$$
Which set is this $M$?
--- راهنمایی 1
Choose a member $A_0\in{\mathcal{A}}$ (this is where non-emptiness of $\mathcal{A}$ is used) and build a suitable subset of $A_0$ by the axiom of specification. For uniqueness, use the axiom of extension.
--- پاسخ
Since $\mathcal{A}$ is non-empty, there is some $A_0\in{\mathcal{A}}$. By the axiom of specification, the set
$$M=\{x\in A_0:\forall A(A\in{\mathcal{A}}\Rightarrow x\in A)\}$$
exists. We show that this $M$ has the required property. If $x\in M$, then by definition $\forall A(A\in{\mathcal{A}}\Rightarrow x\in A)$ is true. Conversely, if this proposition is true, then since $A_0\in{\mathcal{A}}$ we have $x\in A_0$, and hence $x\in M$.

Uniqueness: if $M'$ also has this property, then for every $x$ we have $x\in M\Longleftrightarrow x\in M'$, and by the axiom of extension $M=M'$.

This $M$ is the intersection of the members of $\mathcal{A}$, that is, $M=\bigcap_{A\in{\mathcal{A}}}A$.

Note that if $\mathcal{A}=\phi$, the right-hand side would be true for every $x$, because its antecedent is always false, and $M$ would have to contain every object. In that case there is no set $A_0$ to restrict $M$.
:::

::: تمرین #x2-4-24 [محض]
Can we have $A\subseteq\{A\}$ for a set such as $A$?
--- راهنمایی 1
$A\subseteq\{A\}$ means that every member of $A$ equals $A$. Try the smallest set you can think of.
--- پاسخ
Yes. For $A=\phi$ we have $\phi\subseteq\{\phi\}$, since the empty set is a subset of every set.

If $A$ is non-empty, $A\subseteq\{A\}$ means that the only possible member of $A$ is $A$ itself. So $A=\{A\}$, and consequently $A\in A$. Whether such a set exists is exactly the question of @x2-4-27. With the axiom of regularity no such set exists, so $A=\phi$ is the only set with this property.
:::

::: تمرین #x2-4-25 [محض]
Let $A=\phi$. Prove that for every $a\in A$ we have $a\subseteq A$. Can you find a non-empty set with this property?
--- راهنمایی 1
For the first part, think of a proposition whose antecedent is always false. For the second, look at @x2-4-3.
--- پاسخ
If $A=\phi$, the proposition $\forall a(a\in A\Rightarrow a\subseteq A)$ is true because its antecedent is always false: $a\in\phi$ is true for no $a$.

Yes, there are non-empty sets with this property. For example, $A=\{\phi\}$: its only member is $\phi$, and $\phi\subseteq A$. Another example is the four-element set of @x2-4-3. Also $\{\phi,\{\phi\}\}$ has this property, since $\phi\subseteq A$ and $\{\phi\}\subseteq A$.
:::

::: تمرین #x2-4-26 [محض]
Prove that for every set such as $A$ we have
$$\{\phi\}\in{\mathcal{P}}({\mathcal{P}}({\mathcal{P}}({\mathcal{P}}({\mathcal{P}}(A))))).$$
Also show that $\{A\}\in{\mathcal{P}}({\mathcal{P}}(A))$ and
$$\{\{\phi\},\{\{A\}\}\}\in {\mathcal{P}}({\mathcal{P}}({\mathcal{P}}({\mathcal{P}}(A)))).$$
Moreover, prove that $\{{\mathcal{P}}(B): B\subseteq A\}\in {\mathcal{P}}({\mathcal{P}}({\mathcal{P}}(A)))$.
--- راهنمایی 1
The main tool is that $X\in{\mathcal{P}}(Y)$ if and only if $X\subseteq Y$, and that a finite set $\{x_1,\ldots,x_k\}$ is a subset of $Y$ if and only if every $x_i$ is a member of $Y$. With these two facts, peel off one ${\mathcal{P}}$ at a time.
--- راهنمایی 2
Use @x2-4-5 (the empty set is a member of every power set) and @x2-4-9.
--- پاسخ
For brevity write ${\mathcal{P}}^1(A)={\mathcal{P}}(A)$ and ${\mathcal{P}}^{k+1}(A)={\mathcal{P}}({\mathcal{P}}^k(A))$.

First statement: $\{\phi\}\in{\mathcal{P}}^5(A)$ if and only if $\{\phi\}\subseteq{\mathcal{P}}^4(A)$, that is, $\phi\in{\mathcal{P}}^4(A)$. This is true, since ${\mathcal{P}}^4(A)$ is the power set of a set and, by @x2-4-5, contains the empty set.

Second statement: $\{A\}\in{\mathcal{P}}({\mathcal{P}}(A))$ if and only if $\{A\}\subseteq{\mathcal{P}}(A)$, that is, $A\in{\mathcal{P}}(A)$, that is, $A\subseteq A$, which is true by @st2.

Third statement: $\{\{\phi\},\{\{A\}\}\}\in{\mathcal{P}}^4(A)$ if and only if $\{\phi\}\in{\mathcal{P}}^3(A)$ and $\{\{A\}\}\in{\mathcal{P}}^3(A)$. The first means $\phi\in{\mathcal{P}}^2(A)$, which is true by @x2-4-5. The second means $\{A\}\in{\mathcal{P}}^2(A)$, which is the second statement.

Fourth statement: the set $\{{\mathcal{P}}(B):B\subseteq A\}$ exists by the axiom of specification as $\{X\in{\mathcal{P}}({\mathcal{P}}(A)):\exists B(B\subseteq A\wedge X={\mathcal{P}}(B))\}$, since by @x2-4-9, for every $B\subseteq A$ we have ${\mathcal{P}}(B)\subseteq{\mathcal{P}}(A)$, that is, ${\mathcal{P}}(B)\in{\mathcal{P}}({\mathcal{P}}(A))$. The same fact shows that every member of this set is a member of ${\mathcal{P}}^2(A)$. So $\{{\mathcal{P}}(B):B\subseteq A\}\subseteq{\mathcal{P}}^2(A)$, and hence
$$\{{\mathcal{P}}(B):B\subseteq A\}\in{\mathcal{P}}^3(A).$$
:::

::: حاشیه-آزاد
Can we accept the existence of such sets as an axiom?
:::

::: تمرین #x2-4-27 [محض]
Is there a set such as $A$ with $A=\{A\}$?
--- راهنمایی 1
If $A=\{A\}$, then $A\in A$. Do the axioms accepted so far forbid this? Read the margin note next to this exercise.
--- راهنمایی 2
Apply the axiom of regularity (every non-empty set $X$ has a member $y$ with $y\cap X=\phi$) to $X=\{A\}$.
--- پاسخ
The axioms the book has accepted so far prove neither the existence nor the non-existence of such a set. One can build a system in which a set with $A=\{A\}$ exists and another in which none does. That is why, as the margin note asks, we may accept either its existence or its non-existence as an axiom.

In the usual set theory the axiom of regularity is accepted: every non-empty set $X$ has a member $y$ with $y\cap X=\phi$. With this axiom the answer is no. Suppose $A=\{A\}$ and let $X=\{A\}$. The only member of $X$ is $A$. But $A\in A$ (since $A\in\{A\}=A$) and $A\in X$, so $A\in A\cap X$ and $A\cap X\neq\phi$. This contradicts the axiom of regularity. So no such set exists.
:::

::: تمرین #x2-4-28 [محض]
Are there two sets such as $A$ and $B$ with $A\in B$ and $B\in A$?
--- راهنمایی 1
As in @x2-4-27, the axioms accepted so far do not settle the answer. Apply the axiom of regularity to $X=\{A,B\}$.
--- پاسخ
The axioms stated in the book so far do not settle this question. Accepting the axiom of regularity (every non-empty set $X$ has a member $y$ with $y\cap X=\phi$), the answer is no.

Suppose $A\in B$ and $B\in A$, and put $X=\{A,B\}$. We have $B\in A$ and $B\in X$, so $B\in A\cap X$. Also $A\in B$ and $A\in X$, so $A\in B\cap X$. Hence neither member of $X$ is disjoint from $X$, which contradicts the axiom of regularity. So no such sets exist. (This is the case $n=2$ of @x2-4-22.)
:::

::: تمرین #x2-4-29 [محض]
Let $A$ be a set with $n$ members. How many subsets with $n-1$ members does $A$ have? How many subsets with an even number of members does it have? How many subsets does it have whose number of members is a multiple of $3$?
--- راهنمایی 1
A subset with $n-1$ members is determined by the member left out. For the even-sized subsets, fix a member $x$ and send each subset to another by "adding or removing $x$".
--- راهنمایی 2
For multiples of $3$, let $a_n$, $b_n$ and $c_n$ be the numbers of subsets whose number of members leaves remainder $0$, $1$ and $2$, respectively, on division by $3$. Write a recurrence by adding a new member to $A$, and follow the distance of these numbers from $2^n/3$.
--- پاسخ
Subsets with $n-1$ members: each such subset is determined by exactly one member of $A$ that is left out, so there are $n$ of them (for $n\geq 1$).

Subsets with an even number of members: if $n\geq 1$, fix a member $x\in A$. To each subset $C$ assign $C\setminus\{x\}$ if $x\in C$, and $C\cup\{x\}$ if $x\notin C$. This changes the number of members by one, and doing it twice gives back $C$. So the even-sized and the odd-sized subsets are paired off, and there are equally many of each. Since there are $2^n$ subsets altogether, there are $2^{n-1}$ even-sized subsets. (For $n=0$ the only subset is $\phi$, and the answer is $1$.)

Subsets whose number of members is a multiple of $3$: define $a_n$, $b_n$ and $c_n$ as in the hint. When a new member is added to an $n$-element set, the subsets not containing it keep their remainder, and those containing it move one remainder forward. So
$$a_{n+1}=a_n+c_n,\qquad b_{n+1}=b_n+a_n,\qquad c_{n+1}=c_n+b_n,$$
with $(a_0,b_0,c_0)=(1,0,0)$. Put $a_n=\frac{2^n+\alpha_n}{3}$, $b_n=\frac{2^n+\beta_n}{3}$ and $c_n=\frac{2^n+\gamma_n}{3}$. Since $2^{n+1}=2^n+2^n$, the same relations hold for $(\alpha_n,\beta_n,\gamma_n)$: $\alpha_{n+1}=\alpha_n+\gamma_n$, and so on. Starting from $(2,-1,-1)$ we get
$$(2,-1,-1)\to(1,1,-2)\to(-1,2,-1)\to(-2,1,1)\to(-1,-1,2)\to(1,-2,1)\to(2,-1,-1),$$
so the sequence repeats with period 6. Therefore
$$a_n=\frac{2^n+\alpha_n}{3},\qquad \alpha_n=\begin{cases}2 & n\equiv 0\\ 1 & n\equiv 1, 5\\ -1 & n\equiv 2, 4\\ -2 & n\equiv 3\end{cases}\pmod 6.$$
(For readers who know complex numbers, $\alpha_n=2\cos\frac{n\pi}{3}$.) For instance, for $n=4$ we get $a_4=\frac{16-1}{3}=5$, which agrees with $\binom{4}{0}+\binom{4}{3}=1+4=5$.
:::

::: تمرین #x2-4-30 [محض]
Prove that for every set such as $A$ with at least two members we have $\bigcap_{\phi\neq B\in{\mathcal{P}}(A)}B=\phi$.
--- راهنمایی 1
Why is the condition of at least two members needed? Try the cases $A=\phi$ and $A=\{a\}$.
--- راهنمایی 2
If $A$ has at least two members and $x\in A$, find a non-empty subset of $A$ that does not contain $x$.
--- پاسخ
The condition of at least two members is needed. If $A=\{a\}$, its only non-empty subset is $A$ itself, and the intersection is $\{a\}\neq\phi$. If $A=\phi$, there are no non-empty subsets at all; then, by the definition of intersection, every object lies in the intersection because the antecedent is always false (compare @x2-4-23), and the intersection is not empty.

Suppose $A$ has at least two members, and let $\mathcal{A}$ be the set of non-empty subsets of $A$. Suppose $x\in\bigcap_{B\in{\mathcal{A}}}B$. Since $A\in{\mathcal{A}}$, we have $x\in A$. Since $A$ has at least two members, there is some $y\in A$ with $y\neq x$. The set $\{y\}$ is a non-empty subset of $A$, so $x\in\{y\}$, that is, $x=y$, a contradiction. Therefore the intersection has no members and equals $\phi$.
:::

::: تمرین #x2-4-31 [محض]
Let $A$ and $B$ be two sets. The ⟦ix-103⟧⟦/⟧ *symmetric difference* of these two sets, denoted by ⟦sym-30⟧⟦/⟧$A\Delta B$, is defined as
$$A\Delta B=(A\setminus B)\cup(B\setminus A)$$
Prove that $A\Delta B=(A\cup B)\setminus(A\cap B)$.
--- راهنمایی 1
Write membership of $x$ in each side as a compound proposition, with $p$ for $x\in A$ and $q$ for $x\in B$, and prove the two propositions equivalent by distributivity or by a truth table.
--- پاسخ
Let $x$ be an arbitrary object and let $p$ and $q$ be the propositions $x\in A$ and $x\in B$ respectively. Then
$$x\in A\Delta B\Longleftrightarrow (p\wedge\sim q)\vee(q\wedge\sim p),\qquad x\in(A\cup B)\setminus(A\cap B)\Longleftrightarrow (p\vee q)\wedge\sim(p\wedge q).$$
Distributing $\vee$ over $\wedge$, we get
$$\begin{aligned} (p\wedge\sim q)\vee(q\wedge\sim p)&\equiv (p\vee q)\wedge(p\vee\sim p)\wedge(\sim q\vee q)\wedge(\sim q\vee\sim p)\\ &\equiv (p\vee q)\wedge(\sim p\vee\sim q)\\ &\equiv (p\vee q)\wedge\sim(p\wedge q),\end{aligned}$$
since $p\vee\sim p$ and $\sim q\vee q$ are always true, and in the last step we used De Morgan's law. So $x\in A\Delta B$ if and only if $x\in(A\cup B)\setminus(A\cap B)$, and by the axiom of extension $A\Delta B=(A\cup B)\setminus(A\cap B)$.
:::

# Chapter 3 · Numbers I

## 3.1 Introduction



We regarded logic as the grammar of mathematics and [[set|sets]] as the pieces of the delightful game we are engaged in. But before anything else we must broaden our encyclopaedia and identify the key pieces of the game. Special sets are the powerful pieces of our game, and if we do not have them at our disposal we cannot advance the game.

::: حاشیه-آزاد
*In modern mathematics algebra will acquire special importance, because numbers will soon have only a symbolic meaning!*
:::

Even up to this point, whenever we have tried out an example, we have assumed that we are familiar with the concept of number. Although giving numerical examples in the previous chapters did not weaken the solidity of the foundations of our discussion, and in fact helped to enrich our intuitive understanding, the time has now come to speak about the precise concept of *number*.

The first image of the concept of number that arises in the mind is that of a means of counting. But is this all the power that numbers have?

If number is a means of counting things counted, then without the things counted the existence of number is meaningless, and so, for example, we cannot speak about the *abstract* concept of the number 2 apart from its meaning *bound* to something such as 2 apples or 2 tables.

::: حاشیه-نقل‌قول
Number rules the universe.
گوینده: Pythagoras of Samos
سال‌ها: c. 569 BC – c. 475 BC
:::

The question is: what is 2 in the abstract sense, independently of the things being counted? If we can define number abstractly, then we can be sure that number exists independently of the things counted. This is what we intend to do in this chapter.

Once number has been defined, we are naturally forced, because of its uses, to speak about the operations between numbers, which is called the *algebra of numbers*. The existence of operations between numbers gives rise to equations, and finding solutions to equations will bring about the various kinds of numbers.

For instance, solving the equation $x+5=2$ will lead us to the *discovery*, or perhaps the *invention*, of negative numbers, and the equation $5x=2$ calls for the definition of fractions. Solving the equation $x^2=2$ will lead us to irrational numbers, and finally solving the equation $x^2=-1$ will guide us into the realm of complex numbers.

On the other hand, the existence of an order between numbers gives rise to inequalities, and so we shall face a wide field of algebraic problems. Functions defined on sets of numbers and the topics related to them all, without exception, start from this initial step, namely the definition of number: a step for which no end can be imagined.

Hence we must build the numbers so carefully and so solidly that they can bear the immense edifice of mathematics that will rest upon them. This is a task that Peano has already kindly and admirably taken on.

## 3.2 Peano's Axioms: Constructing the Natural Numbers



::: حاشیه-نقل‌قول
Questions that pertain to the foundations of mathematics, although treated by many in recent times, still lack a satisfactory solution. The difficulty has its main source in the ambiguity of language. That is why it is of the utmost importance to examine attentively the very words we use.
گوینده: Giuseppe Peano
سال‌ها: 27 Aug 1858 – 20 April 1932
:::

To define the natural numbers we can start by defining 0. The only tool we have for defining ⟦sym-31⟧⟦/⟧0 is [[set|sets]], and the first set whose existence is established for us is the [[empty set]]. So the following definition seems reasonable.

::: حاشیه-آزاد
Although we do not regard 0 as a natural number, we need the digit zero to represent large numbers, and so we are obliged to define it.
:::

::: تعریف
We define ⟦ix-104⟧⟦/⟧ *zero* to be $\phi$ and denote it by 0.
:::

Now that we have 0 as a number, if we can define the number after it and have something that guarantees the continuation of this process, then we can speak about larger numbers. But here two questions arise: first, what is meant by the *next number*? And second, what does *being larger* mean?

Clearly, in carrying the discussion forward we have drawn on our intuition, and so the next number and being larger are notions of which we have an intuitive understanding. This knowledge justifies for us the way the definitions are presented; otherwise, from a logical point of view, there is no need to give a reason for a definition. In this way we can only justify what we do, and if we refer to these notions before defining the next number and being larger, it is only so that we know towards which harbour the ship of our thought is sailing.

Now that we have a number called zero, it is reasonable to say by which letters we denote numerical variables, since we are allowed to use them at least to denote 0. From now on we shall denote numerical variables by the letters $n$, $m$ and the like.

::: تعریف
Let $n$ be an arbitrary number. The ⟦ix-105⟧⟦/⟧ *successor* or *immediate successor* of $n$, denoted by ⟦sym-32⟧⟦/⟧$n^+$, is defined as
$$n^+=n\cup\{n\}$$
In this case we call $n$ the ⟦ix-106⟧⟦/⟧ *predecessor* or *immediate predecessor* of the number $n^+$.
:::

::: مثال
We can now obtain other numbers by using 0. For instance, we have
$$\begin{eqnarray*}&&1=0^+=\phi\cup\{\phi\}=\{\phi\}=\{0\}\\ &&2=1^+=1\cup\{1\}=\{0\}\cup\{1\}=\{0,1\}\\ &&3=2^+=2\cup\{2\}=\{0,1\}\cup\{2\}=\{0,1,2\}. \end{eqnarray*}$$
:::

::: حاشیه-آزاد
Do we really know?
:::

But how far can this be continued? An axiom called the ⟦ix-107⟧⟦/⟧ *axiom of infinity* states that *there exists a set that contains 0 and contains the successor of each of its members*. Clearly we have not yet spoken of infinity, so this is merely a choice of name, the reason for which, of course, we know from our intuitive understanding of infinity.

::: تعریف
A set $A$ is called a ⟦ix-108⟧⟦/⟧ *hereditary set* if $0\in A$ and also
$$\forall n(n\in A\Rightarrow n^+\in A).$$
:::

With this definition, the axiom of infinity simply states that *there exists a hereditary set*.

::: قضیه #st4
Let $\mathcal{A}$ be a non-empty set of hereditary sets. Then the set $B=\bigcap_{A\in{\mathcal{A}}}A$ is also a hereditary set.
:::

::: اثبات @st4
Since for every $A\in{\mathcal{A}}$ we have $0\in A$, it follows that $0\in B$. Now let $n$ be an arbitrary member of $B$. Then for every $A\in{\mathcal{A}}$ we have $n\in A$, and since $A$ is hereditary, $n^+\in A$. Therefore for every $A\in{\mathcal{A}}$ we have $n^+\in A$, and so $n^+\in B$.
:::

::: تعریف
The [[intersection]] of all hereditary sets is called the set of ⟦ix-109⟧⟦/⟧ *arithmetic numbers* and is denoted by ⟦sym-33⟧⟦/⟧$\mathbb{W}$. Each member of this set is called an *arithmetic number*.
:::

::: حاشیه-آزاد
*Having children is hereditary: if your parents had no children, you will not have any either!*
:::

In fact, $\mathbb{W}$ is a [[subset]] of every hereditary set, and so the [[axiom of extension]] will imply its uniqueness.

::: تعریف
The set $\mathbb{W}\setminus\{0\}$ is called the set of ⟦ix-110⟧⟦/⟧ *natural numbers* and is denoted by ⟦sym-34⟧⟦/⟧$\mathbb{N}$. Each member of this set is called a *natural number*.
:::

Let us list the properties of the set $\mathbb{W}$ here. With a little modification, these properties can also be stated for $\mathbb{N}$.

::: قضیه #wproperties
The set $\mathbb{W}$ has the following properties:

$i$. $0\in\mathbb{W}$;

$ii$. if $n\in\mathbb{W}$, then $n^+\in\mathbb{W}$;

$iii$. if $S\subseteq\mathbb{W}$ is a hereditary set, then $S=\mathbb{W}$;

$iv$. for every $n\in\mathbb{W}$ we have $n^+\neq 0$;

$v$. if $n,m\in\mathbb{W}$ and $n^+=m^+$, then $n=m$.
:::

::: اثبات @wproperties
$i$ and $ii$ state that $\mathbb{W}$ is hereditary, and $iii$ says that $\mathbb{W}$ is a subset of every hereditary set. To prove $iv$, we observe, [[reductio ad absurdum|by contradiction]], that if $n^+=0$, then $n\cup\{n\}=\phi$, which is impossible.

To prove $v$, suppose $n^+=m^+$. Since $n\in n^+=m^+$, we have $n\in m^+=m\cup\{m\}$, and so $n\in m$ or $n=m$. In the same way we conclude that $m\in n$ or $m=n$. Now, by contradiction, if $n\neq m$, then by the rule of disjunctive syllogism we have $n\in m$ and $m\in n$.

Now, to complete the proof, let us prove two short lemmas together.⟦noend⟧
:::

::: لم #st5
Let $n\in\mathbb{W}$. Then none of the members of $n$ is a subset of $n$.
:::

::: حاشیه-آزاد
Is it possible for a set such as $A$ to be a member of itself?
:::

::: اثبات @st5
We want to use $iii$. Let $S$ be the set of all arithmetic numbers such as $n$ that are not subsets of any of their own members. Then, since 0 is not a subset of any of its members, we have $0\in S$. To show that $S$ is hereditary, suppose $n\in S$. We claim that $n^+\in S$. For this we must show that $n^+$ is neither a subset of $n$ nor a subset of any of the members of $n$. Clearly, since $n$ is not a member of $n$ (why?), $n^+$ is not a subset of $n$. Also, if $n^+$ were a subset of a member of $n$, say $x$, then we would have $n\subseteq x$, and so $x\notin n$. So $n^+$ cannot be a subset of a member of $n$. Therefore $S$ is a hereditary subset of $\mathbb{W}$, and so $iii$ implies that $S=\mathbb{W}$.
:::

::: لم #st6
Let $n\in\mathbb{W}$ and $m\in n$. Then $m\subseteq n$.
:::

::: حاشیه-آزاد
Some expressions do not live up to themselves, like the word *long*, which is itself not a long word at all. (The Persian original uses *bas*, meaning “very much”, which is itself hardly a very big word.) Does the expression “does not live up to itself” live up to itself?
:::

::: اثبات @st6
This time let $S$ be the set of all arithmetic numbers such as $n$ for which the statement of the lemma is true. Obviously $0\in S$. On the other hand, if $n\in S$, then $n^+$ is also in $S$, for suppose $m\in n^+$; then $m=n$ or $m\in n$. Therefore $m\subseteq n$, and so $m\subseteq n^+$. So $S$ is a hereditary subset of $\mathbb{W}$, and so $iii$ implies that $S=\mathbb{W}$.
:::

::: اثبات
⟦cont⟧We now return to the rest of the proof of the theorem. Since $n\in m$ and $m\in n$, by the second lemma $n\subseteq n$, which, in view of the first lemma, is impossible.
:::

The statements in the above theorem are known as the *Peano axioms*. The question may arise how we *proved* these axioms. What we did here was to prove these axioms by means of the axiom of infinity, and the statements above bear this name mainly because they are customarily so called. In any case, axioms cannot be proved, but equivalent forms can be given for them, and so nothing dangerous has happened by proving the above theorem.

Statement $iii$ in the above theorem is known as the ⟦ix-111⟧⟦/⟧ *principle of mathematical induction*. This statement can also be applied to $\mathbb{N}$. A more tangible form of the statement is as follows.

::: قضیه #esteghra «Mathematical induction»
Let $F$ be a property of arithmetic numbers such that

$i$. $F(0)$;

$ii$. for every $n\in\mathbb{W}$, if $F(n)$, then $F(n^+)$.

Then every arithmetic number such as $n$ has the property $F$. $\square$
:::

We have in fact proved this principle, and we stress that doing so is merely another statement of the earlier axioms. We call $F(0)$ the *base of the induction*, $F(n)$ the *induction hypothesis*, $F(n^+)$ the *induction conclusion*, $ii$ the *induction step*, and $n$ the *variable under induction*.

Induction enters mathematics in three forms:

**First,** in inductive definitions, that is, defining things successively and step by step, just as was done in the definition of the arithmetic numbers themselves, or, for example, what we encounter in the definition of recurrent or recursive sequences.

**Second,** in inductive proofs, that is, to prove the truth of a propositional predicate $P(n)$ for arithmetic $n$, we can do so step by step and recursively.

**Third,** in carrying out a process inductively. This is what is called an *algorithm*. In designing an algorithm to solve a problem, we follow a repetitive process by which the problem is turned into a simpler and smaller case. You can see an instance of this in computing the determinant of an $n\times n$ matrix or in computing $n!$.

::: حاشیه-آزاد
Another interesting example is the determinant of a matrix. The determinant is defined inductively, and it is computed by an inductive algorithm.
:::

The factorial is an interesting example, because it is an inductive definition, we often use induction to prove statements about it, and to compute it we choose a repetitive process.

Now let us see a practical application of inductive definitions. We want to define the algebraic operations between numbers inductively.

::: تعریف
Let $n$ and $m$ be two arbitrary arithmetic numbers. We define $n+0$ and $0+n$ to be $n$, and $n+m^+$ to be $(n+m)^+$. We call $+$ the ⟦ix-112⟧⟦/⟧⟦ix-113⟧⟦/⟧ *addition* and $n+m$ the ⟦ix-114⟧⟦/⟧ *sum* of the two numbers $n$ and $m$.
:::

With this definition we have $n^+=n+1$.

::: مثال
We have
$$\begin{eqnarray*} 2+3&=&2+2^+=(2+2)^+=(2+1^+)^+\\&=&((2+1)^+)^+=((2+0^+)^+)^+ =(((2+0)^+)^+)^+\\&=&((2^+)^+)^+=(3^+)^+=4^+=5. \end{eqnarray*}$$
:::

Isn't it interesting? We are gradually becoming wealthy. We have the numbers and can add them together. The pieces of our game are taking shape, and we can begin to play.

::: حاشیه-آزاد
One more important property of addition remains, namely the existence of an inverse for each element, about which we cannot say anything now.
:::

::: قضیه #st7
For every $n$, $m$ and $k$ in $\mathbb{W}$ we have

$i$. $n+m\in\mathbb{W}$(closure of addition);

$ii$. $(n+m)+k=n+(m+k)$ (associativity of addition);

$iii$. $n+0=0+n=n$ (existence of an identity element for addition);

$iv$. $n+m=m+n$ (commutativity of addition).
:::

::: اثبات @st7
$i$. We proceed by induction on $m$. For $m=0$ the statement is obvious. Suppose $n+m\in\mathbb{W}$. Then, since $\mathbb{W}$ is hereditary, we have $n+m^+=(n+m)^+\in\mathbb{W}$.

$ii$. We proceed by induction on $k$. For $k=0$ the statement is obvious. Suppose the statement holds for $k$. For $k^+$ we have
$$\begin{eqnarray*} (n+m)+k^+&=&((n+m)+k)^+\\&=&(n+(m+k))^+\\&=&n+(m+k)^+\\&=&n+(m+k^+).\end{eqnarray*}$$

$iii$. This is obvious by the definition of addition.

$iv$. We proceed by induction on $m$. For $m=0$ it is obvious. Suppose $n+m=m+n$; then we have
$$\begin{eqnarray*} n+m^+&=&(n+m)^+\\&=&(m+n)^+=m+n^+\\&=&m+(n+1)=m+(1+n)\\&=&(m+1)+n=m^++n. \end{eqnarray*}$$
:::

::: حاشیه-آزاد
This expression means that we take $m$ as the variable under induction.
:::

::: حاشیه-آزاد
*A mathematician was asked: What is seven times nine? He scratched his head and said: Well... it cannot be $61$, because $61$ is a prime. It cannot be $65$ either, because $65$ is a multiple of $5$. $67$ is a prime too... and $69$ is far too big. So the only case left is $63$!*
:::

Similarly, we can define multiplication inductively.

::: تعریف
Let $n$ and $m$ be two arbitrary arithmetic numbers. We define $n\cdot0$ and $0\cdot n$ to be $0$, $n\cdot 1$ and $1\cdot n$ to be $n$, and $n\cdot m^+$ to be $(n\cdot m)+n$. We call $\cdot$ the ⟦ix-115⟧⟦/⟧ *multiplication* and $n\cdot m$ the ⟦ix-116⟧⟦/⟧ *product* of the two numbers $n$ and $m$.
:::

For simplicity, instead of $n\cdot m$ we write $nm$.

::: قضیه
For every $n$, $m$ and $k$ in $\mathbb{W}$ we have

$i$. $nm\in\mathbb{W}$(closure of multiplication);

$ii$. $(nm)k=n(mk)$ (associativity of multiplication);

$iii$. $n1=1n=n$ (existence of an identity element for multiplication);

$iv$. $nm=mn$ (commutativity of multiplication);

$v$. $n(m+k)=nm+nk$ (distributivity of multiplication over addition). $\square$
:::

Now that addition and multiplication have been defined, we can turn to the definition of the relation “less than” between arithmetic numbers.

::: تعریف
Two arithmetic numbers $n$ and $m$ are called ⟦ix-117⟧⟦/⟧ *comparable* if $n=m$ or $n\in m$ or $m\in n$.
:::

::: لم #st8
Any two arithmetic numbers such as $n$ and $m$ are comparable.
:::

::: حاشیه-نقل‌قول
There are only two kinds of math books: those you cannot read beyond the first sentence, and those you cannot read beyond the first page.
گوینده: Chen Ning Yang
سال‌ها: 22 Sept 1922 – 18 Oct 2025
منبع: The Nobel Prize in Physics 1957
:::

::: اثبات @st8
We may assume that $n,m\neq 0$. We proceed by induction on $m$. For $m=1$ we have $m\in n$ or $m=n$. Suppose $n$ and $m$ are comparable. If $n=m$, then $n^+=m^+$, and so $n\in m^+$; hence $n$ and $m^+$ are comparable. If $n\in m$, then $n\in m^+$, and so $n$ and $m^+$ are comparable. And finally, if $m\in n$, then either $m^+\in n$ or $m^+=n$, and in either case $n$ and $m^+$ are comparable.
:::

::: حاشیه-آزاد
This fact itself can be proved by induction on $n$.
:::

::: نتیجه
$n\in m$ if and only if $n\subset m$. $\square$
:::

::: لم
For every $n$ and $m$ in $\mathbb{W}$, one and only one of $n=m$, $n\in m$ and $m\in n$ holds. $\square$
:::

::: تعریف
For two arithmetic numbers $n$ and $m$, we say that $n$ is ⟦ix-118⟧⟦/⟧ *less than* $m$, and write $n<m$, if $n\in m$. We say that $n$ is ⟦ix-119⟧⟦/⟧ *less than or equal to* $m$, and write $n\leq m$, if $n\in m$ or $n=m$.
:::

We also read $n<m$ as $m$ is ⟦ix-120⟧⟦/⟧ *greater than* $n$, and $n\leq m$ as $m$ is ⟦ix-121⟧⟦/⟧ *greater than or equal to* $n$.

::: قضیه
For every $n$, $m$ and $k$ in $\mathbb{W}$ we have

$i$. if $n<m$, then $n+k<m+k$;

$ii$. if $n<m$ and $k\neq 0$, then $nk<mk$. $\square$
:::

The existence of the relation “less than” on $\mathbb{W}$ helps us to speak about the ⟦ix-122⟧⟦/⟧ *least element* or ⟦ix-123⟧⟦/⟧ *minimum* of a subset such as $S$ of $\mathbb{W}$.

::: تعریف
Let $S$ be a non-empty subset of $\mathbb{W}$. A number $n_0\in S$ is called the *least element* of $S$ if for every $n\in S$ we have $n_0\leq n$.
:::

::: اصل #st9 «Well-ordering»
⟦ix-124⟧⟦/⟧*Well-ordering principle*. Every non-empty subset of $\mathbb{W}$ has a least element.
:::

::: حاشیه-آزاد
What is proved here is *the well-orderedness of the arithmetic numbers*, while the well-ordering principle is something we shall refer to in later chapters. In any case, this naming is mostly historical and should not be confused with the well-ordering principle.
:::

::: حاشیه-آزاد
*Is there a least uninteresting natural number? That must be an interesting property of this number!*
:::

::: اثبات @st9
Let $S$ be a non-empty subset of $\mathbb{W}$. Put
$$T=\{m:\forall n(n\in S\Rightarrow m\leq n)\}.$$
Then $T$ is a subset of $\mathbb{W}$ that contains 0, and for every $n\in S$ we have $n^+\notin T$.

$T$ contains a member such as $n_0$ with $n_0^+\notin T$, for otherwise, by the principle of induction, we would have $T=\mathbb{W}$, which is a contradiction. We claim that $n_0$ is the least element of $S$.

First, for every $n\in S$ we have $n_0\leq n$. Second, $n_0\in S$, for if this were not so, then, since $n_0\leq n$ and $n_0\notin S$, we would have $n_0<n$ for every $n\in S$. Therefore $n_0^+\leq n$, and so $n_0^+\in T$, which contradicts the way $n_0$ was chosen.
:::

Although we have built the arithmetic numbers and the operations of addition and multiplication, something still seems to be missing. We also need subtraction and division. With gratitude to Peano for building the arithmetic numbers and the operations of addition and multiplication, we end this section and postpone the introduction of subtraction and division to later chapters.

## 3.3 Exercises



::: تمرین #x3-3-1 [محض]
Prove the statements that appeared in this chapter without proof.
--- راهنمایی 1
First list the statements of the chapter that were given without proof: the theorem on the properties of multiplication, the corollary "$n\in m$ if and only if $n\subset m$", the lemma "exactly one of $n=m$, $n\in m$, $m\in n$ holds", the theorem on $<$ with addition and multiplication, and a few small steps inside proofs (such as the "why?" in the proof of @st5 and the equality $n^+=n+1$). Almost all of them follow by induction (@esteghra) with the help of the two lemmas @st5 and @st6.

--- راهنمایی 2
Before anything else, prove the following auxiliary statement by induction on $n$: if $m\in n$ then $m^+\in n$ or $m^+=n$. This is exactly the step used without comment in the proof of @st8. For multiplication, prove distributivity first, then associativity and finally commutativity. For commutativity, obtain the auxiliary equality $n^+m=nm+m$ by induction on $m$.

--- پاسخ
We prove the statements one by one. Throughout, induction means @esteghra.

$i$. Mathematical induction (@esteghra). Let $S=\{n\in\mathbb{W}:F(n)\}$. By the first condition $0\in S$, and by the second, if $n\in S$ then $n^+\in S$. So $S$ is a hereditary subset of $\mathbb{W}$, and by part $iii$ of @wproperties we have $S=\mathbb{W}$.

$ii$. The answer to "why?" in the proof of @st5. In that proof $n\in S$ means that $n$ is a subset of none of its members. If $n\in n$, then $n$ is a member of $n$ with $n\subseteq n$, contrary to $n\in S$. Hence $n\notin n$. More generally, @st5 gives $n\notin n$ for every $n\in\mathbb{W}$, since $n\subseteq n$.

$iii$. The equalities $n+1=n^+$ and $1+n=n^+$. We have $n+1=n+0^+=(n+0)^+=n^+$. The second equality is proved by induction on $n$. For $n=0$, $1+0=1=0^+$. If $1+n=n^+$, then $1+n^+=(1+n)^+=(n^+)^+$. This equality is used in the proof of part $iv$ of @st7.

$iv$. Auxiliary statement: if $n\in\mathbb{W}$ and $m\in n$, then $m^+\in n$ or $m^+=n$. We use induction on $n$. For $n=0$ the statement is vacuously true. Suppose it holds for $n$ and let $m\in n^+=n\cup\{n\}$. If $m=n$, then $m^+=n^+$. If $m\in n$, then by the induction hypothesis $m^+\in n$ or $m^+=n$, and in both cases $m^+\in n\cup\{n\}=n^+$. This is exactly what is used in the last case of the proof of @st8. Also, by an easy induction every $n\neq0$ in $\mathbb{W}$ contains $0$, so by this statement $1\in n$ or $1=n$. Thus the base of the proof of @st8 is also correct (there one should write "$1\in n$ or $1=n$").

$v$. Properties of multiplication. First note that the separate definitions $0\cdot n=0$ and $1\cdot n=n$ agree with the recursive rule, since by induction on $m$ we have $0\cdot m^+=0\cdot m+0=0$ and $1\cdot m^+=1\cdot m+1=m+1=m^+$. Also $n\cdot1=n\cdot0^+=n\cdot 0+n=n$.

(Closure) By induction on $m$: $n\cdot0=0\in\mathbb{W}$, and if $nm\in\mathbb{W}$ then by @st7 we have $nm^+=nm+n\in\mathbb{W}$.

(Identity element) This follows from the definition and the agreement noted above.

(Distributivity) We prove $n(m+k)=nm+nk$ by induction on $k$. For $k=0$ both sides equal $nm$. If the statement holds for $k$, then
$$\begin{aligned} n(m+k^+)&=n(m+k)^+=n(m+k)+n=(nm+nk)+n\\&=nm+(nk+n)=nm+nk^+.\end{aligned}$$

(Associativity) We prove $(nm)k=n(mk)$ by induction on $k$. For $k=0$ both sides are $0$. If the statement holds for $k$, then using distributivity
$$(nm)k^+=(nm)k+nm=n(mk)+nm=n(mk+m)=n(mk^+).$$

(Commutativity) First we prove $n^+m=nm+m$ by induction on $m$. For $m=0$ both sides are $0$. If $n^+m=nm+m$, then using the definition of addition and @st7
$$\begin{aligned} n^+m^+&=n^+m+n^+=(nm+m)+n^+=nm+(m+n^+)=nm+(m+n)^+,\\ nm^++m^+&=(nm+n)+m^+=nm+(n+m^+)=nm+(n+m)^+,\end{aligned}$$
and these are equal by commutativity of addition. Now we prove $nm=mn$ by induction on $n$. For $n=0$, $0\cdot m=0=m\cdot 0$. If $nm=mn$, then $n^+m=nm+m=mn+m=mn^+$.

$vi$. The corollary "$n\in m$ if and only if $n\subset m$". If $n\in m$, then $n\subseteq m$ by @st6. If $n=m$, we would have $m\in m$, which is impossible by part $ii$. So $n\subset m$. Conversely, suppose $n\subset m$. By @st8 one of $n=m$, $n\in m$, $m\in n$ holds. The case $n=m$ is excluded. If $m\in n$, then $m\subseteq n$ by @st6, and together with $n\subseteq m$ this gives $n=m$, which is impossible. Hence $n\in m$.

$vii$. The lemma "exactly one". By @st8 at least one holds. If $n=m$ and $n\in m$, then $n\in n$, impossible by part $ii$. If $n\in m$ and $m\in n$, then $m\subseteq n$ by @st6, hence $n\in n$, again impossible. The case $n=m$ and $m\in n$ is like the first one.

$viii$. The theorem on order and the operations. First, $<$ is transitive: if $a\in b$ and $b\in c$, then $b\subseteq c$ by @st6, so $a\in c$. Also, if $a<b$ then $a^+<b^+$, because by part $iv$ either $a^+\in b$ or $a^+=b$, and in both cases $a^+\in b\cup\{b\}=b^+$.

For the first statement we use induction on $k$. For $k=0$ it is the hypothesis. If $n+k<m+k$, then by what we have just said $(n+k)^+<(m+k)^+$, that is, $n+k^+<m+k^+$.

For the second statement, let $F(k)$ be the property "$k=0$ or $nk<mk$". $F(0)$ holds. Suppose $F(k)$ holds. If $k=0$, then $n\cdot1=n<m=m\cdot1$. If $k\neq0$, then $nk<mk$, and by the first statement and commutativity of addition
$$nk^+=nk+n<mk+n=n+mk<m+mk=mk^+,$$
so $nk^+<mk^+$ by transitivity. Hence $F(k^+)$ holds, and by induction $F(k)$ holds for every $k$. This is the second statement.
:::

::: تمرین #x3-3-2 [محض]
Prove that for every $n\in~\mathbb{W}$ we have $n\subseteq~\mathbb{W}$.
--- راهنمایی 1
Consider the set $S=\{n\in\mathbb{W}:n\subseteq\mathbb{W}\}$ and show that it is hereditary.

--- پاسخ
Let $S=\{n\in\mathbb{W}:n\subseteq\mathbb{W}\}$. Since $0=\phi\subseteq\mathbb{W}$, we have $0\in S$. If $n\in S$, then $n\subseteq\mathbb{W}$ and also $n\in\mathbb{W}$, so $\{n\}\subseteq\mathbb{W}$ and therefore $n^+=n\cup\{n\}\subseteq\mathbb{W}$. Moreover $n^+\in\mathbb{W}$ by part $ii$ of @wproperties. Thus $n^+\in S$. So $S$ is a hereditary subset of $\mathbb{W}$, and by part $iii$ of @wproperties we have $S=\mathbb{W}$; that is, $n\subseteq\mathbb{W}$ for every $n\in\mathbb{W}$.
:::

::: تمرین #x3-3-3 [محض]
Prove that for every $n,m\in~\mathbb{W}$ we have $n+m^+=n^++m$.
--- راهنمایی 1
Fix $n$ and use induction on $m$. Use only the definition of addition, namely $n+0=n$ and $n+m^+=(n+m)^+$.

--- پاسخ
Fix $n$ and use induction on $m$. For $m=0$ we have
$$n+0^+=(n+0)^+=n^+=n^++0.$$
Suppose $n+m^+=n^++m$. Then
$$n+(m^+)^+=(n+m^+)^+=(n^++m)^+=n^++m^+.$$
So by @esteghra the statement holds for every $m\in\mathbb{W}$.
:::

::: حاشیه-آزاد
This is called the cancellation law. Prove this law for multiplication as well; of course, $k$ must be non-zero.
:::

::: تمرین #x3-3-4 [محض]
Let $n,m,k\in~\mathbb{W}$ and $n+k=m+k$. Prove that $n=m$.
--- راهنمایی 1
Use induction on $k$.

--- راهنمایی 2
In the induction step write $n+k^+=(n+k)^+$ and use part $v$ of @wproperties.

--- پاسخ
Let $F(k)$ be the property "for all $n,m\in\mathbb{W}$, if $n+k=m+k$ then $n=m$". $F(0)$ holds since $n+0=n$ and $m+0=m$. Suppose $F(k)$ holds and $n+k^+=m+k^+$. By the definition of addition $(n+k)^+=(m+k)^+$, and by part $v$ of @wproperties $n+k=m+k$. Now $n=m$ by the induction hypothesis. So $F(k^+)$ holds, and by @esteghra the statement holds for every $k$.

Note that the cancellation law also holds for multiplication: if $nk=mk$ and $k\neq 0$, then $n=m$. Indeed, if $n\neq m$, say $n<m$, then by the theorem on order and multiplication (proved in @x3-3-1) $nk<mk$, that is, $nk\in mk$, which is incompatible with $nk=mk$ by the lemma "exactly one".
:::

::: تمرین #x3-3-5 [محض]
Let $n,m\in~\mathbb{W}$ and $n+m=0$. Prove that $n=m=0$.
--- راهنمایی 1
First show that every nonzero arithmetic number is the successor of an arithmetic number.

--- راهنمایی 2
If $m=p^+$, then $n+m=(n+p)^+$. Now use part $iv$ of @wproperties.

--- پاسخ
First we show that every $m\in\mathbb{W}$ with $m\neq0$ is of the form $p^+$ with $p\in\mathbb{W}$. Let $S=\{0\}\cup\{p^+:p\in\mathbb{W}\}$. Then $S\subseteq\mathbb{W}$, $0\in S$, and if $n\in S$ then $n\in\mathbb{W}$, so $n^+\in S$. Hence $S$ is hereditary, and by part $iii$ of @wproperties $S=\mathbb{W}$.

Now suppose $n+m=0$. If $m\neq0$, then $m=p^+$ and $n+m=n+p^+=(n+p)^+$, which is different from $0$ by part $iv$ of @wproperties. This contradiction shows that $m=0$. Then $n=n+0=n+m=0$. So $n=m=0$.
:::

::: تمرین #x3-3-6 [محض]
Prove that $2\times 2=4$.
--- راهنمایی 1
Apply the definition of multiplication to $2\cdot2=2\cdot1^+$ to reach $2+2$, then compute the sum as in the example $2+3=5$ in the text.

--- پاسخ
By the definition of multiplication and $n\cdot1=n$,
$$2\times2=2\cdot1^+=2\cdot1+2=2+2.$$
Also, by the definition of addition and $1=0^+$, $2=1^+$, $3=2^+$, $4=3^+$,
$$\begin{aligned}2+2&=2+1^+=(2+1)^+=(2+0^+)^+\\&=((2+0)^+)^+=(2^+)^+=3^+=4.\end{aligned}$$
Hence $2\times2=4$.
:::

::: تمرین #x3-3-7 [محض]
Let $n\in~\mathbb{W}$. Prove that there is no $m$ in $\mathbb{W}$ such that $n<m<n^+$.
--- راهنمایی 1
$m<n^+$ means $m\in n\cup\{n\}$. Examine the two cases separately.

--- پاسخ
Suppose $m\in\mathbb{W}$ and $n<m<n^+$. Then $n\in m$ and $m\in n^+=n\cup\{n\}$, so $m\in n$ or $m=n$. If $m\in n$, then both $n\in m$ and $m\in n$. If $m=n$, then both $n\in m$ and $n=m$. Both cases contradict the lemma "exactly one of $n=m$, $n\in m$, $m\in n$ holds" (proved in @x3-3-1). So no such $m$ exists.
:::

::: تمرین #x3-3-8 [محض]
Prove that for every $n\in~\mathbb{W}$ we have $n+n=2n$.
--- راهنمایی 1
Use induction on $n$. Note that $2n^+=2n+2$ and $a+2=(a^+)^+$.

--- راهنمایی 2
In the induction step use @x3-3-3 to write $n^++n=n+n^+$.

--- پاسخ
First note that for every $a\in\mathbb{W}$ we have $a+2=a+1^+=(a+1)^+=(a^+)^+$. Now we use induction on $n$. For $n=0$, $0+0=0=2\cdot0$. Suppose $n+n=2n$. Then, by the definition of addition and @x3-3-3,
$$\begin{aligned}n^++n^+&=(n^++n)^+=(n+n^+)^+=((n+n)^+)^+\\&=(n+n)+2=2n+2=2n^+.\end{aligned}$$
So by @esteghra the statement holds for every $n\in\mathbb{W}$.
:::

::: تمرین #x3-3-9 [محض]
Let $n,m\in~\mathbb{W}$ and $n<m$. Prove that $n^+\leq m$.
--- راهنمایی 1
Prove the stronger statement "for every $n\in m$, $n^+\in m$ or $n^+=m$" by induction on $m$.

--- راهنمایی 2
In the induction step, $n\in m^+$ means $n\in m$ or $n=m$.

--- پاسخ
Note that $n^+\leq m$ means $n^+\in m$ or $n^+=m$. Let $F(m)$ be the property "for every $n\in m$, $n^+\in m$ or $n^+=m$". $F(0)$ is vacuously true, since $0=\phi$ has no members. Suppose $F(m)$ holds and $n\in m^+=m\cup\{m\}$. If $n=m$, then $n^+=m^+$. If $n\in m$, then by the induction hypothesis $n^+\in m$ or $n^+=m$, and in both cases $n^+\in m\cup\{m\}=m^+$. So $F(m^+)$ holds, and by @esteghra $F(m)$ holds for every $m\in\mathbb{W}$. Now if $n<m$, that is, $n\in m$, then $n^+\leq m$.
:::

::: تمرین #x3-3-10 [محض]
Let $n,m\in~\mathbb{W}$ and $n<m<n^{++}$. Prove that $m=n^+$.
--- راهنمایی 1
$m<n^{++}$ means $m\in n^+\cup\{n^+\}$. Then use @x3-3-7.

--- پاسخ
Since $m<n^{++}$, we have $m\in n^{++}=n^+\cup\{n^+\}$, so $m\in n^+$ or $m=n^+$. If $m\in n^+$, then $n<m<n^+$, which is impossible by @x3-3-7. Hence $m=n^+$.
:::

# Chapter 4 · Relations and Functions

## 4.1 Introduction



::: حاشیه-آزاد
The concept of function first appeared, in a more general form, in the fourteenth century in the schools of natural philosophy at Oxford and Paris.
:::

In this chapter we turn our attention to a special kind of [[set|sets]] known as *relations*. The expression $2<3$ can be regarded as a [[proposition]] which expresses a kind of relation between the number 2 and the number 3, and this is exactly what we call the less-than relation. In other words, we can say that $2<3$ states that 2 stands in the less-than relation to 3. True propositions of this kind, which give us some information about two objects, are used a great deal in mathematics. For example, we write $3\not < 2$ or $\mathbb{E}~\subseteq~\mathbb{N}$. What matters is that in such propositions we deal with two objects whose order of mention is important. For instance, “*2 is less than 3*” is very different from “*3 is less than 2*”.

This new definition will enable us to bring mathematical relations, which are among our important tools, formally into the discussion. There are also special relations which we shall call *functions*, and it goes without saying what an enormous role functions play in mathematics.

Introducing equivalence relations and their connection with *partitions* and zero-one matrices provides an attractive setting for tackling new problems. The concepts of this chapter can be regarded as a window onto advanced and specialised concepts of mathematics.

## 4.2 Ordered Pair, Cartesian Product



::: حاشیه-نقل‌قول
It is not enough to have a good mind; the main thing is to use it well.
گوینده: René Descartes
:::

According to what was said in the introduction, we need a concept that specifies two particular objects and for which order also matters. But what are our tools for introducing this concept? We can only use [[set|sets]]. If our two objects are, say, $a$ and $b$, then $\{a,b\}$ specifies these two objects, but unfortunately $\{a,b\}=\{b,a\}$.

Can we simply lay down a new symbol such as $\rightarrow$ and say, for example, that $a\rightarrow b$ is something that specifies the two objects $a$ and $b$ and in whose writing order matters? The important point is that nothing is defined by a property. We must first define a concept and then state its properties. We have no quarrel about the name we shall give to this concept. In the end we shall find a suitable word that conveys the twoness of these objects and also indicates that order matters; but what matters is how to do this with our tools, namely sets. The next definition accomplishes this task cleverly.

::: تعریف
Let $a$ and $b$ be two objects in $\mathcal{V}$. The ⟦ix-125⟧⟦/⟧ *ordered pair* of $a$ and $b$, denoted ⟦sym-35⟧⟦/⟧$(a,b)$, is defined to be $\{\{a\},\{a,b\}\}$. We call $a$ the ⟦ix-126⟧⟦/⟧ *first coordinate* or first component, and $b$ the ⟦ix-127⟧⟦/⟧ *second coordinate* or second component, of this ordered pair.
:::

We have already discussed the fact that in a situation like this it is pointless to ask *why* this concept was defined in this way. What must be checked logically is that the definition is comprehensive and exclusive and, of course, that it meets our needs. But what are our needs? The next theorem is everything we expect from an ordered pair.

::: حاشیه-آزاد
What is the ordered pair (the best question, the best answer)?
:::

::: قضیه #st10
Let $a$, $b$, $c$ and $d$ be four arbitrary objects in $\mathcal{V}$. Then
:::

$$(a,b)=(c,d)\Longleftrightarrow (a=c\wedge b=d).$$

::: حاشیه-آزاد
The best question is **What is the ordered pair (the best question, the best answer)?** and the best answer to it is exactly what has just been said!
:::

::: اثبات @st10
Suppose $(a,b)=(c,d)$. In the case $a=b$ we have
$$\begin{eqnarray*}\{\{c\},\{c,d\}\}&=&(c,d)\\&=&(a,b)\\&=&(a,a)\\&=&\{\{a\},\{a,a\}\}\\ &=&\{\{a\},\{a\}\}\\&=&\{\{a\}\}.\end{eqnarray*}$$
Now since the set $\{\{a\}\}$ has one member, $\{\{c\},\{c,d\}\}$ must also have one member, and so $c=d$. Therefore $\{\{c\}\}=\{\{a\}\}$, and so $a=b=c=d$.

Now suppose $a\neq b$. Then $(a,b)$ is a two-element set, and so $(c,d)$ must be one too. Hence $c\neq d$. We have
$$\{\{c\},\{c,d\}\}=\{\{a\},\{a,b\}\}.$$
Since $\{c\}\in(c,d)=(a,b)$, we have $\{c\}\in(a,b)$. Therefore $\{c\}=\{a\}$ or $\{c\}=\{a,b\}$. But $\{a,b\}$ has two elements and so cannot be equal to $\{c\}$. Consequently, the rule of disjunctive syllogism requires that $\{c\}=\{a\}$, and so $c=a$.

Also, since $\{c,d\}\in(c,d)=(a,b)$, either $\{c,d\}=\{a\}$ (which is impossible) or we must have $\{c,d\}=\{a,b\}$. Therefore, since $c=a$, we conclude that $b=d$.

Conversely, suppose $a=c$ and $b=d$. Then
$$(a,b)=\{\{a\},\{a,b\}\}=\{\{c\},\{c,d\}\}=(c,d).$$
:::

This theorem shows that order matters in an ordered pair, that is, for example, $(2,3)\neq(3,2)$.

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$. The ⟦ix-128⟧⟦/⟧ *cartesian product* of $A$ and $B$, denoted ⟦sym-36⟧⟦/⟧$A\times B$, is defined to be the set
$$\{(a,b):a\in A\wedge b\in B\}$$
of all such ordered pairs.
:::

::: مثال
Let $A=\{1,2\}$ and $B=\{a,b,c\}$. Then
$$A\times B=\{(1,a),(1,b),(1,c),(2,a),(2,b),(2,c)\}$$
and
$$B\times A=\{(a,1),(a,2),(b,1),(b,2),(c,1),(c,2)\}.$$
:::

This example shows that $A\times B$ is not necessarily equal to $B\times A$.

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$. Every [[subset]] $R$ of $A\times B$ is called a ⟦ix-129⟧⟦/⟧⟦ix-130⟧⟦/⟧ *relation* from $A$ to $B$. If $(a,b)\in R$, we say that $a$ is related to $b$ by $R$ and write ⟦sym-37⟧⟦/⟧$aRb$; otherwise we write $a\not R b$.
:::

::: حاشیه-آزاد
For the set $\{1\}$, what does the equality relation equal?
:::

The following example justifies the use of this notation.

::: حاشیه-آزاد
Note that in the notation $aRb$ the required verb is implicit, and so, for example, the phrase “*if $aRb$...*” must be read as “*if $a$ is related to $b$ by $R$...*” and the phrase “*if..., then $aRb$*” must be read as “*if..., then $a$ is related to $b$ by $R$*”. Hence, for example, writing the expression $2=1+1$ as “*$2=1+1$ is*” is *completely wrong*, since the verb *is* is already implicit in the symbol $=$.
:::

::: مثال
Let $A=\{1,2,3\}$. Then
$$R=\{(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)\}$$
is a relation from $A$ to $A$. This relation is just the *less than or equal to* relation, and so $R$ can also be denoted by $\leq$. For example, instead of $(1,2)\in R$ we write $1R2$ or $1\leq2$, and instead of $(2,1)\notin R$ we write $2\not R 1$ or $2\not\leq 1$.
:::

::: حاشیه-آزاد
Such a relation is also called a relation in $A$.
:::

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$ and let $R$ be a relation from $A$ to $B$. The set of all first coordinates of the members of $R$ is called the ⟦ix-131⟧⟦/⟧ *domain* of $R$ and is denoted by ⟦sym-38⟧⟦/⟧${\mathcal{D}}(R)$. Also, the set of all second coordinates of the members of $R$ is called the ⟦ix-132⟧⟦/⟧ *range* of $R$ and is denoted by ${\mathcal{R}}(R)$. In this case we call $A$ the ⟦ix-133⟧⟦/⟧ *initial set* and $B$ the ⟦ix-134⟧⟦/⟧ *terminal set* of the relation $R$.
:::

::: حاشیه-آزاد
Note the difference between $\mathcal{D}$ and $D$, and between $\mathcal{R}$ and $R$.
:::

::: حاشیه-آزاد
In fact, for the set $\{1\}$ we have $==\{(1,1)\}.$
:::

The domain and range can be defined symbolically
$$\begin{eqnarray*}&&{\mathcal{D}}(R)=\{a\in A:\exists b(b\in B\wedge aRb)\}\\ &&{\mathcal{R}}(R)=\{b\in B:\exists a(a\in A\wedge aRb)\}\end{eqnarray*}$$
as well.

::: تعریف
Let $R$ be a relation from $A$ to $B$. Then we call $R$ a relation

$i$. from $A$ into $B$, and write $R:A\to B$, if ${\mathcal{D}}(R)\subseteq A$ and ${\mathcal{R}}(R)\subseteq B$;

$ii$. from $A$ onto $B$, and write $R:A \twoheadrightarrow B$, if ${\mathcal{D}}(R)\subseteq A$ and ${\mathcal{R}}(R)=B$;

$iii$. on $A$ into $B$, and write ⟦sym-39⟧⟦/⟧$R:A \rightarrowtail B$, if ${\mathcal{D}}(R)=A$ and ${\mathcal{R}}(R)\subseteq B$;

$iv$. on $A$ onto $B$, and write $R:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail B$, if ${\mathcal{D}}(R)=A$ and ${\mathcal{R}}(R)=B$.

In cases $i$ and $iii$ the relation $R$ is called ⟦ix-135⟧⟦/⟧ *into*, and in cases $ii$ and $iv$ the relation $R$ is called ⟦ix-136⟧⟦/⟧ *onto*. Also, every relation from $A$ to $A$ is called a *relation in* $A$.
:::

::: تعریف
Let $A$ be an arbitrary set in $\mathcal{V}$. The relation
$$\{(a,a):a\in A\}$$
is called the ⟦ix-137⟧⟦/⟧⟦ix-138⟧⟦/⟧ *identity relation* on $A$ and is denoted by $id_A$ or ⟦sym-40⟧⟦/⟧$\iota_A$.
:::

::: حاشیه-آزاد
The symbol $\iota$ is the ninth letter of the Greek alphabet and is read *iota*.
:::

We can now turn to introducing the various kinds of relations. Since we want to have all these kinds side by side, we specify them in the following comprehensive definition, and after that we shall clarify the definitions by giving examples.

::: حاشیه-آزاد
Is the relation of being a brother symmetric among human beings?
:::

::: حاشیه-آزاد
A subset of an ordered set ⟦sym-42⟧⟦/⟧$(A,\preceq)$ is called an *antichain* if no two of its members are comparable with each other. If $X$ is an $n$-element set and $\preceq$ is the relation $\subseteq$ on ${\mathcal{P}}(X)$, how many members does the largest antichain have?
:::

::: حاشیه-آزاد
Let $(A,\preceq)$ be a partially ordered set. Sometimes the members of $A$ are represented by points, and if $a\preceq b$ but there is no other $c$ with $a\preceq c\preceq b$, then $a$ is drawn below $b$ and the two are joined by a line. The resulting figure is called the *graph* of the poset $(A,\preceq)$.
:::

::: تعریف
Let $A$ be an arbitrary set in $\mathcal{V}$ and let $R$ be a relation in $A$. Then we call $R$

$i$. ⟦ix-139⟧⟦/⟧⟦ix-140⟧⟦/⟧⟦ix-141⟧⟦/⟧⟦ix-142⟧⟦/⟧⟦ix-143⟧⟦/⟧⟦ix-144⟧⟦/⟧ *reflexive* if
$$\forall a(a\in A\Rightarrow aRa).$$

$ii$. ⟦ix-145⟧⟦/⟧⟦ix-146⟧⟦/⟧⟦ix-147⟧⟦/⟧⟦ix-148⟧⟦/⟧⟦ix-149⟧⟦/⟧⟦ix-150⟧⟦/⟧ *irreflexive* if
$$\forall a(a\in A\Rightarrow a\not R a).$$

$iii$. ⟦ix-151⟧⟦/⟧⟦ix-152⟧⟦/⟧ *transitive* if
$$\forall a\forall b\forall c((a,b,c\in A\wedge aRb\wedge bRc)\Rightarrow aRc).$$

$iv$. ⟦ix-153⟧⟦/⟧⟦ix-154⟧⟦/⟧ *symmetric* if
$$\forall a\forall b((a,b\in A\wedge aRb)\Rightarrow bRa).$$

$v$. ⟦ix-155⟧⟦/⟧⟦ix-156⟧⟦/⟧ *asymmetric* if
$$\forall a\forall b((a,b\in A\wedge aRb)\Rightarrow b\not R a).$$

$vi$. ⟦ix-157⟧⟦/⟧⟦ix-158⟧⟦/⟧ *anti-symmetric* if
$$\forall a\forall b((a,b\in A\wedge aRb\wedge bRa)\Rightarrow a=b).$$

$vii$. ⟦ix-159⟧⟦/⟧⟦ix-160⟧⟦/⟧ *connected* if
$$\forall a\forall b(a,b\in A\Rightarrow(aRb\vee bRa)).$$
A set together with a connected relation is called a ⟦ix-161⟧⟦/⟧ *chain*.

$viii$. ⟦ix-162⟧⟦/⟧⟦ix-163⟧⟦/⟧ *obedient to the weak trichotomy principle* if
$$\forall a\forall b(a,b\in A\Rightarrow(aRb\vee bRa\vee a=b)).$$

$ix$. ⟦ix-164⟧⟦/⟧⟦ix-165⟧⟦/⟧ *obedient to the strong trichotomy principle* if
$$\forall a\forall b(a,b\in A\Rightarrow(aRb~\underline{\vee}~bRa~\underline{\vee}~a=b)).$$

$x$. an ⟦ix-166⟧⟦/⟧⟦ix-167⟧⟦/⟧ *equivalence* if it is reflexive, symmetric and transitive. Equivalence relations are usually denoted by the symbol $\equiv$ or ⟦sym-41⟧⟦/⟧$\simeq$.

$xi$. a ⟦ix-168⟧⟦/⟧⟦ix-169⟧⟦/⟧ *partial order* if it is reflexive, anti-symmetric and transitive. Partial orders are usually denoted by the symbol $\preceq$.

$xii$. a ⟦ix-170⟧⟦/⟧⟦ix-171⟧⟦/⟧ *strict order* if it is irreflexive and transitive. Strict orders are usually denoted by the symbol $\prec$.

$xiii$. a ⟦ix-172⟧⟦/⟧⟦ix-173⟧⟦/⟧ *total order* if it is a partial order and connected. Total orders are also usually denoted by the symbol $\preceq$. By an ⟦ix-174⟧⟦/⟧ *order relation* we mean a relation such as $\preceq$ which may be a partial or a total order. In this case we call $(A,\preceq)$ an ⟦ix-175⟧⟦/⟧ *ordered set*. For more emphasis we can say partially ordered set or totally ordered set.
:::

::: حاشیه-آزاد
The word *obedient* here renders the Persian *tābe‘*, which is also the Persian word for “function” in the technical sense that comes later; the two differ. In fact, *tābe‘* here means “one that obeys”.
:::

::: حاشیه-آزاد
Note that the symbol $\preceq$ is different from $\leq$.
:::

::: حاشیه-آزاد
Note that the symbol $\prec$ is different from $<$.
:::

::: حاشیه-آزاد
A partially ordered set is also called a *poset*. This word is taken from the English phrase **p** artially **o** rdered **set**.
:::

After this gruelling definition, allow us to clarify the subject by giving a few examples.

::: مثال
Let $A$ be the set of human beings and $R$ the relation of being a child of. In other words, let
$$R=\{(a,b):a,b\in A\wedge a\mbox{ is a child of }b\}.$$
Then $R$ is irreflexive, since nobody is their own child; it is asymmetric, since if $a$ is a child of $b$ then $b$ cannot be a child of $a$; it is not transitive, since if $a$ is a child of $b$ and $b$ is a child of $c$ then $a$ will not be a child of $c$; it is not connected, since if, for example, we take two brothers $a$ and $b$, then neither is $a$ a child of $b$ nor is $b$ a child of $a$; and it does not obey the trichotomy principle, for the same reason.
:::

::: مثال
Let $A$ be the set of human beings and $R$ the relation of being of the same height. Then $R$ is an equivalence relation, since everyone is the same height as themselves; if $a$ is the same height as $b$ then $b$ is also the same height as $a$; and finally, if $a$ is the same height as $b$ and $b$ the same height as $c$, then $a$ is the same height as $c$.
:::

::: مثال
Let $A=\{ \clubsuit , \diamondsuit , \heartsuit , \spadesuit \}$ and
$$R=\{( \clubsuit , \clubsuit ), ( \clubsuit , \diamondsuit ), ( \diamondsuit , \clubsuit ), ( \heartsuit , \spadesuit )\}.$$
Then $R$ is neither reflexive nor irreflexive. Since $( \diamondsuit , \diamondsuit )\notin R$, it is not reflexive, and since $( \clubsuit , \clubsuit )\in R$, it is not irreflexive either.

Moreover, $R$ is neither symmetric nor asymmetric. Since $( \heartsuit , \spadesuit )\in R$ but $( \spadesuit , \heartsuit )\notin R$, it is not symmetric, and since $( \clubsuit , \diamondsuit )\in R$ and $( \diamondsuit , \clubsuit )\in R$, it is not asymmetric either.
:::

In the definition of an equivalence relation we saw that it must be reflexive, symmetric and transitive. But does one of these three properties not follow from the other two? See the following ⟦ix-176⟧⟦/⟧ *non-theorem*.

::: حاشیه-آزاد
This term is something we have not come across so far. But one can guess what it means. Although *non-theorem* is not a swear word, its presence among the theorems is something incongruous. We have included this non-theorem here so that together we can see an example of the unintended false statements that arise purely from bad writing.
:::

::: حاشیه-آزاد
Let $X$ be a three-element set and let $\preceq$ be the relation $\subseteq$ on ${\mathcal{P}}(X)$. Draw the poset $({\mathcal{P}}(X),\subseteq)$ (it has the shape of a cube).
:::

::: قضیه #st11 «Non-theorem»
Every symmetric and transitive relation is reflexive.
:::

::: اثبات «Non-proof»
We have
$$aRb\Rightarrow bRa$$
since $R$ is symmetric. And
$$aRb\wedge bRa\Rightarrow aRa$$
since $R$ is transitive. Hence $aRa$, and so $R$ is reflexive.
:::

::: حاشیه-آزاد
We do not intend to teach bad habits with this muddled *non-proof*, but Luqman the Wise was asked: “From whom did you learn good manners?” He said: “From the ill-mannered!”
:::

Apart from the very bad style of writing we used in this non-proof, the basis of the argument is wrong. Using transitivity and putting $a$ in place of $c$ in the definition of a transitive relation is not a problem, and since in this definition the variable $c$ is bound by the quantifier $\forall$, we are entitled to do this. The flaw in the argument is that there is a very great difference between “*if..., then...*” and “*since..., therefore...*”.

In fact, “*if $p$, then $q$*” means $p\Rightarrow q$, and “*since $p$, therefore $q$*” means $((p\Rightarrow q)\wedge p)\vdash q$. In the definition of a symmetric relation we do not say that since $aRb$, therefore $bRa$ must hold; rather, we say that if $aRb$ then $bRa$.

But all the above explanations show only that *this argument* is wrong, and we have not yet given any reason why being symmetric and transitive *does not imply* being reflexive. What we need is a counter-example.

::: مثال
Let $A=\{1,2,3\}$ and
$$R=\{(1,1),(1,2),(2,1),(2,2)\}.$$
Then $R$ is symmetric and transitive but not reflexive, since $(3,3)\notin R$.
:::

Continuing the examples for the comprehensive definition of this section, we give examples of equivalence relations and ordered sets.

::: حاشیه-آزاد
As we know, this relation is called congruence modulo $7$.
:::

::: مثال #equiv7
Consider the set of [[natural numbers]]. We define the relation $\equiv_7$ in $\mathbb{N}$ by
$$\equiv_7=\{(n,m):n,m\in\mathbb{N}\wedge |n-m|\mbox{ is a multiple of 7}\}$$
Then $\equiv_7$ is an equivalence relation, because

firstly, for every $n\in\mathbb{N}$ we have $n\equiv_7 n$, since $n-n=0$ is a multiple of 7. Hence $\equiv_7$ is reflexive.

Secondly, if $n$ and $m$ are natural numbers and $n\equiv_7 m$, then $|n-m|$ is a multiple of 7, and so is $|m-n|$. Hence $\equiv_7$ is symmetric.

Thirdly, if $n$, $m$ and $k$ are natural numbers with $n\equiv_7 m$ and $m\equiv_7 k$, then $|n-m|$ and $|m-k|$ are multiples of 7, and so is $|n-k|$ (why?). Hence $n\equiv_7 k$. Consequently $\equiv_7$ is transitive.
:::

::: مثال #inclusion
Let $A$ be an arbitrary set in $\mathcal{V}$. Consider the inclusion relation, that is $\subseteq$, in ${\mathcal{P}}(A)$. Then $({\mathcal{P}}(A),\subseteq)$ is a partially ordered set, because

firstly, $\subseteq$ is reflexive, since for every $B$ in ${\mathcal{P}}(A)$ we have $B\subseteq B$.

Secondly, $\subseteq$ is anti-symmetric, since by the [[axiom of extension]], if for $B$ and $C$ in ${\mathcal{P}}(A)$ we have $B\subseteq C$ and $C\subseteq B$, then $B=C$.

Thirdly, if for $B$, $C$ and $D$ in ${\mathcal{P}}(A)$ we have $B\subseteq C$ and $C\subseteq D$, then $B\subseteq D$.
:::

::: مثال
Let $A$ be an arbitrary set in $\mathcal{V}$. Consider the proper inclusion relation, that is $\subset$, in ${\mathcal{P}}(A)$. Then $({\mathcal{P}}(A),\subset)$ is a strictly ordered set, because, as in the example above, $\subset$ is transitive, and moreover, since no set is a proper subset of itself, $\subset$ is irreflexive.
:::

::: حاشیه-آزاد
*First law of philosophy: for every philosopher there is an equal and opposite philosopher. Second law of philosophy: they are both wrong!*
:::

Neither of the two relations in the above examples is a total order, since, for example, for the two sets $\{a\}$ and $\{b\}$ neither is a subset of the other.

::: مثال
The set of natural numbers together with the usual less-than-or-equal relation is a totally ordered set.
:::

Partial orders and strict orders are closely related to each other. See the next theorem.

::: قضیه #preceqprec
Let $A$ be an arbitrary set and $R$ a relation in $A$. Then

$i$. if $R$ is a partial order, then $R\setminus \iota_A$ is a strict order.

$ii$. if $R$ is a strict order, then $R\cup\iota_A$ is a partial order.
:::

::: اثبات @preceqprec
$i$. Suppose $R$ is a partial order. Firstly, $R\setminus \iota_A$ is irreflexive. Let $a$ be an arbitrary member of $A$. Then $(a,a)\in\iota_A$, and so $(a,a)\notin R\setminus \iota_A$.

Secondly, $R\setminus \iota_A$ is transitive. Suppose $(a,b),(b,c)\in R\setminus \iota_A$. Hence $(a,b),(b,c)\in R$, and since $R$ is transitive, $(a,c)\in R$. We claim that $a\neq c$. Suppose, for a contradiction, that $a=c$; then we have $(a,b),(b,a)\in R$, and since $R$ is anti-symmetric we conclude that $a=b$. But $(a,b)\in R\setminus\iota_A$, and so $(a,b)\notin\iota_A$. Hence $a=b$ is a contradiction, and so our claim is true, that is, $a\neq c$. Consequently $(a,c)\in R\setminus\iota_A$.

$ii$. Suppose $R$ is a strict order. Firstly, $R\cup\iota_A$ is reflexive, since for every $a\in A$ we have $(a,a)\in\iota_A\subseteq R\cup\iota_A$.

Secondly, $R\cup\iota_A$ is anti-symmetric. Suppose $(a,b),(b,a)\in R\cup\iota_A$. If one of $(a,b)$ and $(b,a)$ is in $\iota_A$, it follows that $a=b$, and so nothing remains to be proved. So suppose $(a,b),(b,a)\in R$. Since $R$ is transitive, we have $(a,a)\in R$, which contradicts the irreflexivity of $R$.

Thirdly, $R\cup\iota_A$ is transitive. Suppose $(a,b),(b,c)\in R\cup\iota_A$. Since $R$ and $\iota_A$ are transitive, if $(a,b),(b,c)\in R$ then $(a,c)\in R\subseteq R\cup\iota_A$, and if $(a,b),(b,c)\in\iota_A$ then $(a,c)\in\iota_A\subseteq R\cup\iota_A$. Also, if $(a,b)\in\iota_A$ and $(b,c)\in R$ then $(a,c)=(b,c)\in R\subseteq R\cup\iota_A$, and if $(a,b)\in R$ and $(b,c)\in\iota_A$ then $(a,c)=(a,b)\in R\subseteq R\cup\iota_A$.
:::

::: حاشیه-آزاد
Give an example of a non-identity relation that is both anti-symmetric and symmetric.
:::

::: لم #st12
Let $A$ be an arbitrary set in $\mathcal{V}$ and $R$ an anti-symmetric and symmetric relation in $A$. Then $R\subseteq\iota_A$.
:::

::: اثبات @st12
Let $(a,b)$ be an arbitrary member of $R$. Since $R$ is symmetric, $(b,a)\in R$, and since it is anti-symmetric, $a=b$. Therefore $(a,b)=(a,a)\in\iota_A$. Hence $R\subseteq\iota_A$.
:::

::: قضیه #st13
Let $A$ be an arbitrary set in $\mathcal{V}$ and $R$ a relation in $A$ which is both a partial order and an equivalence. Then $R=\iota_A$.
:::

::: اثبات @st13
By the above lemma, since $R$ is symmetric and anti-symmetric, $R\subseteq\iota_A$. On the other hand, since $R$ is reflexive, we have $\iota_A\subseteq R$. Now by the axiom of extension we have $R=\iota_A$.
:::

Sometimes, when studying a relation, we wish to change the initial and terminal sets without making any change in the rule that specifies the relation. For this reason the following definition is very widely used.

::: حاشیه-آزاد
*A pupil asked his teacher: “What does $n!$ mean?” The teacher replied: “How can you not know? The factorial is the restriction of the function $\Gamma$ to the natural numbers!”*
:::

::: تعریف
Let $R$ be an arbitrary relation from $A$ to $B$ and let $C\subseteq A$. The new relation
$$\{(a,b):a\in C\wedge(a,b)\in R\}$$
is called the ⟦ix-177⟧⟦/⟧⟦ix-178⟧⟦/⟧ *induced* relation of $R$ on $C$ and is denoted by ⟦sym-43⟧⟦/⟧$R|_C$. In such a situation we say that we have ⟦ix-179⟧⟦/⟧⟦ix-180⟧⟦/⟧ *restricted* $R$ to $C$, and we call $R|_C$ the restriction of $R$ to $C$. We also call $R$ an ⟦ix-181⟧⟦/⟧⟦ix-182⟧⟦/⟧ *extension* of $R|_C$ to $A$.
:::

::: مثال
Let $R$ be the relation $\{(n,n^2):n\in\mathbb{N}\}$ in $\mathbb{N}$ and $\mathbb{E}$ the set of all even numbers. Then $R|_{\mathbb{E}}$ is $\{(2n,4n^2):n\in\mathbb{N}\}$.
:::

::: حاشیه-آزاد
What is the converse of the relation of being a brother?
:::

::: تعریف
Let $R$ be an arbitrary relation from $A$ to $B$. The new relation
$$\{(b,a):(a,b)\in R\}$$
is called the ⟦ix-183⟧⟦/⟧⟦ix-184⟧⟦/⟧ *converse* of $R$ and is denoted by ⟦sym-44⟧⟦/⟧$R^\nu$.
:::

::: حاشیه-آزاد
The symbol $\nu$ is the thirteenth letter of the Greek alphabet, read *nu* (or *new*), and it is different from the English letter $v$.
:::

Now that we have learnt about relations, we can turn to the algebra of relations. We introduce only one operation here. But since relations are themselves sets, the operations on sets can also be applied to them. For example, for two relations such as $R$ and $S$ we can compute $R\cup S$, $R\cap S$, $R\setminus S$ and $R\Delta S$.

::: حاشیه-آزاد
*If the parts of an object have a property, the object itself, which is made up of them, has the same property. Hence, since atoms cannot be seen with the naked eye and every human being is a collection of atoms, no human being can be seen with the naked eye!*
:::

::: تعریف
Let $A$, $B$ and $C$ be arbitrary sets in $\mathcal{V}$, $R$ a relation from $A$ to $B$, and $S$ a relation from $B$ to $C$. Then the new relation
$$\{(a,c):\exists b(aRb\wedge bSc)\}$$
is called the ⟦ix-185⟧⟦/⟧⟦ix-186⟧⟦/⟧ *composition* of $S$ and $R$ and is denoted by ⟦sym-45⟧⟦/⟧$S\circ R$.
:::

::: مثال
Let $A=\{1,2,3\}$, $B=\{ \square , \blacksquare , \circlearrowright \}$ and $C=\{x,y\}$. If
$$\begin{eqnarray*} &&R=\{(1, \blacksquare ),(1, \circlearrowright ),(3, \square )\},\\ &&S=\{( \blacksquare ,x),( \square ,y),( \blacksquare ,y), ( \circlearrowright ,y)\}\end{eqnarray*}$$
then
$$\begin{eqnarray*} &&S\circ R=\{(1,x),(1,y),(3,y)\},\\ &&R\circ S=\phi. \end{eqnarray*}$$
:::

Therefore $R\circ S$ and $S\circ R$ are not necessarily the same.

::: قضیه #st14
Let $R$ and $S$ be two arbitrary relations. Then

$i$. ${\mathcal{D}}(S\circ R)\subseteq{\mathcal{D}}(R)$;

$ii$. ${\mathcal{R}}(S\circ R)\subseteq{\mathcal{R}}(S)$;

$iii$. if ${\mathcal{R}}(R)\subseteq{\mathcal{D}}(S)$, then ${\mathcal{D}}(S\circ R)={\mathcal{D}}(R)$;

$iv$. if ${\mathcal{D}}(S)\subseteq{\mathcal{R}}(R)$, then ${\mathcal{R}}(S\circ R)={\mathcal{R}}(S)$.
:::

::: حاشیه-آزاد
For every relation such as $R$, is there a relation such as $S$ with $R\circ S=\iota$?
:::

::: اثبات @st14
$i$. Let $a$ be an arbitrary member of ${\mathcal{D}}(S\circ R)$. Then there is a member $c$ such that $(a,c)\in S\circ R$, and so, by the definition of composition, there is a $b$ such that $(a,b)\in R$ and $(b,c)\in S$. Therefore $a\in{\mathcal{D}}(R)$.

$ii$. Let $c$ be an arbitrary member of ${\mathcal{R}}(S\circ R)$. Then there is an $a$ such that $(a,c)\in S\circ R$, and so, by the definition of composition, there is a $b$ such that $(a,b)\in R$ and $(b,c)\in S$. Therefore $c\in{\mathcal{R}}(S)$.

$iii$. In view of the axiom of extension and $i$, it suffices to prove that ${\mathcal{D}}(R)\subseteq{\mathcal{D}}(S\circ R)$. So let $a$ be an arbitrary member of ${\mathcal{D}}(R)$. Then there is a $b$ such that $(a,b)\in R$. Now, since $b\in{\mathcal{R}}(R)\subseteq{\mathcal{D}}(S)$, we have $b\in{\mathcal{D}}(S)$, and so there is a $c$ such that $(b,c)\in S$. Consequently $(a,c)\in S\circ R$, and so $a\in{\mathcal{D}}(S\circ R)$.

$iv$. In view of the axiom of extension and $ii$, it suffices to prove that ${\mathcal{R}}(S)\subseteq{\mathcal{R}}(S\circ R)$. So let $c$ be an arbitrary member of ${\mathcal{R}}(S)$. Then there is a $b$ such that $(b,c)\in S$. Now, since $b\in{\mathcal{D}}(S)\subseteq{\mathcal{R}}(R)$, we have $b\in{\mathcal{R}}(R)$, and so there is an $a$ such that $(a,b)\in R$. Consequently $(a,c)\in S\circ R$, and so $c\in{\mathcal{R}}(S\circ R)$.
:::

::: قضیه #st15
The operation of composition of relations is associative. In other words, if $R$, $S$ and $T$ are three arbitrary relations, then
:::

$$(T\circ S)\circ R=T\circ(S\circ R).$$

::: اثبات @st15
Let $(a,d)$ be an arbitrary member of $(T\circ S)\circ R$. By the definition of composition, there is a $b$ such that $(a,b)\in R$ and $(b,d)\in T\circ S$, and so there is a $c$ such that $(b,c)\in S$ and $(c,d)\in T$. From $(a,b)\in R$ and $(b,c)\in S$ it follows, by the definition of composition, that $(a,c)\in S\circ R$, and since $(c,d)\in T$, we get $(a,d)\in T\circ(S\circ R)$. Therefore
$$(T\circ S)\circ R\subseteq T\circ(S\circ R).$$
In the same way one can prove that
$$T\circ(S\circ R)\subseteq(T\circ S)\circ R.$$
and so the axiom of extension yields the result.
:::

::: حاشیه-آزاد
*Of course, this depends on your definition of socks and shoes!*
:::

The following theorem is the grand finale of this section. If we do two things one after the other and want to undo them, how is this possible? For example, consider putting on socks and putting on shoes. First we put on our socks and then our shoes, but if we want to take them off, it is obvious that we must first take off the shoes and then the socks. The next theorem states exactly this in mathematical language.

::: قضیه #st16
Let $R$ and $S$ be two arbitrary relations. Then
:::

$$(S\circ R)^\nu=R^\nu\circ S^\nu.$$

::: اثبات @st16
Let $(c,a)$ be an arbitrary member of $(S\circ R)^\nu$. Then $(a,c)\in S\circ R$, and so, by the definition of composition, there is a $b$ such that $(a,b)\in R$ and $(b,c)\in S$. Hence $(b,a)\in R^\nu$ and $(c,b)\in S^\nu$. Consequently, by the definition of composition, we have $(c,a)\in R^\nu\circ S^\nu$. Therefore
$$(S\circ R)^\nu\subseteq R^\nu\circ S^\nu.$$
In the same way one can prove that
$$R^\nu\circ S^\nu\subseteq(S\circ R)^\nu.$$
and so the axiom of extension yields the result.
:::

## 4.3 Single-valued Relations



::: حاشیه-نقل‌قول
Pure mathematics: may it never be of any use to anyone.
گوینده: Henry John Stephen Smith
سال‌ها: 2 Nov 1826 – 9 Feb 1883
:::

We do not forget that everything in the previous section rested on the definition of [[ordered pair]] and [[Cartesian product|cartesian product]], and these two concepts were in turn founded on [[set|sets]]; so sets can be regarded as the cornerstone of mathematics. Among them, a special kind of relation, known as a function, plays the role of the building material of this eye-catching edifice, and with its help our mathematical building takes shape. We must confess that, until the concept of function was introduced, we ran into difficulties in giving our examples during the discussion, and each time we escaped them in one way or another. Presenting the concept of operations, whether operations on [[proposition|propositions]], operations on sets, or operations on numbers and relations, without pointing out that they are functions lacks charm and detracts from the beauty of their presentation. When we defined addition and multiplication of numbers, we took great pains not to call them the addition function and the multiplication function, and in introducing the [[immediate successor]] of a number it was hard to introduce this concept without mentioning functions. But now, by introducing the concept of function in this section, we shall be ready to give more beautiful examples during the discussion.

It very often happens that we want to assign to a particular object another particular object, that is, to *relate* the second object to the first. The appearance of the word *relate* in this sentence guides our intuition towards using the concept of relation to do this. But how can we do it, and what kind of relating is exactly what we have in mind?

If we want to relate the object $b$ to a particular object such as $a$, we can call the desired relation $R$ and set $aRb$. But we would like $b$ to be determined *as a consequence* as soon as $a$ is determined. For this purpose there *must not* be another member such as $(a,c)$ in $R$, since otherwise we could not decide whether $a$ is related to $b$ or to $c$. To make the discussion clearer, on the set of women consider, for example, the relation $R$ with the meaning that $aRb$ means *$a$ is the mother of $b$*. The person $a$ may have several daughters, and so knowing $a$ will never yield a unique $b$. But if, on the same set of women, $S$ has, for example, the meaning that $aSb$ means *$a$ is the daughter of $b$*, then once $a$ is known, her mother is certainly determined and unique. In this section we are interested in relations such as $S$. See the following definition.

::: تعریف
Let $A$ and $B$ be two arbitrary sets in $\mathcal{V}$ and $R$ a relation from $A$ to $B$. We say that $R$ is a ⟦ix-187⟧⟦/⟧ *function* if for every $a\in A$ there exists at most one $b\in B$ such that $aRb$.
:::

::: حاشیه-آزاد
For every real number such as $x$, we define the value $f(x)$ to be the third digit after the decimal point of the number $x$. Is $f$, with this definition, a function?
:::

From now on we adopt the convention of denoting functions by the letters $f$, $g$ and the like, the initial set by $X$ (and the like) and the terminal set by $Y$ (and the like). So we denote variables of the initial set by $x$ (and the like) and variables of the terminal set by $y$ (and the like). When $f:X\to Y$ is a function and $(x,y)\in f$, we may write ⟦sym-46⟧⟦/⟧$y=f(x)$. Since there is only one $y$ with this property, this way of writing is justified.

::: قضیه #st17
Let $f$ and $g$ be arbitrary functions. Then $g\circ f$ is also a function, and we have
$$(g\circ f)(x)=g(f(x)),$$
for every $x\in{\mathcal{D}}(g\circ f)$.
:::

::: اثبات @st17
Suppose $(x,z_1),(x,z_2)\in g\circ f$. Then, by the definition of composition, there exist $y_1$ and $y_2$ such that $(x,y_1),(x,y_2)\in f$ and $(y_1,z_1),(y_2,z_2)\in g$. Since $f$ is a function, we have $y_1=y_2$, and so $(y_1,z_1),(y_1,z_2)\in g$. But $g$ is also a function, and so $z_1=z_2$. Hence $g\circ f$ is a function.

To prove the next part, let $z=(g\circ f)(x)$. Then $(x,z)\in g\circ f$, and so, by the definition of composition, there is a $y$ such that $(x,y)\in f$ and $(y,z)\in g$. Now, since $f$ and $g$ are functions, we have
$$(g\circ f)(x)=z=g(y)=g(f(x)).$$
:::

Is the [[union]] of two functions necessarily a function too? See the following example.

::: حاشیه-آزاد
Let $f$ and $g$ be two functions. Is $f\times g$ necessarily a function? What about $f\Delta g$?
:::

::: مثال
Let $A=\{1,2,3\}$ and
$$\begin{eqnarray*} &&f=\{(1,2),(2,3),(3,3)\},\\&&g=\{(1,1),(2,2),(3,3)\}.\end{eqnarray*}$$
Then we have
$$f\cup g=\{(1,1),(1,2),(2,2),(2,3),(3,3)\},$$
which is clearly not a function.
:::

As for [[intersection]], however, we have the following theorem.

::: قضیه #st18
Let $f$ be a function and $R$ an arbitrary relation. Then $f\cap R$ is a function.
:::

::: اثبات @st18
Suppose $(x,y_1),(x,y_2)\in f\cap R$. Then $(x,y_1),(x,y_2)\in f$, and since $f$ is a function, we have $y_1=y_2$.
:::

The question that arises is whether the converse of a function is necessarily a function too.

::: مثال
Let $f$ be the function defined on $\mathbb{N}$ by $f(n)=(n-3)^2$. Then
$$f^\nu=\{((n-3)^2,n):n\in\mathbb{N}\}$$
is not a function, since, for example, $(1,2),(1,4)\in f^\nu$.
:::

::: حاشیه-آزاد
When $f$ is a function, each $x$ in the domain uniquely determines a $y$ in the range which satisfies $y=f(x)$. This expression is called the *defining rule* of $f$, and $f$ is often specified by its rule and its domain.
:::

::: حاشیه-آزاد
Is there a one-to-one correspondence between $\mathbb{N}$ and $\mathbb{Z}$? What about between $\mathbb{Q}$ and $\mathbb{R}$?
:::

::: تعریف
A function $f:X\to Y$ is called ⟦ix-188⟧⟦/⟧ *one-to-one* if its converse is also a function. Every one-to-one and onto function is called ⟦ix-189⟧⟦/⟧⟦ix-190⟧⟦/⟧ *invertible*. In such a case we call $f^\nu$ the ⟦ix-191⟧⟦/⟧ *inverse* of $f$ and denote it by ⟦sym-47⟧⟦/⟧$f^{-1}$. Every one-to-one function on $X$ onto $Y$ is called a ⟦ix-192⟧⟦/⟧ *one-to-one correspondence* between $X$ and $Y$.
:::

::: تعریف
Let $f:X\to Y$ be a function. We call $f$ ⟦ix-193⟧⟦/⟧ *right invertible* if there exists a function $g:Y\to X$ such that $f\circ g=\iota_Y$. Also, we call $f$ ⟦ix-194⟧⟦/⟧ *left invertible* if there exists a function $g:Y\to X$ such that $g\circ f=\iota_{{\mathcal{D}}(f)}$.
:::

The following theorem gives a good ⟦ix-195⟧⟦/⟧ *characterization* of left and right invertibility of a function, but for the time being we cannot prove half of its second statement. Presenting this statement here provides a suitable introduction to the *axiom of choice*, which we shall deal with in later chapters.

::: حاشیه-آزاد
The term characterization of a concept means giving a necessary and sufficient condition for it, stated in the simplest possible form, or at least in a simple form. This necessary and sufficient condition must be easier to state than the definition itself; otherwise one could say that the necessary and sufficient condition for $p$ is $p$. Although this proposition is true, it is of no use whatsoever.
:::

::: حاشیه-آزاد
Let $X$ and $Y$ each have $n$ members and let $f$ be a function on $X$ into $Y$. Prove that $f$ is one-to-one if and only if it is onto.
:::

::: قضیه #onto
Let $f:X\to Y$ be a function. Then

$i$. $f$ is left invertible if and only if it is one-to-one;

$ii$. $f$ is right invertible if and only if it is onto.
:::

::: حاشیه-آزاد
Note that we could have stated this proposition in the form “*$f$ is one-to-one if and only if it is left invertible*”, but then it would be one-to-oneness that was being characterised, and that would not be a suitable characterization either, since one might think that checking one-to-oneness is far simpler than finding a left inverse.
:::

::: حاشیه-آزاد
Let $f$ be an invertible function from $X$ to $Y$. Is it right to say that $f\circ f^{-1}$ and $f^{-1}\circ f$ are equal?
:::

::: اثبات @onto
$i$. Suppose $f$ is left invertible. Then there exists a function $g:Y\to X$ such that $g\circ f=\iota_{{\mathcal{D}}(f)}$. Now suppose $f(x_1)=f(x_2)$. Since $g$ is a function, we have
$$\begin{eqnarray*} x_1&=&\iota_{{\mathcal{D}}(f)}(x_1)\\&=&(g\circ f)(x_1)\\ &=&g(f(x_1))\\&=&g(f(x_2))\\&=&(g\circ f)(x_2)\\&=&\iota_{{\mathcal{D}}(f)}(x_2)\\&=&x_2.\end{eqnarray*}$$
Hence $f$ is one-to-one.

Conversely, suppose $f$ is one-to-one. Then for every $y\in {\mathcal{R}}(f)=f(X)$, by the definition of $f(X)$, there exists a member of $X$, say $x_y$, such that $y=f(x_y)$, and since $f$ is one-to-one this $x_y$ is unique. Now we define $g:f(X)\subseteq Y\to X$ by $g(y)=x_y$. Since $x_y$ is uniquely determined by $y$, $g$ is a function, and moreover for every $x\in{\mathcal{D}}(f)$ we have $x=x_{f(x)}$, and so
$$(g\circ f)(x)=g(f(x))=x_{f(x)}=x=\iota_{{\mathcal{D}}(f)}(x).$$
Hence $g\circ f=\iota_{{\mathcal{D}}(f)}$.

$ii$. Suppose $f$ is right invertible. Then there exists a function $g:Y\to X$ such that $f\circ g=\iota_Y$. So for arbitrary $y$ in $Y$ we have $y=(f\circ g)(y)=f(g(y))$. Hence, setting $x=g(y)$, we have $f(x)=y$, and consequently $f$ is onto.
:::

::: حاشیه-آزاد
The notation $x_y$ shows the dependence of $x$ on $y$. Since the quantifier $\exists x$ comes after the quantifier $\forall y$, $x$ may be chosen depending on $y$.
:::

::: حاشیه-آزاد
You may see in some books the phrase “*we define the **function** $g$ as follows and show that $g$ is a **function***”. This way of writing is plainly wrong, because if we know that the function $g$ has been defined, what need is there to prove that it is a function? The correct phrase is “*we define the **relation** $g$ as follows and show that $g$ is a **function***”. Nevertheless, in more advanced books, in order to correct this common error, they write “*we define the **function** $g$ as follows and show that it is **well-defined***”.
:::

::: حاشیه-آزاد
As we pointed out before the theorem, we shall prove the converse part of $ii$ later, in the chapter on the axiom of choice.
:::

::: تعریف
Let $f:X\to Y$ be a function, $Z\subseteq X$ and $W\subseteq Y$. The ⟦ix-196⟧⟦/⟧ *image* of $Z$ under $f$, denoted ⟦sym-48⟧⟦/⟧$f(Z)$, is
$$\{f(z):z\in{\mathcal{D}}(f)\cap Z\}$$
and the ⟦ix-197⟧⟦/⟧ *inverse image* of $W$ under $f$, denoted ⟦sym-49⟧⟦/⟧$f^{-1}(W)$, is
$$\{x\in X:f(x)\in W\}$$
by definition.
:::

::: حاشیه-آزاد
Note that for a member such as $y$ of the range of $f$, we are allowed to write $f^{-1}(y)$ only when we know that $f$ is one-to-one, whereas the notation $f^{-1}(W)$ makes sense even if $f$ is not one-to-one.
:::

In view of this definition, it is obvious that $x\in f^{-1}(W)$ if and only if $f(x)\in W$.

::: مثال
Let $X=~\mathbb{N}$, $Y=\{0,1,2,3,4,5,6,7,8,9\}$, and let $f$ be defined by
$$f(n)=\mbox{the units digit of }n$$
Then, taking $Z=~\mathbb{E}$, the set of even numbers, and $W=\{0\}$, we have
$$f(Z)=\{f(2n):n\in\mathbb{N}\}=\{0,2,4,6,8\}$$
and
$$f^{-1}(W)=\{n\in\mathbb{N}:f(n)=0\}=\{n:n\mbox{ is a multiple of 10}\}.$$
:::

The question that arises is whether $f(f^{-1}(W))=W$, and whether $f^{-1}(f(Z))=Z$. As an exercise, think about these two questions.

## 4.4 Families



::: حاشیه-آزاد
Does the family of all [[set|sets]] exist?
:::

Suppose we want to name 1000 objects, say 1000 sets, and use them in our discussion. If we use letters for naming in the usual way, several basic problems arise. First, how can we find 1000 letters for the naming? Second, every time we want to mention them we have to repeat those 1000 letters. And third, if we have chosen the letters at random, we have no order in writing their names. We might put these 1000 objects in a set such as $A$ and refer to them each time as members of the set $A$. But in a set order does not matter. Moreover, two of the objects under discussion may be equal, whereas the members of a set must all be different.

This problem does not end with this *finite* case. Sometimes we deal with *infinitely* many objects. What should we do in this situation?

::: حاشیه-آزاد
Although we have not yet given a definition of infinity, we have an intuitive grasp of the vastness of this concept, and so we can guess how much more intricate the problem will become.
:::

::: حاشیه-آزاد
Can you determine explicitly the value of the polynomial $(x-a)$ times $(x-b)$ times $(x-c)$ times $\ldots$ times $(x-z)$?
:::

The method that is common in mathematics, and is also very efficient, is the use of an *index*. For example, for 1000 sets we write $A_1$, $A_2$, $\ldots$, $A_{1000}$. The symbol $\ldots$ here indicates that these names continue in the same manner, and so we can use this naming each time to mention these 1000 sets. For example, we write ⟦sym-51⟧⟦/⟧$\bigcup_{i=1}^{1000} A_i$. But we must make this concept precise, and we cannot define an index by means of a simple example of 1000 sets. What comes to our aid here is the [[function]].

::: تعریف
Let $\Gamma$ be a set and $f:\Gamma\to{\mathcal{V}}$ a function. The set $\{f(\gamma):\gamma\in\Gamma\}$ is called a ⟦ix-198⟧⟦/⟧ *family* or ⟦ix-199⟧⟦/⟧ *collection* of objects of $\mathcal{V}$. Sometimes we write $f_\gamma$ instead of $f(\gamma)$ and denote this family by ⟦sym-50⟧⟦/⟧$\{f_\gamma\}_{\gamma\in\Gamma}$. In this case we call $\gamma$ an ⟦ix-200⟧⟦/⟧ *index*, the set $\Gamma$ the ⟦ix-201⟧⟦/⟧ *index set*, and $f_\gamma$ a member of the family $\{f_\gamma\}_{\gamma\in\Gamma}$. In the special case $\Gamma=~\mathbb{N}$, this family is called a ⟦ix-202⟧⟦/⟧ *sequence*.
:::

::: حاشیه-آزاد
The third letter of the Greek alphabet is read *gamma*, and its lower-case form is $\gamma$.
:::

If $\Gamma$ is an [[ordered set]], then the family $\{f_\gamma\}_{\gamma\in\Gamma}$ *inherits* an order from $\Gamma$, in the sense that we can regard the members of the family as having the same order as the indices. For example, in the sequence $\{a_n\}_{n\in\mathbb{N}}$ the order of the terms of the sequence comes from the order of the [[natural numbers]], and when we say, for example, the fifth term, we mean $a_5$, whereas in the set $\{a_n:n\in\mathbb{N}\}$ the fifth term has no meaning, since order is meaningless for the members of a set. Also, a family may contain a repeated member. For example, in the sequence $\{a_n\}_{n\in\mathbb{N}}$ with the rule $a_n=(-1)^n$ many repeated terms occur, and this family is very different from the set $\{a_n:n\in\mathbb{N}\}=\{-1,1\}$.

Since the notation for a set and for a family is the same, to avoid ambiguity in writing we mention the word *set* or *family*, but sometimes we do not write the index set. For example, we say the set $\{a_n:n\in\mathbb{N}\}$ or the family $\{a_n\}$.

::: حاشیه-آزاد
Let $A_n$ be the set of all real numbers greater than $-\frac1n$ and less than $1+\frac1n$. Determine the sets $\bigcup_{n\in\mathbb{N}}A_n$ and $\bigcap_{n\in\mathbb{N}}A_n$.
:::

Now that we are acquainted with the concept of family, we can denote the [[union]] and [[intersection]] of a number of sets in a better way. Let $\{A_\gamma\}_{\gamma\in\Gamma}$ be an arbitrary family of sets. We can denote the union of this family by $\bigcup_{\gamma\in\Gamma}A_\gamma$. We also denote the intersection of this family by $\bigcap_{\gamma\in\Gamma}A_\gamma$.

::: حاشیه-آزاد
This means that both $\Gamma$ and the $A_\gamma$ are arbitrary.
:::

::: مثال
Consider the sequence $\{A_n\}$ defined by $A_n=\{1,\ldots,n\}$. We have
$$\bigcup_{n\in\mathbb{N}}A_n=\mathbb{N}.$$
For, firstly, it is obvious that the $A_n$ are all [[subset|subsets]] of $\mathbb{N}$, and so $\bigcup_{n\in\mathbb{N}}A_n\subseteq~\mathbb{N}$; and secondly, for every natural number $m$ we have $m\in A_m\subseteq \bigcup_{n\in\mathbb{N}}A_n$. Therefore, by the [[axiom of extension]], the above equality holds.

We also have
$$\bigcap_{n\in\mathbb{N}}A_n=\{1\}.$$
For, firstly, it is obvious that the $A_n$ all contain 1, and so $\{1\}\subseteq\bigcap_{n\in\mathbb{N}}A_n$; and secondly, for every natural number $n>1$ we have $n\notin A_1$, and consequently $n\notin\bigcap_{n\in\mathbb{N}}A_n$. Therefore the equality holds.
:::

## 4.5 Partitions and Zero–One Matrices



::: حاشیه-نقل‌قول
It is not certain that everything is uncertain.
گوینده: Blaise Pascal
سال‌ها: 19 June 1623 – 19 Aug 1662
:::

In this section we shall study the connection of [[equivalence relation|equivalence relations]] with partitions and with zero–one matrices. Why do we define equivalence relations in mathematics at all? Sometimes, in a particular topic, we would like to *regard* certain objects *as one and the same*. When two objects under discussion really are one and the same, then without any ambiguity solving a problem for one of them yields the solution of the same problem for the other. For example, if we face a problem about the number 4, once we have proved it we do not prove it again for $2+2$, because we really have accepted that $2+2$ is the same as 4. Now suppose that, say, in geometry we want to prove a statement about triangles in the plane. If we have proved this statement for a triangle such as $ABC$, we no longer try to prove it for the triangles similar to it, because we have accepted that in the context under discussion similar triangles are regarded as the same. Likewise, in number theory, for example, when divisibility by a number such as 7 is under discussion, 10 and 3 are regarded as the same from our point of view, since the remainders of 10 and 3 on division by 7 are the same.

How can we express this regarding-as-the-same in a precise way? Suppose we denote this regarding-as-the-same by the symbol $\simeq$ and let $A$ be the [[set]] of the objects we have in mind. Then it is obvious that $\simeq$ must have the properties of equality; that is, it must be [[reflexive]], [[symmetric]] and [[transitive]]. So the best tool for regarding things as the same is an equivalence relation. We put the objects that are regarded as the same into one set and work with that set.

::: حاشیه-نقل‌قول
Nothing is more important than to see the sources of invention which are, in my opinion, more interesting than the inventions themselves.
گوینده: Gottfried Wilhelm von Leibniz
سال‌ها: 1 July 1646 – 14 Nov 1716
:::

To make the matter clear, let us give an example. Suppose we want to make uniforms for the members of a sports team $A$. What matters to us in this problem is the size of the people, and if two people are the same size, they are the same from our point of view. So we may say that person $a$ is the same as person $b$ whenever the two of them have the same size. Then we can put people of the same size together in *groups*, take just one person from each group as a *representative*, and make uniforms for the representatives. Obviously, in this way our problem is solved for all the members of the set $A$.

::: تعریف
Let $A$ be an arbitrary set and $\simeq$ an equivalence relation on $A$. For an element $a\in A$, the set
$$\{b\in A: a\simeq b\}$$
is called the ⟦ix-203⟧⟦/⟧⟦ix-204⟧⟦/⟧ *equivalence class* or *equivalence group of $a$ under the equivalence relation* $\simeq$, and is denoted by ⟦sym-52⟧⟦/⟧$[a]_\simeq$ or briefly by $[a]$. Each member of $[a]$ is called a ⟦ix-205⟧⟦/⟧⟦ix-206⟧⟦/⟧ *representative* of the equivalence class $[a]$. The set of all equivalence classes under $\simeq$ is called the ⟦ix-207⟧⟦/⟧ *quotient set* of $A$ by $\simeq$ and is denoted by ⟦sym-53⟧⟦/⟧$A/\simeq$ or $A\over\simeq$.
:::

::: مثال #equiv7equiv
Let $\equiv_7$ be the equivalence relation of @equiv7. Then we have
$$\begin{eqnarray*}&& [1]_{\equiv_7}=\{1,8,15,22,\ldots\}=\{7k+1:k\in\mathbb{W}\}\\ && [2]_{\equiv_7}=\{2,9,16,23,\ldots\}=\{7k+2:k\in\mathbb{W}\}\\ && [3]_{\equiv_7}=\{3,10,17,24,\ldots\}=\{7k+3:k\in\mathbb{W}\}\\ && [4]_{\equiv_7}=\{4,11,18,25,\ldots\}=\{7k+4:k\in\mathbb{W}\}\\ && [5]_{\equiv_7}=\{5,12,19,26,\ldots\}=\{7k+5:k\in\mathbb{W}\}\\ && [6]_{\equiv_7}=\{6,13,20,27,\ldots\}=\{7k+6:k\in\mathbb{W}\}\\ && [7]_{\equiv_7}=\{7,14,21,28,\ldots\}=\{7k+7:k\in\mathbb{W}\}.\end{eqnarray*}$$
For instance, we can say that 1, 8, 15 and 22 are all representatives of $[1]_{\equiv_7}$.
:::

::: حاشیه-آزاد
In other words, every member of an equivalence class is a representative of that group.
:::

::: لم #st19
Let $A$ be an arbitrary set and $\simeq$ an equivalence relation on $A$. Then for every $a,b\in A$ we have $a\in[b]$ if and only if $[a]=[b]$.
:::

::: اثبات @st19
Suppose $a\in[b]$ and let $c$ be an arbitrary member of $[a]$. So $b\simeq a$ and $a\simeq c$. By the transitivity of $\simeq$ we conclude that $b\simeq c$, and hence $c\in[b]$. So
$$[a]\subseteq[b].$$
We also have
$$[b]\subseteq[a].$$
and hence the [[axiom of extension]] gives $[a]=[b]$.

Conversely, suppose $[a]=[b]$. Since $\simeq$ is reflexive, $a\simeq a$, and hence $a\in[a]=[b]$.
:::

::: لم #disjoint
Let $A$ be an arbitrary set and $\simeq$ an equivalence relation on $A$. Then any two equivalence classes are either disjoint or equal.
:::

::: حاشیه-آزاد
Two sets $A$ and $B$ are called ⟦ix-325⟧⟦/⟧ *distinct* if $A\neq B$, and they are called ⟦ix-326⟧⟦/⟧ *disjoint* if $A\cap B=\phi$.
:::

::: اثبات @disjoint
Let $[a]$ and $[b]$ be two arbitrary equivalence classes with $[a]\cap [b]\neq\phi$. So there is a $c$ such that $c\in[a]\cap[b]$. Hence, by the lemma above, we have $[a]=[c]=[b]$.
:::

::: حاشیه-آزاد
In fact we are using the equivalence of $p\vdash(q\vee r)$ with $(p\wedge\sim q)\vdash r$.
:::

In @equiv7equiv we saw that by means of the equivalence relation $\equiv_7$ the set $\mathbb{N}$ can be written as a [[union]] of 7 sets which are non-empty and pairwise have empty [[intersection]]. These sets are exactly the equivalence classes.

::: حاشیه-آزاد
How many partitions does an $n$-element set have?
:::

::: تعریف
Let $A$ be an arbitrary set and let the [[family]] ⟦sym-54⟧⟦/⟧${\mathcal{M}}=\{A_\gamma\}_{\gamma\in\Gamma}$ be a family of [[subset|subsets]] of $A$ such that

$i$. the $A_\gamma$ are all non-empty;

$ii$. the $A_\gamma$ are pairwise disjoint, in other words, for all distinct $\gamma$ and $\gamma'$ in $\Gamma$ we have $A_\gamma\cap A_{\gamma'}=\phi$;

$iii$. $\bigcup_{\gamma\in\Gamma}A_\gamma=A$.

Then the family ${\mathcal{M}}$ is called a ⟦ix-208⟧⟦/⟧ *partition* of $A$.
:::

::: مثال
Let us return to @equiv7equiv. Let
$$\Gamma=\{1,2,3,4,5,6,7\}.$$
Then the family ${\mathcal{M}}=\{A_\gamma\}_{\gamma\in\Gamma}$, where
$$A_\gamma=[\gamma]_{\equiv_7},\hspace{1cm}\gamma=1,2,3,4,5,6,7$$
is a partition of $\mathbb{N}$.
:::

This is no accident. In fact the equivalence classes of $\simeq$ on $A$ always partition the set $A$. See the following interesting theorem.

::: قضیه #st20
Let $A$ be an arbitrary set and $\simeq$ an equivalence relation on $A$. Then $A\over\simeq$ is a partition of $A$.
:::

::: حاشیه-آزاد
*The people of the world can be partitioned into two classes: the first class consists of those who belong to one of these two classes, and the second class consists of those who do not belong to one of these two classes.*
:::

::: اثبات @st20
Let ${\mathcal{M}}={A\over\simeq}$. We prove the three conditions of the definition of a partition.

$i$. Every equivalence class is non-empty. For let $a$ be an arbitrary member of $A$. Then, since $\simeq$ is reflexive, we have $a\simeq a$, and hence $a\in[a]$. So $[a]$ is non-empty.

$ii$. The equivalence classes are pairwise disjoint. Let $[a]$ and $[b]$ be two distinct equivalence classes. By @disjoint we have $[a]\cap [b]=\phi$.

$iii$. The union of the equivalence classes equals $A$. First, by the definition of an equivalence class, for every $[a]\in{\mathcal{M}}$ we have $[a]\subseteq A$, and hence $\bigcup_{a\in A}[a]\subseteq A$. Secondly, for an arbitrary member $b$ of $A$, since
$$b\in[b]\subseteq \bigcup_{a\in A}[a]$$
we have $b\in\bigcup_{a\in A}[a]$, and hence $A\subseteq\bigcup_{a\in A}[a]$. The axiom of extension gives $A=\bigcup_{a\in A}[a]$.
:::

The partition obtained from $\simeq$, that is $A\over\simeq$, is also denoted by ${\mathcal{M}}_\simeq$. The question that arises is whether, from a partition of $A$, one can also define an equivalence relation on $A$. Of course, we expect the equivalence relation defined on $A$ to have some connection with the given partition, and the best connection would be for the equivalence relation to be such that its equivalence classes are exactly the given partition. Fortunately this can be done.

How should we do it? In other words, for a given partition $\mathcal{M}$, how should we define the equivalence relation $\simeq$ so that the objects we want to regard as the same are exactly the objects that lie in one of the sets of the partition?

::: لم #st21
Let $A$ be an arbitrary set and $\mathcal{M}$ a partition of it. We define the relation $\simeq$ on $A$ by
$$a\simeq b\Longleftrightarrow \exists M(M\in{\mathcal{M}}\wedge a,b\in M)$$
Then $\simeq$ is an equivalence relation on $A$.
:::

::: حاشیه-آزاد
*What is the equivalence relation corresponding to the partition in the margin of the previous page?*
:::

::: اثبات @st21
We prove the three conditions of the definition of an equivalence relation for $\simeq$.

$i$. $\simeq$ is reflexive. Let $a$ be an arbitrary member of $A$. Since $\bigcup_{M\in{\mathcal{M}}}M=A$, there is an $M$ in $\mathcal{M}$ such that $a\in M$. Hence $a\simeq a$.

$ii$. $\simeq$ is symmetric. Suppose $a\simeq b$. Therefore there is an $M$ in $\mathcal{M}$ such that $a,b\in M$, and hence $b,a\in M$. So $b\simeq a$.

$iii$. $\simeq$ is transitive. Suppose $a\simeq b$ and $b\simeq c$. Then there exist $M_1$ and $M_2$ in $\mathcal{M}$ such that $a,b\in M_1$ and $b,c\in M_2$. So $b\in M_1\cap M_2$, and since the members of a partition are pairwise disjoint, $M_1=M_2$. Therefore $a,c\in M_1=M_2$, and hence $a\simeq c$.
:::

We denote this relation obtained from the given partition $\mathcal{M}$ by $\simeq_{\mathcal{M}}$. Something still remains. We must show that the set of equivalence classes of $\simeq_{\mathcal{M}}$ is exactly $\mathcal{M}$; in other words,

::: قضیه #st22
Let $A$ be an arbitrary set, $\mathcal{M}$ a partition of it and $\simeq$ the equivalence relation $\simeq_{\mathcal{M}}$ obtained from $\mathcal{M}$. Then
:::

$${A\over\simeq}={\mathcal{M}}.$$

::: حاشیه-آزاد
In Persian the sign ⟦sym-55⟧⟦/⟧$\dagger$ is read *salib* or *chalipa* (cross), although its English name, dagger, means a short knife or poniard.
:::

::: اثبات @st22
First let $[a]$ be an arbitrary member of $A\over\simeq$. Since $\mathcal{M}$ is a partition of $A$, we have $A=\bigcup_{M\in{\mathcal{M}}}M$, and hence there is an $M$ in $\mathcal{M}$ such that $a\in M$. We claim that $[a]=M$.

Let $b$ be an arbitrary member of $[a]$. So $b\simeq a$, and hence there is an $M'\in{\mathcal{M}}$ such that $a,b\in M'$. But $a\in M\cap M'$ implies that $M\cap M'\neq \phi$, and hence $M=M'$. So $b\in M'=M$. Consequently
$$[a]\subseteq M\hspace{2cm}(*)$$
Conversely, if $m$ is an arbitrary member of $M$, then since $a,m\in M$ we have $a\simeq m$, and hence $m\in [a]$. Therefore
$$M\subseteq[a]\hspace{2cm}(**)$$
Now by $(*)$, $(**)$ and the axiom of extension we have $[a]=M$. This shows that $[a]\in{\mathcal{M}}$, and hence
$${A\over\simeq}\subseteq{\mathcal{M}}\hspace{2cm}(\dagger)$$
Now let $M$ be an arbitrary member of $\mathcal{M}$. Since the members of $\mathcal{M}$ are non-empty, there is a member $a$ in $M$. We claim that $M=[a]$.

Let $m$ be an arbitrary member of $M$. Since $a,m\in M$, we have $a\simeq m$, and hence $m\in[a]$. Therefore
$$M\subseteq[a]\hspace{2cm}(*')$$
Conversely, if $b$ is an arbitrary member of $[a]$, then we have $b\simeq a$, and hence there exists a member $M'$ of $\mathcal{M}$ such that $a,b\in M'$. Since $a\in M\cap M'$, we have $M\cap M'\neq \phi$, and hence $M=M'$. So $b\in M'=M$. Consequently
$$[a]\subseteq M\hspace{2cm}(**')$$
Now by $(*')$, $(**')$ and the axiom of extension we have $M=[a]$. This shows that $M\in{A\over\simeq}$, and hence
$${\mathcal{M}}\subseteq{A\over\simeq}\hspace{2cm}(\ddagger) $$
Now by $(\dagger)$, $(\ddagger)$ and the axiom of extension the claim follows.
:::

::: قضیه #st23
Let $A$ be an arbitrary set. Then there is a [[one-to-one]] correspondence between the equivalence relations on $A$ and the partitions of $A$.
:::

::: حاشیه-آزاد
On $\mathbb{R}$ we define the relation $\simeq$ as follows: $x\simeq~y$ if and only if $x-y$ is an integer. Determine the equivalence classes under this relation.
:::

::: اثبات @st23
Let ⟦sym-56⟧⟦/⟧$\mathfrak{R}$ be the set of all equivalence relations on $A$ and let $\mathfrak{M}$ be the set of all partitions of $A$. For the [[function]] $\varphi:~\mathfrak{R}~\to~\mathfrak{M}$ we take the rule
$$\varphi(\simeq)={A\over\simeq}$$
as its definition.

First, $\varphi$ is well-defined. Let $\simeq$ and $\simeq'$ be arbitrary members of $\mathfrak{R}$ with $\simeq~=~\simeq'$. Then for every $a\in A$ we have $[a]_\simeq=[a]_{\simeq'}$, and hence ${A\over\simeq}={A\over{\simeq'}}$.

Secondly, it is obvious that $\varphi$ is defined *on* $\mathfrak{R}$.

Thirdly, $\varphi$ is one-to-one. Suppose $\varphi(\simeq)=\varphi(\simeq')$. Then, by the theorem above, putting ${\mathcal{M}}=\varphi(\simeq)$ and ${\mathcal{M}}'=\varphi(\simeq')$, we have
$$\simeq~=~\simeq_{\mathcal{M}}~=~\simeq_{{\mathcal{M}}'}~=~\simeq'.$$
Fourthly, $\varphi$ is onto. Let $\mathcal{M}$ be an arbitrary member of $\mathfrak{M}$. Put $\simeq~=~\simeq_{\mathcal{M}}$. Then by the theorem above we have $\varphi(\simeq)={A\over\simeq}={\mathcal{M}}$.
:::

::: حاشیه-آزاد
Read it as *black-letter R*. This letter belongs to the German Gothic alphabet and corresponds to the letter R. Note the difference between R, ${\mathcal{R}}$ and $\mathfrak{R}$.
:::

::: حاشیه-آزاد
Read it as *black-letter M*. This letter, too, belongs to the Gothic alphabet and corresponds to the letter M. Note the difference between M, ${\mathcal{M}}$ and $\mathfrak{M}$.
:::

From now on we assume that $X$ is the finite set $\{x_1,\ldots,x_n\}$. An important problem in this case is finding the number of partitions of $X$, or equivalently finding the number of equivalence relations on $X$, which has given rise to very interesting areas of research. To answer a question, different ways of stating the question can be helpful. If a problem about a particular concept is at hand, then characterising that concept in other terms can help us understand the concept better, and hence understand the problem better, since a better understanding of a question leads to its answer. Here we want to link relations with a new concept, namely zero–one matrices. From now on we denote the set
$$\{1,\ldots,n\}$$
by $\mathbb{N}_n$.

::: حاشیه-آزاد
How many square matrices ⟦sym-57⟧⟦/⟧$A=[a_{ij}]_{n\times n}$ with entries zero and one are there such that $a_{ii}=1$ for every $1\leq i\leq n$?
:::

::: تعریف
Every function $a:\mathbb{N}_n\times\mathbb{N}_m\to~\mathbb{W}$ is called a ⟦ix-209⟧⟦/⟧ *matrix*. For $1\leq i\leq n$ and $1\leq j\leq m$ we write $a_{ij}$ instead of $a(i,j)$ and call it the $(i,j)$-th ⟦ix-210⟧⟦/⟧⟦ix-211⟧⟦/⟧ *entry* of the matrix. We then call the matrix $A$ and denote it by $A=[a_{ij}]_{n\times m}$. When the range of the function $a$ is a subset of $\{0,1\}$, the matrix $A=[a_{ij}]_{n\times m}$ is called a ⟦ix-212⟧⟦/⟧ *zero–one matrix* or a ⟦ix-213⟧⟦/⟧ *binary matrix*. In the case $n=m$ the matrix is called ⟦ix-214⟧⟦/⟧ *square*.
:::

::: حاشیه-آزاد
In general the terminal set of the function $a$ can be any set at all, but in this discussion we need matrices of this kind, so these matrices could be called *arithmetic matrices*.
:::

::: حاشیه-آزاد
Obviously this notation must not be confused with the notation $[a]_\simeq$ for equivalence classes.
:::

Every square zero–one matrix can be regarded as a relation on the set $X=\{1,2,\ldots,n\}$. Indeed, if $A=[a_{ij}]_{n\times n}$ is a square matrix, then the relation $R$ defined by $x_iR x_j$ if and only if $a_{ij}=1$ is a relation on $X$. On the other hand, every relation on $X$ can be regarded as a zero–one matrix. It is enough to define $a_{ij}=1$ if and only if $x_i R x_j$. For this reason we identify the relation $R$ with the zero–one matrix $A$ and denote both by the letter $R$.

::: تعریف
Let $A=[a_{ij}]_{n\times m}$ and $B=[b_{k\ell}]_{p\times q}$ be two arbitrary matrices. If $n=p$ and $m=q$, then the ⟦ix-215⟧⟦/⟧ *sum* of these two matrices, denoted by $A+B$, is defined to be the matrix $C=[c_{ij}]_{n\times m}$ with entries $c_{ij}=a_{ij}+b_{ij}$. Also, if $m=p$, then the ⟦ix-216⟧⟦/⟧ *product* of these two matrices, denoted by $A\cdot B$, is defined to be the matrix $C=[c_{ij}]_{n\times q}$ with entries $c_{ij}=a_{i1}b_{1j}+\ldots+a_{im}b_{mj}$.
:::

On zero–one matrices one can also define another addition and multiplication. For this purpose we need a new addition and multiplication on $\{0,1\}$.

::: حاشیه-آزاد
Which of the properties of ordinary addition does logical addition have?
:::

::: تعریف
The ⟦ix-217⟧⟦/⟧ *logical sum* on the set $\{0,1\}$ is denoted by the symbol ⟦sym-58⟧⟦/⟧$\oplus$, and the equalities
$$0\oplus 0=0,\hspace{.5cm}0\oplus1=1\oplus 0=1,\hspace{.5cm}1\oplus 1=1$$
serve as its definition. Also the ⟦ix-218⟧⟦/⟧ *logical product* on the set $\{0,1\}$ is denoted by the symbol $\odot$, and the equalities
$$0\odot 0=0\odot 1=1\odot 0=0,\hspace{.5cm}1\odot 1=1$$
serve as its definition.
:::

Note that $\oplus$ is evaluated like $\vee$, and $\odot$ like $\wedge$.

::: تعریف
Let $A=[a_{ij}]_{n\times m}$ and $B=[b_{k\ell}]_{p\times q}$ be two arbitrary zero–one matrices. If $n=p$ and $m=q$, then the ⟦ix-219⟧⟦/⟧ *logical sum* of these two matrices, denoted by $A\oplus B$, is defined to be the matrix $C=[c_{ij}]_{n\times m}$ with entries $c_{ij}=a_{ij}\oplus b_{ij}$. Also, if $m=p$, then the ⟦ix-220⟧⟦/⟧ *logical product* of these two matrices, denoted by $A\odot B$, is defined to be the matrix $C=[c_{ij}]_{n\times q}$ whose entries are given by
$$c_{ij}=a_{i1}\odot b_{1j}\oplus\ldots\oplus a_{im}\odot b_{mj}$$
for every row index and column index.
:::

::: تعریف
Let $A=[a_{ij}]_{n\times m}$ and $B=[b_{ij}]_{n\times m}$ be two arbitrary matrices. We say that $A$ is ⟦ix-221⟧⟦/⟧ *less than or equal to* $B$, and write $A\preceq B$, if $a_{ij}\leq b_{ij}$ for every $1\leq i\leq n$ and every $1\leq j\leq m$.
:::

::: حاشیه-آزاد
Prove this theorem.
:::

::: قضیه
Let $R=[r_{ij}]_{n\times n}$ be a relation on $X$. Then

$i$. $R$ is reflexive if and only if $\iota_X\preceq R$;

$ii$. $R$ is symmetric if and only if $r_{ij}=r_{ji}$ for every $1\leq i,j\leq n$;

$iii$. $R$ is transitive if and only if $R\odot R\preceq R$. $\square$
:::

## 4.6 Partial Orders



In this section we return once more to ordered [[set|sets]] and study some advanced concepts in them. From now on we assume that $(A,\preceq)$ is a partially [[ordered set]]. So $\preceq$ will be a [[reflexive]], [[anti-symmetric]] and [[transitive]] relation on $A$.

::: تعریف
Let $B$ be an arbitrary [[subset]] of $A$. An element $a$ of $A$ is called a ⟦ix-222⟧⟦/⟧ *lower bound* for $B$ if $a\preceq b$ for every $b\in B$. If $B$ has a lower bound, we say that it is ⟦ix-223⟧⟦/⟧ *bounded below*. Also, $a\in A$ is called an ⟦ix-224⟧⟦/⟧ *upper bound* for $B$ if $b\preceq a$ for every $b\in B$. If $B$ has an upper bound, we say that it is ⟦ix-225⟧⟦/⟧ *bounded above*.
:::

::: حاشیه-آزاد
Draw the poset $(36,|)$. Here $A$ is the set of the numbers $1$ to $36$ and $\preceq$ is the divisibility relation.
:::

::: مثال #divisibility
Let $A=~\mathbb{N}$. We define the ⟦ix-226⟧⟦/⟧ *divisibility* relation, with the symbol $|$, on $A$ as follows:
$$a|b\Longleftrightarrow \exists q(q\in\mathbb{N}\wedge b=aq)$$
It is easy to verify that $|$ is a [[partial order]] on $\mathbb{N}$. The relation $|$ is not connected since, for example, $2\nmid 3$ and $3\nmid 2$. Consider the subset $B=\{30,42,600\}$ of $A$. Then 1, 2, 3 and 6 are lower bounds for $B$. Also, for example, 4200 and 8400 are upper bounds for $B$.
:::

This example shows that the lower and upper bounds of a set are not necessarily unique. But sometimes it happens that we find a lower or upper bound in $B$ itself.

::: تعریف
Let $B$ be an arbitrary subset of $A$. If $b_0$ is a lower bound for $B$ and $b_0\in B$, then $b_0$ is called the ⟦ix-227⟧⟦/⟧ *least element* or the ⟦ix-228⟧⟦/⟧ *minimum* of $B$ and is denoted by ⟦sym-59⟧⟦/⟧$\min B$. Also, if $b_0$ is an upper bound for $B$ and $b_0\in B$, then $b_0$ is called the ⟦ix-229⟧⟦/⟧ *greatest element* or the ⟦ix-230⟧⟦/⟧ *maximum* of $B$ and is denoted by $\max B$.
:::

In the definition of a lower (upper) bound we used the phrase *a* lower (upper) bound, and this indicated that a lower (upper) bound is not unique. But for the least (greatest) element we did not do so. This is because

::: قضیه #st24
Let $B$ be an arbitrary subset of $A$. Then the least (greatest) element of $B$, if it exists, is unique.
:::

::: حاشیه-آزاد
Does every subset of the real numbers that is bounded below have a minimum under the usual less-than relation?
:::

::: اثبات @st24
Let $b_1$ and $b_2$ be least elements of $B$. Since $b_1$ is a lower bound of $B$ and $b_2\in B$, we have $b_1\preceq b_2$. For a similar reason $b_2\preceq b_1$. Now the anti-symmetry of $\preceq$ gives $b_1=b_2$.
:::

@divisibility shows that sets do not necessarily have a least or greatest element, but sometimes another interesting thing happens.

::: تعریف
Let $B$ be an arbitrary subset of $A$ and $L$ the set of lower bounds of $B$. The greatest element of $L$, if it exists, is called the ⟦ix-231⟧⟦/⟧ *infimum* or the ⟦ix-232⟧⟦/⟧ *greatest lower bound* of $B$ and is denoted by ⟦sym-60⟧⟦/⟧$\inf B$ or ⟦sym-61⟧⟦/⟧$\mbox{glb } B$. Similarly, if $U$ is the set of upper bounds of $B$, then the least element of $U$, if it exists, is called the ⟦ix-233⟧⟦/⟧ *supremum* of $B$ or the ⟦ix-234⟧⟦/⟧ *least upper bound* of $B$ and is denoted by $\sup B$ or $\mbox{lub } B$.
:::

Obviously, since the least and greatest elements are unique, the supremum and infimum of a set, if they exist, are unique. Also, the following theorem is easily proved.

::: قضیه
$\sup B=\max B$ if and only if $\sup B\in B$. $\square$
:::

Similarly,

::: قضیه
$\inf B=\min B$ if and only if $\inf B\in B$. $\square$
:::

::: مثال
Let us return to @divisibility. Let $B=\{b_1,\ldots,b_n\}$ be an arbitrary subset of $\mathbb{N}$. Then $\inf B$ is exactly what we call the ⟦ix-235⟧⟦/⟧ *greatest common divisor* of the members of $B$, usually denoted by $\gcd(b_1,\ldots,b_n)$.

Also, $\sup B$ is exactly what we call the ⟦ix-236⟧⟦/⟧ *least common multiple* of the members of $B$, usually denoted by $\mbox{lcm }(b_1,\ldots,b_n)$.
:::

::: تعریف
An ordered set $(A,\preceq)$ is called ⟦ix-237⟧⟦/⟧ *complete* if every non-empty subset $B$ of it that is bounded above has a supremum in $A$.
:::

::: حاشیه-آزاد
Does every subset of the real numbers that is bounded below have an infimum under the usual less-than relation?
:::

We could also have stated this definition in terms of sets that are bounded below, and we would have obtained an equivalent definition. See the following theorem.

::: قضیه #st25
An ordered set $(A,\preceq)$ is complete if and only if every non-empty subset $B$ of it that is bounded below has an infimum in $A$.
:::

::: اثبات @st25
Suppose $A$ is complete and $B$ is a non-empty subset of $A$ that is bounded below. Also let $L$ be the set of lower bounds of $B$. Then for every $\ell\in L$ and every $b\in B$ we have $\ell\preceq b$, and hence every $b\in B$ is an upper bound for $L$. So $L$ is a non-empty subset of $A$ that is bounded above, and since $A$ is complete, $\sup L$ exists. Let $\ell_0=\sup L$. We claim that $\ell_0=\inf B$.

For every $b\in B$ we have $\ell_0\preceq b$, and hence $\ell_0\in L$. Therefore we have $\ell_0=\sup L=\max L$. So $\ell_0$ is the greatest lower bound of $B$, and hence $\ell_0=\inf B$.

Similarly one can prove that if every non-empty subset $B$ of $A$ that is bounded below has an infimum, then $A$ is complete.
:::

::: حاشیه-آزاد
Is the supremum of a two-element set the same as its maximum?
:::

::: تعریف
An ordered set $(A,\preceq)$ is called a ⟦ix-238⟧⟦/⟧ *lattice* if the supremum and infimum of each of its two-element subsets exist.
:::

Using [[principle of mathematical induction|induction]] we can prove that in a lattice every subset of the form $B=\{b_1,\ldots,b_n\}$ has a supremum and an infimum. But this does not guarantee that *every* subset has a supremum or an infimum.

::: مثال
$(\mathbb{N}~,|)$ is a lattice, but $\mathbb{N}$ itself has no supremum in $\mathbb{N}$.
:::

::: تعریف
An ordered set $(A,\preceq)$ is called ⟦ix-239⟧⟦/⟧ *downward directed* if every two-element subset of it is bounded below. Similarly, $(A,\preceq)$ is called ⟦ix-240⟧⟦/⟧ *upward directed* if every two-element subset of it is bounded above. $(A,\preceq)$ is called ⟦ix-241⟧⟦/⟧ *directed* if it is both downward and upward directed.
:::

Every lattice is directed, but directed sets are not necessarily lattices.

In @inclusion we saw that the [[power set]] of a set $X$, together with the inclusion relation, is a partially ordered set. This ordered set is something more than a complete set. In fact, in this set *every* subset has a supremum, and hence *every* subset will also have an infimum.

::: قضیه #supinclu
Let $X$ be an arbitrary set. Then for every [[family]] of sets ${\mathcal{F}}=\{X_\gamma\}_{\gamma\in\Gamma}$ in ${\mathcal{P}}(X)$,

$i$. $\sup{\mathcal{F}}=\bigcup_{\gamma\in\Gamma}X_\gamma$;

$ii$. $\inf{\mathcal{F}}=\bigcap_{\gamma\in\Gamma}X_\gamma$.
:::

::: اثبات @supinclu
$i$. Let $Y=\sup{\mathcal{F}}$. Then for every $\gamma$ in $\Gamma$ we have $X_\gamma\subseteq Y$, and hence
$$\bigcup_{\gamma\in\Gamma}X_\gamma\subseteq Y\hspace{2cm}(*)$$
On the other hand, $\bigcup_{\gamma\in\Gamma}X_\gamma$ is itself an upper bound for $\mathcal{F}$, and since $Y$ is the least upper bound for $\mathcal{F}$,
$$Y\subseteq\bigcup_{\gamma\in\Gamma}X_\gamma\hspace{2cm}(**)$$
Now $(*)$, $(**)$ and the [[axiom of extension]] give the claim.

$ii$. Similarly.
:::

Directed sets have many applications in analysis and algebra. Basically, wherever we deal with a family of objects of a particular kind and want to build a new object by means of them, the directedness of the indices can be very useful in the construction of the new object. For example, the definition of a *net* in analysis is an instance of the use of directed sets.

::: حاشیه-آزاد
In fact a net is a generalisation of the concept of a sequence.
:::

::: تعریف
Let $\Gamma$ be a directed set. Every family ⟦sym-62⟧⟦/⟧$\{x_\gamma\}_{\gamma\in\Gamma}$ is called a ⟦ix-242⟧⟦/⟧ *net*.
:::

Nets have interesting applications in the topic of ⟦ix-243⟧⟦/⟧ *convergence* of nets in analysis and of the ⟦ix-244⟧⟦/⟧ *direct limit* in ⟦ix-245⟧⟦/⟧ *category theory*, whose presentation here is beyond the scope of this book.

::: حاشیه-آزاد
We call a set of numbers sum-free if the sum of any two of its members does not belong to it. For example, among the numbers $1$ to $10$ the set $\{2,3,7,8\}$ is sum-free, and no other number from $1$ to $10$ can be added to it; but does this set have the largest possible number of members?
:::

We have seen that subsets of an ordered set may have a maximum (minimum) or a supremum (infimum). But another situation can also occur. Let us clarify the matter with an example. Suppose that in an exam taken by students it is announced that person $a$ has obtained the highest mark. From this we understand that his or her mark is greater than or equal to all the other marks. But what do we understand if they announce that there is no mark higher than that of person $a$? Are "the highest mark" and "a mark with no higher mark" the same? In the first case what we understand is that all the students sat the exam and $a$ obtained the highest mark among all the marks. But in the second case it may be that some of the students did not sit the exam at all, and that is why there is no mark higher than that of $a$.

Let us give another example. In the set
$$\{1,2,3,\mbox{chair},\mbox{table}\}$$
can we say that 3 is greater than all the members? Can we say that the table is greater than all the members? The correct statement is that there is no number greater than 3 in this set, and there is also no object greater than the table in this set. See the following definition.

::: تعریف
Let $(A,\preceq)$ be an ordered set and $B$ a subset of it. An element $m\in B$ is called a ⟦ix-246⟧⟦/⟧ *minimal* (in Persian also ⟦ix-247⟧⟦/⟧ *kamin*) element of $B$ if for every $b\in B$, $b\preceq m$ implies $b=m$. Also, an element $m\in B$ is called a ⟦ix-248⟧⟦/⟧ *maximal* (in Persian also ⟦ix-249⟧⟦/⟧ *bishin*) element of $B$ if for every $b\in B$, $m\preceq b$ implies $b=m$.
:::

::: مثال
Let ${\mathcal{A}}=\{\{1,2\},\{1,3\},\{1,2,3\},\{1,2,4\}\}$. Then $\mathcal{A}$ with the inclusion relation is an ordered set; $\{1,2\}$ and $\{1,3\}$ are minimal elements of it, and $\{1,2,3\}$ and $\{1,2,4\}$ are maximal elements of it.
:::

As can be seen in this example, minimal and maximal elements are not unique.

To see an application of the material presented in this chapter, we prove a famous theorem and its generalisation here. This theorem will be of use to us in the chapter on the axiom of choice. First let us look at two definitions together.

::: تعریف
Let $(A,\preceq)$ and $(B,\preceq')$ be two ordered sets. A [[function]] $f:A\to B$ is called ⟦ix-250⟧⟦/⟧ *increasing* or ⟦ix-251⟧⟦/⟧ *order preserving* if for every $a_1,a_2\in A$, $a_1\preceq a_2$ implies $f(a_1)\preceq' f(a_2)$.
:::

::: حاشیه-آزاد
If we lay a map of a country on the country itself, there is a fixed point. What does this sentence mean, and why is it true?
:::

::: تعریف
Let $A$ and $B$ be two arbitrary sets. A member $a_0\in A$ is called a ⟦ix-252⟧⟦/⟧ *fixed point* of the function $f:A\to B$ if $f(a_0)=a_0$.
:::

::: قضیه #st26 «The Banach–Knaster–Tarski fixed point theorem»
⟦ix-253⟧⟦/⟧ Let $(A,\preceq)$ be a complete ordered set with least element $m_*$ and greatest element $m^*$. Then every increasing function $f$ from $A$ into $A$ has at least one fixed point.
:::

::: اثبات @st26
Let
$$B=\{x\in A:x\preceq f(x)\}.$$
Then, since $m_*\preceq f(m_*)$, we have $m_*\in B$, and hence $B$ is non-empty. On the other hand, $m^*$ is an upper bound for $B$, and since $A$ is complete, the supremum of $B$ exists in $A$. Let $\alpha=\sup B$. We claim that $\alpha$ is a fixed point of $f$.

First, for every $b\in B$ we have $b\preceq \alpha$, and since $f$ is increasing, $f(b)\preceq f(\alpha)$. Now, since $b\in B$, we have $b\preceq f(b)$, and hence the transitivity of $\preceq$ gives $b\preceq f(\alpha)$. Therefore $f(\alpha)$ is an upper bound for $B$, and since $\alpha$ is the least upper bound, $\alpha\preceq f(\alpha)$.

Secondly, since $f$ is increasing, it follows from what has just been proved that $f(\alpha)\preceq f(f(\alpha))$, and hence $f(\alpha)\in B$. But $\alpha$ is an upper bound of $B$, and hence $f(\alpha)\preceq \alpha$.

Now, by the anti-symmetry of $\preceq$, the claim is obvious.
:::

This theorem can be generalised as follows.

::: حاشیه-آزاد
Is this fixed point unique?
:::

::: قضیه #st27 «Generalisation of the fixed point theorem»
⟦ix-254⟧⟦/⟧ Let $(A,\preceq)$ be an ordered set in which every non-empty [[chain]] (with respect to $\preceq$) of $A$ has a supremum in $A$. Also let $f:A\to A$ be a function such that $a\preceq f(a)$ for every $a\in A$. Then $f$ has at least one fixed point.
:::

::: اثبات @st27
Let $a_0$ be a fixed member of $A$ and let
$$\begin{eqnarray*}{\mathcal{B}}&=&\{B\subseteq A: \\ &&\mbox{every non-empty chain of } B \mbox{ has a supremum in } B \mbox{, } a_0\in B \mbox{ and }f(B)\subseteq B\}.\end{eqnarray*}$$
By the hypothesis of the theorem about $A$ we have $A\in{\mathcal{B}}$, and hence ${\mathcal{B}}\neq\phi$. Let $B_0=\bigcap{\mathcal{B}}$. Since $a_0\in B_0$, we have $B_0\neq\phi$. Now, to continue the proof, we prove a few lemmas.⟦noend⟧
:::

::: لم #st28
$B_0\in{\mathcal{B}}$.
:::

::: حاشیه-شخص
نام: Stefan Banach
سال‌ها: 30 March 1892 – 31 Aug 1945
:::

::: اثبات @st28
First we show that $f(B_0)\subseteq B_0$. Let $y$ be an arbitrary member of $f(B_0)$. Then there is an $x$ in $B_0$ such that $y=f(x)$. But $x\in B_0$ implies that $x\in B$ for every $B\in{\mathcal{B}}$. Therefore
$$y=f(x)\in\bigcap_{B\in{\mathcal{B}}} f(B)\subseteq\bigcap_{B\in{\mathcal{B}}}B=B_0.$$
Now let $C$ be an arbitrary non-empty chain in $B_0$. Then for every $B\in{\mathcal{B}}$ the chain $C$ is also a chain in $B$, and hence, by the definition of the members of $\mathcal{B}$, the supremum of $C$ lies in every $B$, and consequently in $B_0$.
:::

::: لم #chain
Let
$$B'_0=\{z\in B_0:\forall y((y\in B_0\wedge y\prec z)\Rightarrow f(y)\preceq z)\}.$$
Then for every $y\in B_0$ and every $z\in B'_0$ we have $y\preceq z$ or $f(z)\preceq y$.
:::

::: حاشیه-آزاد
Note that $y\prec z$ means $y\preceq z\wedge y\neq z$.
:::

::: اثبات @chain
For every $z$ in $B_0'$ we put
$$P_z=\{y\in B_0:y\preceq z\vee f(z)\preceq y\}.$$
It is enough to show that $P_z=B_0$. First we prove that $P_z\in{\mathcal{B}}$. Let $t$ be an arbitrary member of $P_z$. By the definition of $P_z$ we have $t\preceq z\vee f(z)\preceq t$.

If $t\preceq z$, then $t=z$ or $t\prec z$. If $t=z$, then $f(z)\preceq f(z)=f(t)$, and hence $f(t)\in P_z$. Also, if $t\prec z$, then by the definition of $B'_0$ we have $f(t)\preceq z$, and hence $f(t)\in P_z$. Moreover, if $f(z)\preceq t$, then $f(z)\preceq t\preceq f(t)$, and hence $f(t)\in P_z$.

So in every case we have $f(t)\in P_z$, and consequently $f(P_z)\subseteq P_z$.

On the other hand, if $C$ is an arbitrary non-empty chain in $P_z$, then, putting $c_0=\sup C$, we have $c_0\in B_0$. Now if $c\preceq z$ for every $c\in C$, then $z$ is an upper bound for $C$, and consequently $c_0\preceq z$. Therefore $c_0\in P_z$. But if there is a $c$ in $C$ such that $z\prec c$, then by the definition of $P_z$ we must have $f(z)\preceq c$, and hence $f(z)\preceq c\preceq c_0$. So $c_0\in P_z$.

So in every case we have $\sup C=c_0\in P_z$. Therefore $P_z\in{\mathcal{B}}$. Now we have
$$B_0=\bigcap_{B\in{\mathcal{B}}}B\subseteq P_z\subseteq B_0.$$
So $P_z=B_0$.
:::

::: لم #st29
$B'_0=B_0$.
:::

::: حاشیه-شخص
نام: Bronislaw Knaster
سال‌ها: 1893 – 1980
:::

::: حاشیه-شخص
نام: Alfred Tarski
سال‌ها: 14 Jan 1902 – 26 Oct 1983
:::

::: اثبات @st29
It is obvious that $B'_0\subseteq B_0$. To prove $B_0\subseteq B'_0$ we show that $B'_0\in{\mathcal{B}}$. Then, since $B_0$ is the [[intersection]] of all the members of $\mathcal{B}$, the claim follows.

First we prove that $f(B'_0)\subseteq B'_0$. Let $w$ be an arbitrary member of $f(B'_0)$. Therefore there exists a $z$ in $B'_0$ such that $w=f(z)$. To show that $w\in B'_0$, we prove the condition stated in the definition of $B'_0$. Let $y$ be an arbitrary member of $B_0$ such that $y\prec w=f(z)$. Since $z\in B'_0$ and $y\in B_0$, by the lemma above we have $y\preceq z\vee f(z)\preceq y$. Now, since $y\prec f(z)$, by disjunctive syllogism we have $y\preceq z$.

If $y=z$, then $f(y)=f(z)\preceq f(z)$. And if $y\prec z$, then by the definition of $B'_0$ and the property of $f$ stated in the theorem, we have $f(y)\preceq z\preceq f(z)$. Therefore in every case we have
$$w=f(z)\in B'_0.$$
and hence $f(B'_0)\subseteq B'_0$.

Now let $C$ be an arbitrary non-empty chain in $B'_0$ and $c_0=\sup C$. We claim that $c_0\in B'_0$. For this purpose we prove the condition stated in the definition of $B'_0$. Let $y$ be an arbitrary member of $B_0$ such that $y\prec c_0$. For every $c\in C$, by the lemma above, we have $y\preceq c\vee f(c)\preceq y$.

If $f(c)\preceq y$ held for all the $c$ in $C$, then $y$ would be an upper bound for $C$, which, in view of $y\prec c_0$, contradicts $c_0$ being the least upper bound. So there is a $c$ in $C$ for which $f(c)\preceq y$ does not hold, and consequently we have $y\preceq c$.

Now if $y=c$, then, since $y\prec c_0$, $y$ cannot be an upper bound of $C$, and hence there exists a $c'$ in $C$ such that $c'\not\preceq y$. But $c',y\in C$, and since $C$ is a chain, $y\preceq c'$. Therefore, by the definition of $B'_0$, we have $f(y)\preceq c'$, and hence $f(y)\preceq c'\preceq c_0$. So $c_0\in B'_0$.

Also, if $y\prec c$, then by the definition of $B'_0$ we have $f(y)\preceq c\preceq c_0$, and consequently $c_0\in B'_0$. So in every case we have $c_0=\sup C\in B'_0$, and hence $B'_0\in {\mathcal{B}}$.
:::

::: لم #st30
$B_0$ is itself a chain.
:::

::: اثبات @st30
Let $y$ and $z$ be arbitrary elements of $B_0$. Since $B_0=B'_0$, we have $z\in B'_0$, and hence, by @chain, we have $y\preceq z$ or $f(z)\preceq y$. But $f(z)\preceq y$, together with the property $z\preceq f(z)$ of $f$, implies that $z\preceq y$. So in any case we have $y\preceq z$ or $z\preceq y$, and consequently $B_0$ is a chain.
:::

::: اثبات
⟦cont⟧Now we continue with the proof of the main theorem.

Since $B_0$ is a chain in $B_0$ itself and $B_0\in{\mathcal{B}}$, $\sup B_0$ exists in $B_0$. Let $\alpha=\sup B_0$. Therefore $\alpha\in B_0$, and since $f(B_0)\subseteq B_0$, we have $f(\alpha)\in B_0$. Consequently $f(\alpha)\preceq \alpha$, since $\alpha$ is an upper bound of $B_0$. By the property of $f$ stated in the theorem, we have $\alpha\preceq f(\alpha)$. Therefore $f(\alpha)=\alpha$, and hence $\alpha$ is a fixed point of $f$.
:::

::: حاشیه-آزاد
Do not be daunted by this long theorem. What we have written here is easy, line by line. What matters is that you have learnt how mathematics is written and can weave its pieces together. Never forget to write. Rewrite this proof and others like it for yourself again and again, and be sure that one day you yourself will be able to carve a proof beautifully onto the vast body of mathematics. Writing mathematics, like carving a statue, demands precision and patience. The first time you learnt to write your own name, could you write it on paper as beautifully and as quickly as you do today? Never forget to go over what you already know.
:::

## 4.7 Exercises



::: حاشیه-آزاد
How would you define an ordered $n$-tuple?
:::

::: تمرین #x4-7-1 [محض]
We define the ordered triple $(a,b,c)$ as $((a,b),c)$. Is it true that $((a,b),c)=(a,(b,c))$?

Could we define the ordered triple by the formula
$$(a,b,c)=\{\{a\},\{a,b\},\{a,b,c\}\}$$
instead?
--- راهنمایی 1
For the first question use @st10. If $((a,b),c)=(a,(b,c))$, then the first coordinates of the two ordered pairs must be equal, that is, $(a,b)=a$. Try a simple case such as $a=b=c=0$.
--- راهنمایی 2
For the second question find two triples whose coordinates are different but for which the set $\{\{a\},\{a,b\},\{a,b,c\}\}$ is the same. Consider the cases where $c$ equals $a$ or $b$.
--- پاسخ
First question. This equality is not true in general. By @st10, if $((a,b),c)=(a,(b,c))$ then we must have $(a,b)=a$ and $c=(b,c)$. But, for example, for $a=b=c=0=\phi$ we have
$$(0,0)=\{\{0\},\{0,0\}\}=\{\{0\}\}\neq\phi=0.$$
So $((0,0),0)\neq(0,(0,0))$. Hence in an ordered triple the position of the brackets matters, and the definition $(a,b,c)=((a,b),c)$ is a choice.

Second question. No. With this definition two different triples can be equal. Suppose $a\neq b$. Then
$$(a,b,a)=\{\{a\},\{a,b\},\{a,b,a\}\}=\{\{a\},\{a,b\}\}$$
and
$$(a,b,b)=\{\{a\},\{a,b\},\{a,b,b\}\}=\{\{a\},\{a,b\}\}.$$
So $(a,b,a)=(a,b,b)$, while their third coordinates, namely $a$ and $b$, are distinct. For example, $(1,2,1)=(1,2,2)$. Hence this definition lacks the property we expect of an ordered triple (the property of @x4-7-2).
:::

::: تمرین #x4-7-2 [محض]
In view of the previous exercise, prove that the necessary and sufficient condition for $(a,b,c)=(d,e,f)$ is that $a=d$, $b=e$ and $c=f$.
--- راهنمایی 1
Write the ordered triple as $((a,b),c)$ and apply @st10 twice: once to the outer pairs and once to the inner pairs.
--- پاسخ
By definition, $(a,b,c)=((a,b),c)$ and $(d,e,f)=((d,e),f)$. Using @st10 twice, we have
$$\begin{aligned}(a,b,c)=(d,e,f)&\Longleftrightarrow ((a,b),c)=((d,e),f)\\&\Longleftrightarrow \big((a,b)=(d,e)\wedge c=f\big)\\&\Longleftrightarrow \big(a=d\wedge b=e\wedge c=f\big).\end{aligned}$$
In the second step we applied @st10 to two ordered pairs with first coordinates $(a,b)$ and $(d,e)$ and second coordinates $c$ and $f$, and in the third step we applied it to the pairs $(a,b)$ and $(d,e)$. So the necessary and sufficient condition for $(a,b,c)=(d,e,f)$ is that $a=d$, $b=e$ and $c=f$.
:::

::: تمرین #x4-7-3 [محض]
Which of the following [[set|sets]] is a relation?

$i$. $\{a,b\}$.

$ii$. $\{\{(a,b)\}\}$.

$iii$. $\{(a,b)\}$.

$iv$. $(a,b)$.
--- راهنمایی 1
By definition, a relation is a subset of a cartesian product. So a set is a relation when all its members are ordered pairs. In each case ask what the members of the set are.
--- پاسخ
A set is a relation if and only if each of its members is an ordered pair. In that case the set is a subset of $\mathcal{D}\times\mathcal{R}$, where $\mathcal{D}$ and $\mathcal{R}$ are respectively the sets of first and second coordinates of its members.

$i$. $\{a,b\}$ is not a relation in general, since its members are $a$ and $b$, which are not necessarily ordered pairs. (Only if $a$ and $b$ are themselves ordered pairs is this set a relation.)

$ii$. $\{\{(a,b)\}\}$ is not a relation in general. Its only member is the set $\{(a,b)\}$, which is a one-element set and not an ordered pair. (In the special case $a=b$ we have $\{(a,a)\}=\{\{\{a\}\}\}=(\{a\},\{a\})$, and this set happens to be a relation by accident. Such special cases are not what the exercise intends.)

$iii$. $\{(a,b)\}$ is a relation, since its only member is an ordered pair and we have $\{(a,b)\}\subseteq\{a\}\times\{b\}$. So this set is a relation from $\{a\}$ to $\{b\}$.

$iv$. $(a,b)=\{\{a\},\{a,b\}\}$ is not a relation in general, since its members are $\{a\}$ and $\{a,b\}$, which in general are not ordered pairs. Note that an ordered pair is not itself necessarily a relation; rather, a set of ordered pairs is a relation.

Hence in general only $iii$ is a relation.
:::

::: تمرین #x4-7-4 [محض]
Give an example of two non-empty sets $A$ and $B$ such that $A\times B=B\times A$. What is the necessary and sufficient condition for $A\times B=B\times A$?
--- راهنمایی 1
Find an example with $A=B$. Then suppose $A\times B=B\times A$ and $a\in A$. Take a member $b\in B$ and see what the pair $(a,b)$ tells you about $a$.
--- پاسخ
Example. For $A=B=\{1\}$ we have $A\times B=\{(1,1)\}=B\times A$.

We claim that for two non-empty sets $A$ and $B$ the necessary and sufficient condition for $A\times B=B\times A$ is that $A=B$.

If $A=B$, then obviously $A\times B=B\times A$.

Conversely, suppose $A\times B=B\times A$. Since $B$ is non-empty, there is a member $b\in B$. If $a$ is an arbitrary member of $A$, then $(a,b)\in A\times B=B\times A$. So there are $b'\in B$ and $a'\in A$ such that $(a,b)=(b',a')$, and by @st10 we have $a=b'\in B$. So $A\subseteq B$. Likewise, using the fact that $A$ is non-empty, we have $B\subseteq A$, and by the axiom of extension $A=B$.

Note that if one of the two sets is empty, then both products are empty. So in general the necessary and sufficient condition is that $A=B$ or $A=\phi$ or $B=\phi$.
:::

::: تمرین #x4-7-5 [محض]
Let $A=\{0,1,2,-1\}$ and let the propositional predicate $F(x,y)$ mean “*$x$ is less than $y$*”. Determine the relation
$$R=\{(x,y):x,y\in A\wedge F(x,y)\}$$
exactly.
--- راهنمایی 1
Consider all pairs $(x,y)$ with $x,y\in A$ and keep only those in which $x$ is less than $y$. To keep things tidy, write the members of $A$ in the order $-1<0<1<2$.
--- پاسخ
The members of $A$ in increasing order are $-1$, $0$, $1$ and $2$. The pair $(x,y)$ is in $R$ if and only if $x$ comes before $y$ in this order. So
$$R=\{(-1,0),(-1,1),(-1,2),(0,1),(0,2),(1,2)\}.$$
This relation has 6 members; that is, of the 4 members of $A$ every two distinct members appear exactly once, in the order smaller to larger. No pair of the form $(x,x)$ is in $R$, since no number is less than itself.
:::

::: تمرین #x4-7-6 [محض]
Prove that if $R$ is a [[reflexive]] relation on $A$, then ${\mathcal{D}}(R)={\mathcal{R}}(R)=A$.
--- راهنمایی 1
One side of each equality comes from $R\subseteq A\times A$. For the other side, consider the pair $(a,a)$ for $a\in A$.
--- پاسخ
Since $R$ is a relation on $A$, we have $R\subseteq A\times A$. So the first and second coordinates of the members of $R$ all lie in $A$, that is, ${\mathcal{D}}(R)\subseteq A$ and ${\mathcal{R}}(R)\subseteq A$.

Conversely, let $a$ be an arbitrary member of $A$. Since $R$ is reflexive, we have $aRa$, that is, $(a,a)\in R$. So $a$ is the first coordinate of a member of $R$, and hence $a\in{\mathcal{D}}(R)$. Also $a$ is the second coordinate of a member of $R$, and hence $a\in{\mathcal{R}}(R)$. Therefore $A\subseteq{\mathcal{D}}(R)$ and $A\subseteq{\mathcal{R}}(R)$.

Now by the axiom of extension we have ${\mathcal{D}}(R)={\mathcal{R}}(R)=A$.
:::

::: تمرین #x4-7-7 [محض]
Give an example of a set $A$ and a relation $R$ that is

$i$. neither reflexive nor irreflexive.

$ii$. neither [[symmetric]] nor asymmetric.
--- راهنمایی 1
For a relation not to be reflexive it is enough that one $(a,a)$ is missing from it, and for it not to be irreflexive it is enough that one $(b,b)$ is in it. Similarly, for part $ii$ you need one “unmatched” pair and one “matched” pair.
--- پاسخ
$i$. Let $A=\{1,2\}$ and $R=\{(1,1)\}$. Since $(2,2)\notin R$, $R$ is not reflexive, and since $(1,1)\in R$, $R$ is not irreflexive either.

$ii$. Let $A=\{1,2,3\}$ and $R=\{(1,2),(2,1),(2,3)\}$. Since $(2,3)\in R$ but $(3,2)\notin R$, $R$ is not symmetric. Also $(1,2)\in R$ and $(2,1)\in R$, and hence $R$ is not asymmetric either.

(The book's example with the set $\{\clubsuit,\diamondsuit,\heartsuit,\spadesuit\}$ also meets both requirements with a single relation.)
:::

::: تمرین #x4-7-8 [محض]
On the set $A=\{a,b,c\}$ construct a relation that is

$i$. reflexive and [[anti-symmetric]] but not [[transitive]].

$ii$. anti-symmetric and transitive but not reflexive.

$iii$. transitive and reflexive but not anti-symmetric.
--- راهنمایی 1
Start from the identity relation $\iota_A$, which is reflexive, anti-symmetric and transitive. Then, by adding or removing a few pairs, destroy exactly the property that must fail.
--- پاسخ
$i$. $R=\iota_A\cup\{(a,b),(b,c)\}=\{(a,a),(b,b),(c,c),(a,b),(b,c)\}$. This relation is reflexive, since it contains $\iota_A$. It is anti-symmetric, since for no two distinct members $x$ and $y$ are both pairs $(x,y)$ and $(y,x)$ in $R$. But it is not transitive, because $(a,b),(b,c)\in R$ but $(a,c)\notin R$.

$ii$. $R=\{(a,b)\}$. This relation is anti-symmetric, since $(b,a)\notin R$. It is transitive, since the only case in which $xRy$ and $yRz$ would have to start with $x=a$ and $y=b$, and there is no pair in $R$ with first coordinate $b$. So the hypothesis of the transitivity condition is never satisfied. But it is not reflexive, because $(a,a)\notin R$.

$iii$. $R=\iota_A\cup\{(a,b),(b,a)\}=\{(a,a),(b,b),(c,c),(a,b),(b,a)\}$. This relation is reflexive. It is transitive, because the only new combinations are $(a,b),(b,a)$, which requires $(a,a)\in R$, and $(b,a),(a,b)$, which requires $(b,b)\in R$, and combinations in which one pair is from $\iota_A$ give back the other pair. But it is not anti-symmetric, because $(a,b),(b,a)\in R$ but $a\neq b$.
:::

::: تمرین #x4-7-9 [محض]
Prove that every irreflexive and transitive relation is an asymmetric relation.
--- راهنمایی 1
Suppose $aRb$ and $bRa$. Apply transitivity with $c=a$.
--- پاسخ
Let $R$ be an irreflexive and transitive relation on $A$, and let $a,b\in A$ with $aRb$. We must show that $b\not R a$. Suppose, for a contradiction, that $bRa$. Then from $aRb$ and $bRa$ and the transitivity of $R$ (putting $c=a$ in the definition) it follows that $aRa$. But $R$ is irreflexive, and hence $a\not R a$. This contradiction shows that $b\not R a$. So $R$ is asymmetric.
:::

::: تمرین #x4-7-10 [محض]
Prove that every asymmetric relation is an irreflexive relation.
--- راهنمایی 1
Put $b=a$ in the definition of asymmetry.
--- پاسخ
Let $R$ be an asymmetric relation on $A$ and $a\in A$. Suppose, for a contradiction, that $aRa$. Putting $b=a$ in the definition of asymmetry, from $aRa$ it follows that $a\not R a$, which is a contradiction. So for every $a\in A$ we have $a\not R a$, that is, $R$ is irreflexive.
:::

::: تمرین #x4-7-11 [محض]
If we had defined the [[ordered pair]] as $(a,b)=\{a,\{a,b\}\}$, could we have concluded that $(a,b)=(c,d)$ if and only if $a=c$ and $b=d$?
--- راهنمایی 1
Suppose $\{a,\{a,b\}\}=\{c,\{c,d\}\}$. By checking which member of the right-hand side $a$ equals, separate the two cases $a=c$ and $a=\{c,d\}$.
--- راهنمایی 2
In the case $a\neq c$ you arrive at a conclusion such as $a\in c$ and $c\in a$. This is exactly the subject of @x2-4-28.
--- پاسخ
The answer is that if we know that no set is a member of itself and no two sets are members of each other (Exercises @x2-4-27 and @x2-4-28), then the desired property also holds with this definition. But with the axioms we have accepted so far this cannot be proved. In the usual set theory an axiom called the axiom of regularity (axiom of foundation) is accepted, which forbids such sets, and with that axiom the answer is yes.

Proof. Suppose $\{a,\{a,b\}\}=\{c,\{c,d\}\}$. Since $a$ is a member of the right-hand side, $a=c$ or $a=\{c,d\}$.

First case, $a=c$. Then $\{a,b\}\in\{a,\{a,d\}\}$, and hence $\{a,b\}=a$ or $\{a,b\}=\{a,d\}$. The case $\{a,b\}=a$ implies that $a\in a$. In the case $\{a,b\}=\{a,d\}$, if $b=a$ then $\{a\}=\{a,d\}$ and hence $d=a=b$, and if $b\neq a$ then $b\in\{a,d\}$ gives $b=d$. So if $a\notin a$, then $a=c$ and $b=d$.

Second case, $a\neq c$. Then $a=\{c,d\}$. Also $c$ is a member of the left-hand side and $c\neq a$, so $c=\{a,b\}$. Therefore $c\in a$ and $a\in c$.

So if no set is a member of itself and no two sets are members of each other, only the first case with $a=c$ and $b=d$ is possible. Its converse is also obvious.

Conversely, if there exist sets such as $a$ and $c$ with $a\neq c$ and $a=\{c,d\}$ and $c=\{a,b\}$, then
$$\{a,\{a,b\}\}=\{a,c\}=\{c,a\}=\{c,\{c,d\}\},$$
that is, the “pairs” $(a,b)$ and $(c,d)$ are equal under this definition while $a\neq c$. So without forbidding such sets the desired property cannot be concluded. The book's definition, namely $\{\{a\},\{a,b\}\}$, needs no extra assumption (@st10), and this is one of the reasons it is preferable.
:::

::: حاشیه-آزاد
If $C=\phi$, which of these parts are true?
:::

::: تمرین #x4-7-12 [محض]
Let $C$ be a non-empty set. Prove that

$i$. $A\times C\subseteq B\times C\Longleftrightarrow A\subseteq B$.

$ii$. $A\times C\subset B\times C\Longleftrightarrow A\subset B$.

$iii$. $C\times A\subseteq C\times B\Longleftrightarrow A\subseteq B$.

$iv$. $C\times A\subset C\times B\Longleftrightarrow A\subset B$.

$v$. $A\times C=B\times C\Longleftrightarrow A=B$.

$vi$. $C\times A=C\times B\Longleftrightarrow A=B$.
--- راهنمایی 1
Since $C$ is non-empty, fix a member $c\in C$. If $a\in A$, then $(a,c)\in A\times C$. Use the equality of ordered pairs (@st10).
--- راهنمایی 2
Once $i$ is proved, $v$ follows by applying $i$ twice, and $ii$ by combining $i$ and $v$. Parts $iii$, $iv$ and $vi$ are entirely similar.
--- پاسخ
Recall that $X\subset Y$ means $X\subseteq Y$ and $X\neq Y$. We take a fixed member $c\in C$.

$i$. If $A\subseteq B$ and $(a,x)\in A\times C$, then $a\in A\subseteq B$ and $x\in C$, and hence $(a,x)\in B\times C$. So $A\times C\subseteq B\times C$. Conversely, suppose $A\times C\subseteq B\times C$ and $a\in A$. Then $(a,c)\in A\times C\subseteq B\times C$. So there are $b\in B$ and $c'\in C$ such that $(a,c)=(b,c')$, and by @st10 we have $a=b\in B$. So $A\subseteq B$.

$v$. By $i$ and the axiom of extension,
$$A\times C=B\times C\Longleftrightarrow(A\times C\subseteq B\times C\wedge B\times C\subseteq A\times C)\Longleftrightarrow(A\subseteq B\wedge B\subseteq A)\Longleftrightarrow A=B.$$

$ii$. By $i$ and $v$,
$$A\times C\subset B\times C\Longleftrightarrow(A\times C\subseteq B\times C\wedge A\times C\neq B\times C)\Longleftrightarrow(A\subseteq B\wedge A\neq B)\Longleftrightarrow A\subset B.$$

$iii$. As in $i$, this time with the pair $(c,a)$ and comparing second coordinates.

$iv$ and $vi$. As in $ii$ and $v$, using $iii$.

Note that the non-emptiness of $C$ is necessary. If $C=\phi$, then all the products are empty, and for every $A$ and $B$ we have $A\times C=B\times C$.
:::

::: تمرین #x4-7-13 [محض]
Prove that if $A$ and $B$ are non-empty and $(A\times B)\cup(B\times A)=C\times C$, then $A=B=C$.
--- راهنمایی 1
For $A\subseteq C$ take an $a\in A$ and a $b\in B$ and see which product $(a,b)$ is in.
--- راهنمایی 2
For $C\subseteq A\cap B$ consider the pair $(c,c)$ for $c\in C$.
--- پاسخ
First, $A\subseteq C$ and $B\subseteq C$. Let $a\in A$. Since $B$ is non-empty, there is a member $b\in B$. So $(a,b)\in A\times B\subseteq C\times C$, and by @st10 we have $a\in C$ and $b\in C$. So $A\subseteq C$. Likewise, using the fact that $A$ is non-empty, we have $B\subseteq C$.

Second, $C\subseteq A$ and $C\subseteq B$. Let $c\in C$. Then $(c,c)\in C\times C=(A\times B)\cup(B\times A)$. If $(c,c)\in A\times B$, then $c\in A$ and $c\in B$, and if $(c,c)\in B\times A$, then again $c\in B$ and $c\in A$. So in either case $c\in A\cap B$.

By the axiom of extension $A=C$ and $B=C$, that is, $A=B=C$.
:::

::: تمرین #x4-7-14 [محض]
Of the following statements, prove those that are true and disprove the rest.

$i$. ${\mathcal{D}}(R\cup S)={\mathcal{D}}(R)\cup{\mathcal{D}}(S)$.

$ii$. ${\mathcal{R}}(R\cup S)={\mathcal{R}}(R)\cup{\mathcal{R}}(S)$.

$iii$. ${\mathcal{D}}(R\cap S)={\mathcal{D}}(R)\cap{\mathcal{D}}(S)$.

$iv$. ${\mathcal{R}}(R\cap S)={\mathcal{R}}(R)\cap{\mathcal{R}}(S)$.
--- راهنمایی 1
$x\in{\mathcal{D}}(R\cup S)$ means that there is a $y$ with $(x,y)\in R$ or $(x,y)\in S$. The existential quantifier commutes with “or” but not with “and”.
--- راهنمایی 2
To disprove $iii$ and $iv$, construct two one-element relations whose first (or second) coordinates are the same but whose pairs themselves are different.
--- پاسخ
$i$. True. We have
$$\begin{aligned}x\in{\mathcal{D}}(R\cup S)&\Longleftrightarrow\exists y\big((x,y)\in R\vee(x,y)\in S\big)\\&\Longleftrightarrow\exists y\,(x,y)\in R\ \vee\ \exists y\,(x,y)\in S\\&\Longleftrightarrow x\in{\mathcal{D}}(R)\cup{\mathcal{D}}(S).\end{aligned}$$

$ii$. True. The proof is as in $i$, this time with the second coordinate: $y\in{\mathcal{R}}(R\cup S)$ if and only if there is an $x$ with $(x,y)\in R$ or $(x,y)\in S$, that is, if and only if $y\in{\mathcal{R}}(R)\cup{\mathcal{R}}(S)$.

$iii$. False. Only ${\mathcal{D}}(R\cap S)\subseteq{\mathcal{D}}(R)\cap{\mathcal{D}}(S)$ holds, because if $(x,y)\in R\cap S$ then $x$ is both in ${\mathcal{D}}(R)$ and in ${\mathcal{D}}(S)$. A counter-example to equality: $R=\{(1,1)\}$ and $S=\{(1,2)\}$. Then $R\cap S=\phi$ and hence ${\mathcal{D}}(R\cap S)=\phi$, while ${\mathcal{D}}(R)\cap{\mathcal{D}}(S)=\{1\}$.

$iv$. False. Again only ${\mathcal{R}}(R\cap S)\subseteq{\mathcal{R}}(R)\cap{\mathcal{R}}(S)$ holds. A counter-example: $R=\{(1,1)\}$ and $S=\{(2,1)\}$. Then ${\mathcal{R}}(R\cap S)=\phi$ but ${\mathcal{R}}(R)\cap{\mathcal{R}}(S)=\{1\}$.
:::

::: تمرین #x4-7-15 [محض]
Prove that

$i$. $(T\cup S)\circ R=(T\circ R)\cup(S\circ R)$.

$ii$. $(T\cap S)\circ R\subseteq(T\circ R)\cap(S\circ R)$, and if $R$ is a [[function]], equality holds.

$iii$. If $R\subseteq S$, then $R\circ R\subseteq S\circ S$.
--- راهنمایی 1
Consider an arbitrary member $(a,c)$ and write out the definition of composition: $\exists b(aRb\wedge b\,(T\cup S)\,c)$. Then distribute “and” over “or”.
--- راهنمایی 2
In part $ii$ the members $b$ used in $T\circ R$ and in $S\circ R$ may be different. Build a small example with $R=\{(1,2),(1,3)\}$.
--- پاسخ
$i$. For every $(a,c)$ we have
$$\begin{aligned}(a,c)\in(T\cup S)\circ R&\Longleftrightarrow\exists b\big(aRb\wedge(bTc\vee bSc)\big)\\&\Longleftrightarrow\exists b\big((aRb\wedge bTc)\vee(aRb\wedge bSc)\big)\\&\Longleftrightarrow\exists b(aRb\wedge bTc)\ \vee\ \exists b(aRb\wedge bSc)\\&\Longleftrightarrow(a,c)\in(T\circ R)\cup(S\circ R).\end{aligned}$$
So by the axiom of extension the equality holds.

$ii$. First we prove the inclusion. If $(a,c)\in(T\cap S)\circ R$, then there is a $b$ with $aRb$ and $bTc$ and $bSc$. So $(a,c)\in T\circ R$ and $(a,c)\in S\circ R$.

Without $R$ being a function, equality may fail. For example, let $R=\{(1,2),(1,3)\}$, $T=\{(2,4)\}$ and $S=\{(3,4)\}$. Then $T\cap S=\phi$ and hence $(T\cap S)\circ R=\phi$, while $T\circ R=S\circ R=\{(1,4)\}$ and hence $(T\circ R)\cap(S\circ R)=\{(1,4)\}$.

If $R$ is a function, the equality holds: if $(a,c)$ is in the right-hand side, then there are $b_1$ and $b_2$ with $aRb_1$, $b_1Tc$, $aRb_2$ and $b_2Sc$. Since $R$ is a function, $b_1=b_2$, and hence $b_1\,(T\cap S)\,c$, that is, $(a,c)\in(T\cap S)\circ R$.

$iii$. Suppose $R\subseteq S$ and $(a,c)\in R\circ R$. So there is a $b$ with $(a,b)\in R$ and $(b,c)\in R$. Since $R\subseteq S$, we have $(a,b)\in S$ and $(b,c)\in S$, and hence $(a,c)\in S\circ S$. So $R\circ R\subseteq S\circ S$.
:::

::: تمرین #x4-7-16 [محض]
How many functions are there from an $n$-element set to an $m$-element set? How many of them are [[one-to-one]]? How many are onto?
--- راهنمایی 1
A function on $X=\{x_1,\ldots,x_n\}$ is completely determined by knowing $f(x_1)$, $\ldots$, $f(x_n)$. How many choices do you have for each $x_i$? For a one-to-one function, after choosing $f(x_1)$, how many choices remain for $f(x_2)$?
--- راهنمایی 2
For onto functions, count the functions whose range “misses” a given set of members of $Y$, and then use the inclusion–exclusion principle.
--- پاسخ
Let $X=\{x_1,\ldots,x_n\}$ and $Y=\{y_1,\ldots,y_m\}$. First we count the functions on $X$ into $Y$, that is, functions whose domain is the whole of $X$. This is what is usually meant by “a function from $X$ to $Y$”.

Total number. A function is determined by the values $f(x_1),\ldots,f(x_n)$, and each of these values has $m$ choices independently of the others. So the number of functions is $m^n$.

One-to-one. $f(x_1)$ can be chosen in $m$ ways, $f(x_2)$ in $m-1$ ways (a value other than $f(x_1)$), and so on, $f(x_n)$ in $m-n+1$ ways. So if $n\leq m$ the number of one-to-one functions is
$$m(m-1)\cdots(m-n+1)=\frac{m!}{(m-n)!}$$
and if $n>m$ there is no one-to-one function.

Onto. For each subset $K\subseteq Y$ with $k$ members, the number of functions that take no value in $K$ is $(m-k)^n$. A function is onto if and only if it misses no $y_j$. So by the inclusion–exclusion principle the number of onto functions is
$$\sum_{k=0}^{m}(-1)^k\binom{m}{k}(m-k)^n.$$
In the case $n<m$ this number is zero, and in the case $n=m$ it equals $m!$, because in this case being onto is equivalent to being one-to-one. For example, for $n=3$ and $m=2$ we have $2^3-2\cdot1^3+0=6$.

Remark. By the book's definition, “a function from $X$ to $Y$” is a relation from $X$ to $Y$ in which each $x$ is related to at most one $y$, and its domain need not be the whole of $X$. If this broader meaning is intended, then for each $x_i$ there is one extra choice (“no value”), and the number of functions is $(m+1)^n$. In that case, by choosing a $k$-element domain, the number of one-to-one functions is $\sum_{k=0}^{n}\binom{n}{k}\frac{m!}{(m-k)!}$ (dropping the terms with $k>m$) and the number of onto functions is $\sum_{k=0}^{n}\binom{n}{k}\sum_{j=0}^{m}(-1)^j\binom{m}{j}(m-j)^k$.
:::

::: تمرین #x4-7-17 [محض]
What is the relationship between $f(A\setminus B)$ and $f(A)\setminus f(B)$?
--- راهنمایی 1
Suppose $y\in f(A)\setminus f(B)$. So $y=f(a)$ with $a\in A$. Can $a$ be in $B$?
--- راهنمایی 2
For the reverse inclusion, try a constant function.
--- پاسخ
We always have
$$f(A)\setminus f(B)\subseteq f(A\setminus B)$$
and equality does not hold in general.

Proof of the inclusion. Suppose $y\in f(A)\setminus f(B)$. So there is an $a\in A\cap{\mathcal{D}}(f)$ with $y=f(a)$. If $a\in B$, then $y=f(a)\in f(B)$, which is impossible. So $a\in A\setminus B$, and hence $y\in f(A\setminus B)$.

A counter-example to equality. Let $f:\{1,2\}\to\{0\}$ be the constant function $f(1)=f(2)=0$, $A=\{1,2\}$ and $B=\{2\}$. Then $f(A\setminus B)=f(\{1\})=\{0\}$ but $f(A)\setminus f(B)=\{0\}\setminus\{0\}=\phi$.

If $f$ is one-to-one, the equality holds. Suppose $y\in f(A\setminus B)$, that is, $y=f(a)$ with $a\in A\setminus B$. If $y\in f(B)$, then there is a $b\in B$ with $f(b)=y=f(a)$, and since $f$ is one-to-one, $a=b\in B$, which is a contradiction. So $y\in f(A)\setminus f(B)$.
:::

::: تمرین #x4-7-18 [محض]
Let $f:\mathbb{N}\to\mathbb{N}$ be defined by $f(n)=2n+1$. If $f^m$ means the composition of the function $f$ with itself $m$ times, determine the rule of $f^m$.
--- راهنمایی 1
Compute $f^2(n)$ and $f^3(n)$. Look at $f^m(n)+1$.
--- راهنمایی 2
Prove your conjecture by induction on $m$ using the relation $f^{m+1}=f\circ f^m$.
--- پاسخ
We have $f(n)+1=2(n+1)$. So each time $f$ is applied, the number “one more than the value” doubles: $f^2(n)=4n+3$, $f^3(n)=8n+7$. We conjecture that for every $m\in\mathbb{N}$
$$f^m(n)=2^m(n+1)-1=2^mn+2^m-1.$$

Proof by induction on $m$. For $m=1$ we have $f^1(n)=f(n)=2n+1=2(n+1)-1$. Suppose the statement holds for $m$. Then by @st17
$$f^{m+1}(n)=f(f^m(n))=2\big(2^m(n+1)-1\big)+1=2^{m+1}(n+1)-1.$$
So the statement holds for every $m\in\mathbb{N}$. Note that $2^m(n+1)-1$ is a natural number, since it equals $2^mn+(2^{m-1}+\cdots+2+1)$.
:::

::: تمرین #x4-7-19 [محض]
Let $f:X\to Y$ be a function and $B\subseteq Y$. Prove that $f^{-1}(B^c)=f^{-1}(B)^c$.
--- راهنمایی 1
Prove this equality member by member: $x\in f^{-1}(B^c)$ means $f(x)\in B^c$, that is, $f(x)\notin B$.
--- پاسخ
In this exercise we read the complements relative to the initial and terminal sets, that is, $B^c=Y\setminus B$ and $f^{-1}(B)^c=X\setminus f^{-1}(B)$, and we assume that $f$ is defined on $X$, that is, ${\mathcal{D}}(f)=X$. (If the complements are taken relative to ${\mathcal{V}}$, the right-hand side contains objects outside $X$ and the equality does not hold.)

For every $x\in X$ we have
$$x\in f^{-1}(Y\setminus B)\Longleftrightarrow f(x)\in Y\setminus B\Longleftrightarrow f(x)\notin B\Longleftrightarrow x\notin f^{-1}(B)\Longleftrightarrow x\in X\setminus f^{-1}(B).$$
In the second step we used the fact that $f(x)\in Y$. Since both sets are subsets of $X$, by the axiom of extension $f^{-1}(B^c)=f^{-1}(B)^c$.

If $f$ is defined only on ${\mathcal{D}}(f)\subseteq X$, the same argument shows that $f^{-1}(Y\setminus B)={\mathcal{D}}(f)\setminus f^{-1}(B)$.
:::

::: حاشیه-آزاد
Assuming that $f$ is one-to-one, prove that equality holds.
:::

::: تمرین #x4-7-20 [محض]
Let $f:X\to Y$ be a function and $\{A_\gamma\}_{\gamma\in\Gamma}$ a [[family]] of [[subset|subsets]] of $X$. Prove that $f(\bigcap_{\gamma\in\Gamma}A_\gamma)\subseteq\bigcap_{\gamma\in\Gamma}f(A_\gamma)$. Show by an example that equality does not necessarily hold in general.
--- راهنمایی 1
Suppose $y\in f(\bigcap_{\gamma\in\Gamma}A_\gamma)$. So $y=f(x)$ for some $x$ that is in all the $A_\gamma$. Conclude that $y$ is in every $f(A_\gamma)$.
--- راهنمایی 2
For a counter-example, construct a function that sends two distinct members to one point, and put each of these two members in one of the $A_\gamma$.
--- پاسخ
We assume $\Gamma\neq\phi$. Suppose $y\in f(\bigcap_{\gamma\in\Gamma}A_\gamma)$. So there is an $x\in{\mathcal{D}}(f)\cap\bigcap_{\gamma\in\Gamma}A_\gamma$ with $y=f(x)$. For every $\gamma\in\Gamma$ we have $x\in{\mathcal{D}}(f)\cap A_\gamma$, and hence $y=f(x)\in f(A_\gamma)$. So $y\in\bigcap_{\gamma\in\Gamma}f(A_\gamma)$, and the inclusion is proved.

A counter-example to equality. Let $X=\{1,2\}$, $Y=\{0\}$, $f(1)=f(2)=0$, $\Gamma=\{1,2\}$, $A_1=\{1\}$ and $A_2=\{2\}$. Then $A_1\cap A_2=\phi$ and hence $f(A_1\cap A_2)=\phi$, while $f(A_1)\cap f(A_2)=\{0\}\cap\{0\}=\{0\}$.
:::

::: تمرین #x4-7-21 [محض]
Let $f:X\to Y$ be a function and $\{A_\gamma\}_{\gamma\in\Gamma}$ a family of subsets of $X$. Prove that $f(\bigcup_{\gamma\in\Gamma}A_\gamma)=\bigcup_{\gamma\in\Gamma}f(A_\gamma)$.
--- راهنمایی 1
Proceed member by member: $y=f(x)$ with $x$ in the union means that $x$ is in one of the $A_\gamma$.
--- پاسخ
For every $y$ we have
$$\begin{aligned}y\in f\Big(\bigcup_{\gamma\in\Gamma}A_\gamma\Big)&\Longleftrightarrow\exists x\Big(x\in{\mathcal{D}}(f)\cap\bigcup_{\gamma\in\Gamma}A_\gamma\wedge y=f(x)\Big)\\&\Longleftrightarrow\exists x\,\exists\gamma\big(\gamma\in\Gamma\wedge x\in{\mathcal{D}}(f)\cap A_\gamma\wedge y=f(x)\big)\\&\Longleftrightarrow\exists\gamma\big(\gamma\in\Gamma\wedge y\in f(A_\gamma)\big)\\&\Longleftrightarrow y\in\bigcup_{\gamma\in\Gamma}f(A_\gamma).\end{aligned}$$
In the third step we swapped the order of the two existential quantifiers, which is allowed. So by the axiom of extension the equality holds.
:::

::: تمرین #x4-7-22 [محض]
Let $f:X\to Y$ be a function and $\{B_\gamma\}_{\gamma\in\Gamma}$ a family of subsets of $Y$. Prove that $f^{-1}(\bigcap_{\gamma\in\Gamma}B_\gamma)=\bigcap_{\gamma\in\Gamma}f^{-1}(B_\gamma)$.
--- راهنمایی 1
Use the fact that $x\in f^{-1}(W)$ if and only if $f(x)\in W$.
--- پاسخ
We assume $\Gamma\neq\phi$. For every $x\in X$ we have
$$\begin{aligned}x\in f^{-1}\Big(\bigcap_{\gamma\in\Gamma}B_\gamma\Big)&\Longleftrightarrow f(x)\in\bigcap_{\gamma\in\Gamma}B_\gamma\Longleftrightarrow\forall\gamma\big(\gamma\in\Gamma\Rightarrow f(x)\in B_\gamma\big)\\&\Longleftrightarrow\forall\gamma\big(\gamma\in\Gamma\Rightarrow x\in f^{-1}(B_\gamma)\big)\Longleftrightarrow x\in\bigcap_{\gamma\in\Gamma}f^{-1}(B_\gamma).\end{aligned}$$
Both sets are subsets of $X$. So by the axiom of extension the equality holds. Note that, unlike @x4-7-20, here the equality holds without any condition on $f$.
:::

::: تمرین #x4-7-23 [محض]
Let $f:X\to Y$ be a function and $\{B_\gamma\}_{\gamma\in\Gamma}$ a family of subsets of $Y$. Prove that $f^{-1}(\bigcup_{\gamma\in\Gamma}B_\gamma)=\bigcup_{\gamma\in\Gamma}f^{-1}(B_\gamma)$.
--- راهنمایی 1
Proceed as in the previous exercise, this time replacing the quantifier “for all” with the quantifier “there exists”.
--- پاسخ
For every $x\in X$ we have
$$\begin{aligned}x\in f^{-1}\Big(\bigcup_{\gamma\in\Gamma}B_\gamma\Big)&\Longleftrightarrow f(x)\in\bigcup_{\gamma\in\Gamma}B_\gamma\Longleftrightarrow\exists\gamma\big(\gamma\in\Gamma\wedge f(x)\in B_\gamma\big)\\&\Longleftrightarrow\exists\gamma\big(\gamma\in\Gamma\wedge x\in f^{-1}(B_\gamma)\big)\Longleftrightarrow x\in\bigcup_{\gamma\in\Gamma}f^{-1}(B_\gamma).\end{aligned}$$
Both sets are subsets of $X$. So by the axiom of extension the equality holds.
:::

::: تمرین #x4-7-24 [محض]
Let $f:X\to Y$ be a function and $A\subseteq X$. What is the relationship between $f(A^c)$ and $f(A)^c$?
--- راهنمایی 1
Take the complements relative to $X$ and $Y$: $A^c=X\setminus A$ and $f(A)^c=Y\setminus f(A)$. Try a constant function and a function that is not onto.
--- راهنمایی 2
Use @x4-7-17, putting $X$ in place of $A$ and $A$ in place of $B$.
--- پاسخ
We take the complements relative to the initial and terminal sets and assume ${\mathcal{D}}(f)=X$. Then in general neither of the two sets $f(X\setminus A)$ and $Y\setminus f(A)$ is a subset of the other.

First example. $X=\{1,2\}$, $Y=\{0\}$, $f(1)=f(2)=0$ and $A=\{1\}$. Then $f(A^c)=f(\{2\})=\{0\}$ but $f(A)^c=Y\setminus\{0\}=\phi$. So $f(A^c)\not\subseteq f(A)^c$.

Second example. $X=\{1\}$, $Y=\{0,1\}$, $f(1)=0$ and $A=X$. Then $f(A^c)=f(\phi)=\phi$ but $f(A)^c=\{1\}$. So $f(A)^c\not\subseteq f(A^c)$.

What always holds: by @x4-7-17 we have $f(X)\setminus f(A)\subseteq f(X\setminus A)$. Moreover,

if $f$ is one-to-one, then $f(A^c)\subseteq f(A)^c$, because if $y=f(x)$ with $x\notin A$ and $y\in f(A)$, then $y=f(a)$ with $a\in A$, and by one-to-oneness $x=a\in A$, which is a contradiction.

If $f$ is onto, then $f(A)^c\subseteq f(A^c)$, because every $y\in Y\setminus f(A)$ is of the form $y=f(x)$, and $x$ cannot be in $A$.

So if $f$ is one-to-one and onto, then $f(A^c)=f(A)^c$.
:::

::: حاشیه-آزاد
Can you solve the same problem for $\mathbb{Z}$ and $\mathbb{Q}$ too? What about $\mathbb{R}$?
:::

::: تمرین #x4-7-25 [محض]
Find a function $f:{\mathcal{P}}(\mathbb{N})\to\mathbb{N}$ such that $f(A)\in A$ for every $A\in{\mathcal{P}}(\mathbb{N})\setminus\{\phi\}$.
--- راهنمایی 1
Every non-empty subset of $\mathbb{N}$ has a definite, natural member that can be named without any arbitrary choice. Recall the @st9.
--- پاسخ
We define the relation $f$ on ${\mathcal{P}}(\mathbb{N})$ as follows: for $A\neq\phi$ we set $f(A)$ equal to the least element of $A$, and we set $f(\phi)$ equal to $1$.

This relation is a function: if $A\neq\phi$, then $A$ is a non-empty subset of $\mathbb{W}$ and by @st9 it has a least element. The least element is unique, because if $n_0$ and $n_1$ are both least elements of $A$, then $n_0\leq n_1$ and $n_1\leq n_0$, and hence $n_0=n_1$. So exactly one value is assigned to each $A$. This value is a member of $A\subseteq\mathbb{N}$ and hence lies in $\mathbb{N}$. The value $f(\phi)=1$ is also in $\mathbb{N}$. So $f:{\mathcal{P}}(\mathbb{N})\to\mathbb{N}$ is a function on ${\mathcal{P}}(\mathbb{N})$, and by definition, for every $A\neq\phi$ we have $f(A)\in A$.

(The value $f(\phi)$ can be taken to be any natural number. Such a function is called a choice function, and we shall return to it in the chapter on the axiom of choice.)
:::

::: تمرین #x4-7-26 [محض]
Prove that $+:\mathbb{N}\times\mathbb{N}\to\mathbb{N}$ and $\cdot:\mathbb{N}\times\mathbb{N}\to\mathbb{N}$, defined by
$$+(n,m)=n+m,\qquad \cdot(n,m)=n\cdot m$$
for every $n,m\in\mathbb{N}$, are functions.
--- راهنمایی 1
You must show that exactly one value is assigned to each pair $(n,m)$ and that this value is in $\mathbb{N}$. Fix $n$ and use induction on $m$.
--- راهنمایی 2
For the value to be in $\mathbb{N}$, not merely in $\mathbb{W}$, you must show that for $n,m\in\mathbb{N}$ the value is not 0. Use the fact that every $m\neq0$ is of the form $k^+$, together with @wproperties.
--- پاسخ
We regard the relation $+$ as
$$+=\{((n,m),n+m):n,m\in\mathbb{N}\}\subseteq(\mathbb{N}\times\mathbb{N})\times\mathbb{N}$$
We must show three things: its domain is the whole of $\mathbb{N}\times\mathbb{N}$, at most one value is assigned to each pair, and the values are in $\mathbb{N}$.

Uniqueness of the value. Fix $n\in\mathbb{W}$. By induction on $m$ (@esteghra) we show that $n+m$ is uniquely determined. For $m=0$ the definition says $n+0=n$. If $n+m$ is uniquely determined, then $n+m^+=(n+m)^+=(n+m)\cup\{n+m\}$ is also a completely determined set. So for every $m$ the value $n+m$ exists and is unique. Consequently each pair $(n,m)$ has exactly one value, that is, $+$ is a function whose domain is the whole of $\mathbb{N}\times\mathbb{N}$.

The value is in $\mathbb{N}$. By @st7 we have $n+m\in\mathbb{W}$. If $m\in\mathbb{N}$, then $m\neq0$, and hence $m=k^+$ for some $k\in\mathbb{W}$. So $n+m=(n+k)^+$, and by @wproperties this number is different from 0. So $n+m\in\mathbb{N}$.

For multiplication we proceed in the same way: $n\cdot0=0$ and $n\cdot m^+=(n\cdot m)+n$ determine the unique value of $n\cdot m$ by induction on $m$, because addition, as we saw, has a unique value. By the closure of multiplication, $n\cdot m\in\mathbb{W}$. If $n,m\in\mathbb{N}$, then $m=k^+$ and $n=j^+$ for $j,k\in\mathbb{W}$, and hence
$$n\cdot m=(n\cdot k)+n=(n\cdot k)+j^+=\big((n\cdot k)+j\big)^+\neq0.$$
So $n\cdot m\in\mathbb{N}$, and $\cdot:\mathbb{N}\times\mathbb{N}\to\mathbb{N}$ is a function on $\mathbb{N}\times\mathbb{N}$.
:::

::: تمرین #x4-7-27 [محض]
Let $X$ be a set. Prove that
$$\cup,\cap,\setminus,\Delta:{\mathcal{P}}(X)\times{\mathcal{P}}(X)\to{\mathcal{P}}(X)$$
defined by
$$\begin{eqnarray*}&&\cup(A,B)=A\cup B, \quad \cap(A,B)=A\cap B,\\ &&\setminus(A,B)=A\setminus B,\quad \Delta(A,B)=A\Delta B\end{eqnarray*}$$
for every $A,B\in{\mathcal{P}}(X)$, are functions.
--- راهنمایی 1
You must show that for every pair $(A,B)$ of subsets of $X$ the set $A\cup B$ (and the others) exists, is unique and is a subset of $X$.
--- پاسخ
We regard the relation $\cup$ as $\{((A,B),A\cup B):A,B\in{\mathcal{P}}(X)\}$, and similarly for the other three relations.

Each value exists and is unique. For every $A,B\in{\mathcal{P}}(X)$ the sets $A\cup B$, $A\cap B$, $A\setminus B$ and $A\Delta B=(A\setminus B)\cup(B\setminus A)$ exist (axiom of union and axiom of specification) and are unique by the axiom of extension. So if $((A,B),C_1)$ and $((A,B),C_2)$ are both in $\cup$, then $C_1=A\cup B=C_2$. Also the domain of all four relations is the whole of ${\mathcal{P}}(X)\times{\mathcal{P}}(X)$.

The values are in ${\mathcal{P}}(X)$. Since $A,B\subseteq X$, we have $A\cup B\subseteq X$ (if $x\in A\cup B$, then $x\in A\subseteq X$ or $x\in B\subseteq X$). Also $A\cap B\subseteq A\subseteq X$ and $A\setminus B\subseteq A\subseteq X$. Consequently $A\Delta B=(A\setminus B)\cup(B\setminus A)\subseteq X$. So all the values are members of ${\mathcal{P}}(X)$, and the four relations are functions on ${\mathcal{P}}(X)\times{\mathcal{P}}(X)$ into ${\mathcal{P}}(X)$.
:::

::: تمرین #x4-7-28 [محض]
Let $f:X\to Y$ be a function. Prove that $F:{\mathcal{P}}(X)\to{\mathcal{P}}(Y)$, defined by
$$F(A)=f(A)$$
for every $A\in{\mathcal{P}}(X)$, is a function. Also prove that $G:{\mathcal{P}}(Y)\to{\mathcal{P}}(X)$, defined by
$$G(B)=f^{-1}(B)$$
for every $B\in{\mathcal{P}}(Y)$, is a function.
--- راهنمایی 1
Being a function means that if $A_1=A_2$ then $F(A_1)=F(A_2)$. In addition, you must check that $f(A)\subseteq Y$ and $f^{-1}(B)\subseteq X$.
--- پاسخ
Consider the relation $F=\{(A,f(A)):A\in{\mathcal{P}}(X)\}$. For every $A\subseteq X$ the set $f(A)=\{f(z):z\in{\mathcal{D}}(f)\cap A\}$ is uniquely determined (axiom of extension). So if $(A,C_1),(A,C_2)\in F$, then $C_1=f(A)=C_2$. Also every $f(z)$ is in $Y$, and hence $f(A)\subseteq Y$, that is, $f(A)\in{\mathcal{P}}(Y)$. The domain of $F$ is also the whole of ${\mathcal{P}}(X)$. So $F:{\mathcal{P}}(X)\to{\mathcal{P}}(Y)$ is a function.

Similarly, for every $B\subseteq Y$ the set $f^{-1}(B)=\{x\in X:f(x)\in B\}$ is uniquely determined and by definition is a subset of $X$. So $G=\{(B,f^{-1}(B)):B\in{\mathcal{P}}(Y)\}$ is a function on ${\mathcal{P}}(Y)$ into ${\mathcal{P}}(X)$.

Note that for $G$ it is not necessary for $f$ to be one-to-one, since $f^{-1}(B)$ makes sense for every function.
:::

::: تمرین #x4-7-29 [محض]
What is the necessary and sufficient condition for the [[union]] of two functions to be a function? What about the union of a family of functions?
--- راهنمایی 1
If $(x,y_1)\in f$ and $(x,y_2)\in g$, then $x$ is in both domains. So a problem can arise only on ${\mathcal{D}}(f)\cap{\mathcal{D}}(g)$.
--- پاسخ
The necessary and sufficient condition for $f\cup g$ to be a function is that $f$ and $g$ agree on their common domain, that is,
$$\forall x\big(x\in{\mathcal{D}}(f)\cap{\mathcal{D}}(g)\Rightarrow f(x)=g(x)\big).$$

Necessity. Suppose $f\cup g$ is a function and $x\in{\mathcal{D}}(f)\cap{\mathcal{D}}(g)$. Then $(x,f(x))$ and $(x,g(x))$ are both in $f\cup g$, and hence $f(x)=g(x)$.

Sufficiency. Suppose the condition holds and $(x,y_1),(x,y_2)\in f\cup g$. If both pairs are in $f$, then since $f$ is a function, $y_1=y_2$. If both are in $g$, then likewise $y_1=y_2$. If one, say $(x,y_1)$, is in $f$ and the other in $g$, then $x\in{\mathcal{D}}(f)\cap{\mathcal{D}}(g)$, and hence $y_1=f(x)=g(x)=y_2$. So $f\cup g$ is a function.

For a family $\{f_\gamma\}_{\gamma\in\Gamma}$ of functions, in the same way, the necessary and sufficient condition for $\bigcup_{\gamma\in\Gamma}f_\gamma$ to be a function is that every two members of the family agree on their common domain, that is, for every $\gamma,\gamma'\in\Gamma$ and every $x\in{\mathcal{D}}(f_\gamma)\cap{\mathcal{D}}(f_{\gamma'})$ we have $f_\gamma(x)=f_{\gamma'}(x)$. The proof is as in the case of two functions: consider two pairs $(x,y_1)\in f_\gamma$ and $(x,y_2)\in f_{\gamma'}$.
:::

::: تمرین #x4-7-30 [محض]
Prove that the composition of two one-to-one functions is a one-to-one function.
--- راهنمایی 1
By the book's definition, a function $f$ is one-to-one if its converse is a function. Write the converse of the composition of two relations using @st16.
--- پاسخ
Let $f$ and $g$ be two one-to-one functions. So $f^\nu$ and $g^\nu$ are functions. By @st17, $g\circ f$ is a function. By @st16 we have
$$(g\circ f)^\nu=f^\nu\circ g^\nu$$
and this relation, being the composition of two functions, is a function by @st17. So the converse of $g\circ f$ is a function, and hence $g\circ f$ is one-to-one.

(In terms of values: if $g(f(x_1))=g(f(x_2))$, then since $g$ is one-to-one we have $f(x_1)=f(x_2)$, and since $f$ is one-to-one we have $x_1=x_2$.)
:::

::: تمرین #x4-7-31 [محض]
Prove that if $f\circ g$ is a one-to-one function and ${\mathcal{R}}(g)\subseteq{\mathcal{D}}(f)$, then $g$ is one-to-one.
--- راهنمایی 1
Suppose $g(x_1)=g(x_2)$. Apply the function $f$ to both sides.
--- پاسخ
The assumption ${\mathcal{R}}(g)\subseteq{\mathcal{D}}(f)$ is necessary: if, for example, $g:\{1,2\}\to\{0\}$ is the constant function 0 and $f=\phi$, then $f\circ g=\phi$ is one-to-one but $g$ is not one-to-one.

Suppose $x_1,x_2\in{\mathcal{D}}(g)$ and $g(x_1)=g(x_2)$. Since $g(x_1)\in{\mathcal{D}}(f)$, by @st17 we have
$$(f\circ g)(x_1)=f(g(x_1))=f(g(x_2))=(f\circ g)(x_2).$$
Since $f\circ g$ is one-to-one, $x_1=x_2$. So the converse of $g$ is a function, that is, $g$ is one-to-one.
:::

::: تمرین #x4-7-32 [محض]
Prove that the composition of two onto functions is an onto function.
--- راهنمایی 1
Suppose $g:X\to Y$ and $f:Y\to Z$ are both onto. Use part $iv$ of @st14.
--- پاسخ
Suppose $g:X\twoheadrightarrow Y$ and $f:Y\twoheadrightarrow Z$, that is, ${\mathcal{R}}(g)=Y$ and ${\mathcal{R}}(f)=Z$. Since $f$ is a relation from $Y$ to $Z$, we have ${\mathcal{D}}(f)\subseteq Y={\mathcal{R}}(g)$. So by part $iv$ of @st14
$${\mathcal{R}}(f\circ g)={\mathcal{R}}(f)=Z.$$
By @st17, $f\circ g$ is a function, and hence $f\circ g:X\twoheadrightarrow Z$ is an onto function.

(In terms of values: for $z\in Z$ there is a member $y\in Y$ with $f(y)=z$, and for this $y$ there is a member $x\in X$ with $g(x)=y$. So $(f\circ g)(x)=z$.)
:::

::: تمرین #x4-7-33 [محض]
Prove that if $f\circ g$ is an onto function, then $f$ is onto.
--- راهنمایی 1
Compare the range of $f\circ g$ with the range of $f$ (part $ii$ of @st14).
--- پاسخ
Suppose $g:X\to Y$, $f:Y\to Z$ and $f\circ g:X\twoheadrightarrow Z$ is onto, that is, ${\mathcal{R}}(f\circ g)=Z$. By part $ii$ of @st14 we have ${\mathcal{R}}(f\circ g)\subseteq{\mathcal{R}}(f)$, and since $f$ is a relation into $Z$, ${\mathcal{R}}(f)\subseteq Z$. So
$$Z={\mathcal{R}}(f\circ g)\subseteq{\mathcal{R}}(f)\subseteq Z$$
and by the axiom of extension ${\mathcal{R}}(f)=Z$, that is, $f$ is onto.
:::

::: تمرین #x4-7-34 [محض]
Let $X$ and $Y$ be two sets and $\{f_\gamma\}_{\gamma\in\Gamma}$ a family of functions from $X$ into $Y$. We define the relation $\sim$ on $X$ as follows:
$$x_1\sim x_2\Longleftrightarrow \forall\gamma(\gamma\in\Gamma\Rightarrow f_\gamma(x_1)=f_\gamma(x_2))$$
Prove that $\sim$ is an [[equivalence relation]] on $X$ and determine the [[equivalence class|equivalence classes]].
--- راهنمایی 1
The reflexivity, symmetry and transitivity of $\sim$ follow directly from the same properties of equality, for each $\gamma$ separately.
--- راهنمایی 2
The equivalence class of $x$ consists of all points at which all the $f_\gamma$ take the same values as they take at $x$. Write it using inverse images.
--- پاسخ
The functions $f_\gamma$ are defined on $X$, so $f_\gamma(x)$ makes sense for every $x\in X$.

Reflexive. For every $x\in X$ and every $\gamma\in\Gamma$ we have $f_\gamma(x)=f_\gamma(x)$. So $x\sim x$.

Symmetric. If $x_1\sim x_2$, then for every $\gamma\in\Gamma$ we have $f_\gamma(x_1)=f_\gamma(x_2)$, and hence $f_\gamma(x_2)=f_\gamma(x_1)$. So $x_2\sim x_1$.

Transitive. If $x_1\sim x_2$ and $x_2\sim x_3$, then for every $\gamma\in\Gamma$ we have $f_\gamma(x_1)=f_\gamma(x_2)=f_\gamma(x_3)$. So $x_1\sim x_3$.

Therefore $\sim$ is an equivalence relation on $X$. The equivalence class of each $x\in X$ is
$$[x]=\{x'\in X:\forall\gamma(\gamma\in\Gamma\Rightarrow f_\gamma(x')=f_\gamma(x))\}=\bigcap_{\gamma\in\Gamma}f_\gamma^{-1}(\{f_\gamma(x)\})$$
(for $\Gamma\neq\phi$). In other words, two points are equivalent if and only if none of the functions $f_\gamma$ can tell them apart. In the special case of a single function $f$, the classes are exactly the sets $f^{-1}(\{y\})$ for $y\in{\mathcal{R}}(f)$. In the case $\Gamma=\phi$ any two points are equivalent, and the only equivalence class is $X$ itself (if $X\neq\phi$).
:::

::: تمرین #x4-7-35 [محض]
Let $X$ be a set and $\{R_\gamma\}_{\gamma\in\Gamma}$ a family of equivalence relations on $X$. Prove that $\bigcap_{\gamma\in\Gamma}R_\gamma$ is an equivalence relation on $X$.
--- راهنمایی 1
The pair $(x,y)$ is in $\bigcap_{\gamma\in\Gamma}R_\gamma$ if and only if it is in all the $R_\gamma$. Apply each of the three properties to each $R_\gamma$ individually.
--- پاسخ
We assume $\Gamma\neq\phi$ and set $R=\bigcap_{\gamma\in\Gamma}R_\gamma$. Since every $R_\gamma\subseteq X\times X$, $R\subseteq X\times X$ is a relation on $X$.

Reflexive. For every $x\in X$ and every $\gamma$ we have $(x,x)\in R_\gamma$, because $R_\gamma$ is reflexive. So $(x,x)\in R$.

Symmetric. If $(x,y)\in R$, then for every $\gamma$ we have $(x,y)\in R_\gamma$, and since $R_\gamma$ is symmetric, $(y,x)\in R_\gamma$. So $(y,x)\in R$.

Transitive. If $(x,y),(y,z)\in R$, then for every $\gamma$ we have $(x,y),(y,z)\in R_\gamma$, and since $R_\gamma$ is transitive, $(x,z)\in R_\gamma$. So $(x,z)\in R$.

Therefore $R$ is an equivalence relation on $X$.
:::

::: حاشیه-آزاد
In fact $R$ equals the [[intersection]] of all the equivalence relations containing $S$.
:::

::: تمرین #x4-7-36 [محض]
Let $X$ be a set and $S$ a relation on $X$. Prove that there exists an equivalence relation $R$ on $X$ such that $S\subseteq R$ and, if $T$ is any equivalence relation on $X$ with $S\subseteq T$, then $R\subseteq T$. This equivalence relation $R$ is called ⟦ix-255⟧⟦/⟧ *the equivalence relation generated by $S$*.
--- راهنمایی 1
Is there at least one equivalence relation on $X$ that contains $S$? Think of $X\times X$.
--- راهنمایی 2
Consider the intersection of all equivalence relations containing $S$, and use @x4-7-35.
--- پاسخ
Let $\mathfrak{T}$ be the set of all equivalence relations $T$ on $X$ with $S\subseteq T$. This set exists, because it is a subset of ${\mathcal{P}}(X\times X)$ specified by a property. Moreover, $\mathfrak{T}$ is non-empty, because $X\times X$ is reflexive, symmetric and transitive, and since $S$ is a relation on $X$, $S\subseteq X\times X$. So $X\times X\in\mathfrak{T}$.

We set
$$R=\bigcap_{T\in\mathfrak{T}}T$$
(a family whose index set is $\mathfrak{T}$ itself). By @x4-7-35, $R$ is an equivalence relation on $X$. Since $S$ is a subset of every $T\in\mathfrak{T}$, $S\subseteq R$. Finally, if $T$ is an arbitrary equivalence relation on $X$ with $S\subseteq T$, then $T\in\mathfrak{T}$, and hence $R\subseteq T$.

So $R$ is the smallest equivalence relation containing $S$. By the axiom of extension such a relation is unique, because if $R'$ also has these two properties, then $R\subseteq R'$ and $R'\subseteq R$.
:::

::: تمرین #x4-7-37 [محض]
Let $X$ be a set. We define the relation $\sim$ on ${\mathcal{P}}(X)$ by
$$A\sim B\Longleftrightarrow A\Delta B=\{x_1,\ldots,x_n\}$$
for $A,B\in{\mathcal{P}}(X)$, where $n$ is an arithmetic number and the case $n=0$, that is, $A\Delta B=\phi$, is also allowed. Prove that $\sim$ is an equivalence relation on ${\mathcal{P}}(X)$.
--- راهنمایی 1
The expression “$A\Delta B=\{x_1,\ldots,x_n\}$” means that $A\Delta B$ is finite, and it includes the case $n=0$, that is, $A\Delta B=\phi$. Without this case $\sim$ would not be reflexive.
--- راهنمایی 2
For transitivity, prove that $A\Delta C\subseteq(A\Delta B)\cup(B\Delta C)$. Examine each $x\in A\setminus C$ according to whether or not it is in $B$.
--- پاسخ
The expression $A\Delta B=\{x_1,\ldots,x_n\}$ means that $A\Delta B$ is a finite set, that is, for some $n\in\mathbb{W}$ its members can be listed as $x_1,\ldots,x_n$. The case $n=0$ means $A\Delta B=\phi$. (Without the case $n=0$, $A\Delta A=\phi$ would show that $\sim$ is not reflexive.)

Reflexive. $A\Delta A=(A\setminus A)\cup(A\setminus A)=\phi$, which is finite. So $A\sim A$.

Symmetric. $A\Delta B=(A\setminus B)\cup(B\setminus A)=(B\setminus A)\cup(A\setminus B)=B\Delta A$. So if $A\sim B$, then $B\sim A$.

Transitive. First we show that $A\Delta C\subseteq(A\Delta B)\cup(B\Delta C)$. Suppose $x\in A\setminus C$. If $x\in B$, then $x\in B\setminus C\subseteq B\Delta C$, and if $x\notin B$, then $x\in A\setminus B\subseteq A\Delta B$. Similarly, if $x\in C\setminus A$, then in the case $x\in B$ we have $x\in B\setminus A\subseteq A\Delta B$, and in the case $x\notin B$ we have $x\in C\setminus B\subseteq B\Delta C$.

Now if $A\Delta B=\{x_1,\ldots,x_n\}$ and $B\Delta C=\{y_1,\ldots,y_m\}$, then $(A\Delta B)\cup(B\Delta C)=\{x_1,\ldots,x_n,y_1,\ldots,y_m\}$ is finite, and $A\Delta C$ is a subset of it. A subset of a finite set is finite, because its members are just those $x_i$ and $y_j$ that lie in it (with repetitions removed). So $A\Delta C$ is finite and $A\sim C$.

Therefore $\sim$ is an equivalence relation on ${\mathcal{P}}(X)$.
:::

::: تمرین #x4-7-38 [محض]
Let $(X,<_1)$ and $(Y,<_2)$ be two strictly [[ordered set|ordered sets]]. On $X\times Y$ we define the relation $\prec$ by
$$(x,y)\prec(z,w)\Longleftrightarrow \left(x<_1z \vee (x=z\wedge y<_2w)\right)$$
for every $(x,y),(z,w)\in X\times Y$. Is $\prec$ a strict order relation on $X\times Y$?
--- راهنمایی 1
This is the “dictionary” order: first compare the first coordinates, and only if they are equal move on to the second coordinates. Check irreflexivity and transitivity.
--- راهنمایی 2
For transitivity, assuming $(x,y)\prec(z,w)$ and $(z,w)\prec(u,v)$, four cases arise, depending on which disjunct of the “or” holds in each of the two inequalities.
--- پاسخ
Yes. Recall that a strict order relation means a relation that is irreflexive and transitive.

Irreflexive. If $(x,y)\prec(x,y)$, then $x<_1x$ or $y<_2y$, both of which are impossible, since $<_1$ and $<_2$ are irreflexive.

Transitive. Suppose $(x,y)\prec(z,w)$ and $(z,w)\prec(u,v)$. We have four cases.

If $x<_1z$ and $z<_1u$, then by the transitivity of $<_1$ we have $x<_1u$.

If $x<_1z$ and $z=u$, then $x<_1u$.

If $x=z$ and $z<_1u$, then $x<_1u$.

If $x=z$, $y<_2w$, $z=u$ and $w<_2v$, then $x=u$, and by the transitivity of $<_2$ we have $y<_2v$.

In the first three cases $(x,y)\prec(u,v)$ because $x<_1u$, and in the fourth case because $x=u\wedge y<_2v$. So $\prec$ is transitive, and hence $(X\times Y,\prec)$ is a strictly ordered set. (This order is called the lexicographic or dictionary order.)
:::

::: حاشیه-آزاد
The function $f(x)=\sin x$ is not one-to-one. If we used it in this exercise instead of a one-to-one function, which property of a [[partial order]] would be lost?
:::

::: تمرین #x4-7-39 [محض]
Let $(Y,\leq)$ be a partially ordered set and $f:X\to Y$ a one-to-one function. We define the relation $\preceq$ on $X$ by
$$x_1\preceq x_2\Longleftrightarrow f(x_1)\leq f(x_2)$$
for every $x_1,x_2\in X$. Prove that $(X,\preceq)$ is a partially ordered set.
--- راهنمایی 1
The reflexivity and transitivity of $\preceq$ follow directly from the same properties of $\leq$. For anti-symmetry, use the fact that $f$ is one-to-one.
--- راهنمایی 2
From $x_1\preceq x_2$ and $x_2\preceq x_1$ only $f(x_1)=f(x_2)$ follows. What property of $f$ is needed to reach $x_1=x_2$?
--- پاسخ
We check the three conditions of a partial order. The assumption that $f$ is one-to-one is needed only for anti-symmetry. Without it, $\preceq$ is only reflexive and transitive.

Reflexive. For every $x\in X$ we have $f(x)\leq f(x)$, because $\leq$ is reflexive. So $x\preceq x$.

Transitive. If $x_1\preceq x_2$ and $x_2\preceq x_3$, then $f(x_1)\leq f(x_2)$ and $f(x_2)\leq f(x_3)$, and by the transitivity of $\leq$ we have $f(x_1)\leq f(x_3)$, that is, $x_1\preceq x_3$.

Anti-symmetric. If $x_1\preceq x_2$ and $x_2\preceq x_1$, then $f(x_1)\leq f(x_2)$ and $f(x_2)\leq f(x_1)$, and by the anti-symmetry of $\leq$ we have $f(x_1)=f(x_2)$. Since $f$ is one-to-one, it follows that $x_1=x_2$.

The assumption of one-to-oneness is needed. Let $X=\{1,2\}$, $Y=\{0\}$ with the order $0\leq0$, and $f(1)=f(2)=0$. Then $1\preceq2$ and $2\preceq1$ but $1\neq2$. So $\preceq$ is not anti-symmetric.

Compare also with @x4-7-34: in general $x_1\preceq x_2\wedge x_2\preceq x_1$ is an equivalence relation on $X$, and $\preceq$ induces a partial order on its classes.
:::

# Chapter 5 · Numbers II

## 5.1 Introduction



::: حاشیه-آزاد
Around three thousand years before Christ, the Babylonians used the sexagesimal system of notation to record numbers in their financial transactions; it was a place-value system without a place for zero.
:::

In this chapter we return once again to the beautiful subject of constructing numbers. What we did in Chapter 3 enabled us to construct the arithmetic numbers and the operations of addition and multiplication on them. But does the work end there? It is true that numbers were originally *created*, or *discovered*, for counting, but having operations between them is something we cannot avoid, and this will give rise to algebraic equations.

What seems to be the case is that humankind first discovered the [[natural numbers]] and then, in order to write them more simply, was forced to create the symbol 0. But, as we have pointed out before, equations such as $x+5=2$, $5x=2$, $x^2=2$ and $x^2=-1$ alert us to the existence of other numbers.

Our intuitive understanding of a negative number is something that makes up for a kind of *shortfall* in calculations. But how can we make this intuitive understanding precise and define negative numbers properly? It also seems that we can simply construct fractional numbers by dividing an integer by a natural number, and obtain their *decimal representation* with purely or mixed repeating digits. But will the job really be done as simply as that?

::: حاشیه-آزاد
Around one thousand four hundred years before Christ, the Chinese used a decimal system of notation for numbers in which zero was not used.
:::

Moreover, it seems that numbers with non-repeating decimal representations can be regarded as irrational numbers, and so, by adding them to the rational numbers, the [[set]] of real numbers will take shape. But the matter is not that simple. We have never allowed an object or a concept to enter the treasury of mathematics uninvited, and now too we must take care that the strength and security of this treasury is preserved.

As for the complex numbers, we might also settle the matter by adding $\sqrt{-1}$ to the real numbers, but we must see how this undertaking will acquire the necessary rigour.

In this chapter we shall pursue the task of constructing numbers, relying on the treasure $\mathbb{W}$ that Peano has entrusted to us, and we shall also *extend* the operations between numbers until we reach a *complete field* and an *algebraically closed field*.

## 5.2 Constructing the Integers



::: حاشیه-آزاد
In the year 628 AD, Brahmagupta wrote the book Brahmasphutasiddanta (The Opening of the Universe), which was on astronomy and mathematics. In this book he used zero and negative numbers, and he gives methods for solving quadratic equations, summing series and computing square roots. (**Brahmagupta** 598-670)
:::

The operation of subtraction makes our numbers expand, and so we shall be able to tackle newer questions. Our work in this section is not very hard. Let us see how we can define negative numbers. One might imagine that $-n$ could be regarded as the *inverse* of $n$, satisfying the relation $n+(-n)=-n+n=0$. But this definition is flawed, because we cannot define an object by means of a property of it. We are obliged first to define the object and then to prove its properties. This is the same problem we had in defining the [[ordered pair]], which we solved by means of the concept of a [[set]]. Now, to overcome our problem, we take help from the [[equivalence relation]]. That is why giving the definition of negative numbers has been delayed for so long. First let us prove a simple lemma together.

::: لم #st31
Suppose the relation $\simeq$ on $\mathbb{N}~\times~\mathbb{N}$ is defined by
$$(a,b)\simeq(c,d)\Longleftrightarrow a+d=b+c$$
Then $\simeq$ is an equivalence relation.
:::

::: اثبات @st31
It is obvious that this relation is well-defined. We prove the conditions of the definition of an equivalence relation.

$i$. $\simeq$ is [[reflexive]]. Let $(a,b)$ be an arbitrary element of $\mathbb{N}~\times~\mathbb{N}$. By the commutativity of addition in $\mathbb{N}$ we have $a+b=b+a$, and so, by the definition of $\simeq$, we conclude that $(a,b)\simeq(a,b)$.

$ii$. $\simeq$ is [[symmetric]]. Suppose $(a,b)\simeq(c,d)$. Then $a+d=b+c$ and so $c+b=d+a$. Consequently $(c,d)\simeq(a,b)$.

$iii$. $\simeq$ is [[transitive]]. Suppose $(a,b)\simeq(c,d)$ and $(c,d)\simeq(e,f)$. Then $a+d=b+c$ and $c+f=d+e$. Hence
$$a+f+c=a+d+e=b+c+e=b+e+c$$
and consequently $a+f=b+e$. Therefore $(a,b)\simeq(e,f)$.
:::

::: تعریف
The set of all [[equivalence class|equivalence classes]] under the equivalence relation $\simeq$ on $\mathbb{N}~\times\mathbb{N}$ defined in the lemma above is called the set of ⟦ix-256⟧⟦/⟧ *integer numbers* and is denoted by ⟦sym-63⟧⟦/⟧$\mathbb{Z}$. In other words, we can say $\mathbb{Z}~={\mathbb{N}\times\mathbb{N}\over\simeq}$.
:::

::: حاشیه-آزاد
The letter Z is taken from the German word Zahlen, meaning number.
:::

For a moment, let us suppose that we know the definition of a negative number. Then the equivalence class $[(a,b)]$ can be thought of as $a-b$. Now the definition of the equivalence relation above seems justified, because $a+d=b+c$ is the same as $a-b=c-d$.

We can extend the operation of addition to $\mathbb{Z}$.

::: تعریف
Let $[(a,b)]$ and $[(c,d)]$ be two arbitrary integers. Then the ⟦ix-257⟧⟦/⟧ *sum* of these two numbers, denoted by $[(a,b)]+[(c,d)]$, is defined to be $[(a+c,b+d)]$.
:::

::: حاشیه-آزاد
Around the year 700 AD, the mathematicians of the Maya civilisation introduced a symbol for zero in their number system.
:::

The first and most important issue is whether the operation of addition is well-defined.

::: قضیه #st32
The operation of addition on $\mathbb{Z}$ is well-defined.
:::

::: اثبات @st32
Suppose $[(a,b)]=[(x,y)]$ and $[(c,d)]=[(z,w)]$. Then $a+y=b+x$ and $c+w=d+z$. Hence
$$\begin{eqnarray*}(a+c)+(y+w)&=&(a+y)+(c+w)\\&=&(b+x)+(d+z)\\&=&(b+d)+(x+z).\end{eqnarray*}$$
Consequently $(a+c,b+d)\simeq(x+z,y+w)$, and so
$$[(a,b)]+[(c,d)]=[(x,y)]+[(z,w)].$$
:::

We can also extend the operation of multiplication to $\mathbb{Z}$.

::: تعریف
Let $[(a,b)]$ and $[(c,d)]$ be two arbitrary integers. Then the ⟦ix-258⟧⟦/⟧ *product* of these two numbers, denoted by $[(a,b)]\cdot[(c,d)]$, is defined to be $[(ac+bd,ad+bc)]$.
:::

Again, if we regard $[(a,b)]$ as $a-b$ and $[(c,d)]$ as $c-d$, we gain a suitable intuitive understanding of the definition of multiplication.

Clearly we must also show that the operation of multiplication is well-defined.

::: قضیه #st33
The operation of multiplication on $\mathbb{Z}$ is well-defined.
:::

::: حاشیه-آزاد
Around the year 1200 AD, the Chinese began to use a symbol for zero.
:::

::: اثبات @st33
Suppose $[(a,b)]=[(x,y)]$ and $[(c,d)]=[(z,w)]$. Then $a+y=b+x$ and $c+w=d+z$. Hence
$$\begin{eqnarray*} ac+cy&=&bc+cx,\\bd+dx&=&ad+dy,\\xw+cx&=&dx+xz,\\yz+dy&=&cy+yw.\end{eqnarray*}$$
Consequently
$$\begin{eqnarray*} &&ac+bd+xw+yz+cy+dx+cx+dy\\&=&ad+bc+xz+yw+cy+dx+cx+dy\end{eqnarray*}$$
and so
$$(ac+bd)+(xw+yz)=(ad+bc)+(xz+yw).$$
Therefore $(ac+bd,ad+bc)\simeq(xz+yw,xw+yz)$, and consequently
$$[(a,b)]\cdot[(c,d)]=[(x,y)]\cdot[(z,w)].$$
:::

Moreover, we can also define a less-than relation on $\mathbb{Z}$. First let us look at two simple lemmas together.

::: لم #st34
Let $a$, $b$ and $n$ be arbitrary arithmetic numbers with $a+n=b+n$. Then $a=b$.
:::

::: حاشیه-نقل‌قول
If a non-negative quantity is so small that it is less than any given positive number, then it certainly cannot be anything other than zero.
گوینده: Leonhard Euler
سال‌ها: 15 April 1707 – 18 Sept 1783
:::

::: اثبات @st34
We proceed by [[principle of mathematical induction|induction]] on $n$. For $n=0$ the claim is obvious, and for $n=1$ it was proved in @wproperties, part $v$. Now suppose the claim holds for $n$ and
$$a+(n+1)=b+(n+1).$$
Then we have $(a+n)+1=(b+n)+1$, and so, by the same theorem, we have $a+n=b+n$, from which the claim follows by the induction hypothesis.
:::

::: لم
Let $a$, $b$ and $n$ be arbitrary arithmetic numbers with $a+n<b+n$. Then $a<b$. $\square$
:::

::: تعریف
Let $[(a,b)]$ and $[(c,d)]$ be two arbitrary integers. We say that $[(a,b)]$ is ⟦ix-259⟧⟦/⟧ *less than* $[(c,d)]$, and we write
$$[(a,b)]<[(c,d)]$$
if $a+d<b+c$.
:::

::: قضیه #st35
The less-than relation on $\mathbb{Z}$ is well-defined.
:::

::: اثبات @st35
Suppose $[(a,b)]=[(x,y)]$, $[(c,d)]=[(z,w)]$ and $[(a,b)]<[(c,d)]$. Then $a+y=b+x$, $c+w=d+z$ and $a+d<b+c$. Hence
$$a+d+x+w<b+c+x+w=a+d+y+z,$$
and so $x+w<y+z$. Thus $[(x,y)]<[(z,w)]$.
:::

The set of [[natural numbers]] can be ⟦ix-260⟧⟦/⟧ *embedded* in the set of integers, meaning that there is a [[one-to-one]] [[function]] from $\mathbb{N}$ into $\mathbb{Z}$.

::: قضیه #st36
Let $\varphi:\mathbb{N}\to\mathbb{Z}$ be defined by $\varphi(n)=[(n,0)]$. Then $\varphi$ is a one-to-one function from $\mathbb{N}$ into $\mathbb{Z}$.
:::

::: اثبات @st36
That $\varphi$ is well-defined is obvious. To prove that the function $\varphi$ is one-to-one, suppose $\varphi(n)=\varphi(m)$. Then $[(n,0)]=[(m,0)]$, and so $(n,0)\simeq(m,0)$. Thus $n+0=0+m$. Consequently $n=m$.
:::

Such functions are usually called ⟦ix-261⟧⟦/⟧ *embeddings*, and the symbol ⟦sym-64⟧⟦/⟧$\hookrightarrow$ is used instead of $\to$. For example, we write $\varphi:\mathbb{N}\hookrightarrow\mathbb{Z}$. Because of the existence of this embedding, we may assume that $\mathbb{N}~\subseteq~\mathbb{Z}$.

::: لم #st37
Let $[(a,b)]$ be an integer. Then there is an arithmetic number $n$ such that $[(a,b)]=[(n,0)]$ or $[(a,b)]=[(0,n)]$.
:::

::: اثبات @st37
By the strong trichotomy principle for the less-than relation in $\mathbb{N}$, we have either $a<b$ or $a=b$ or $b<a$. If $a<b$, then we take $n$ such that $b=a+n$. Then $[(a,b)]=[(0,n)]$. If $a=b$, then we put $n=0$. Then $[(a,b)]=[(0,0)]=[(n,0)]$. And finally, if $b<a$, then we take $n$ such that $a=b+n$. Hence $[(a,b)]=[(n,0)]$.
:::

::: حاشیه-آزاد
Why are these two really representatives of $[(a,b)]$?
:::

Since an equivalence class is determined exactly by any one of its elements, instead of the symbol $[(a,b)]$ for an integer we may write any representative of the class $[(a,b)]$. We can always choose the representative $(a-b,0)$ in the case $b\leq a$, and the representative $(0,b-a)$ in the case $a<b$. In this way, instead of the symbol $[(a,b)]$, we use letters $n$, $m$ and the like to denote an integer variable. So instead of $[(a,0)]$ we write $a$, and instead of $[(0,a)]$ we write $-a$. For example,
$$[(2,5)]=[(0,5-2)]=[(0,3)]=-3$$
and
$$[(5,2)]=[(5-2,0)]=[(3,0)]=3.$$
From now on we denote integers simply by letters $n$, $m$ and the like instead of the symbol $[(a,b)]$. Some properties of $\mathbb{Z}$ are given in the following theorem, which can be proved easily.

::: قضیه
Let $k,\ell,m,n\in~\mathbb{Z}$ with $m\neq 0$ and $n>0$. Then

$i$. $k=\ell$ if and only if $k+m=\ell+m$;

$ii$. $k=\ell$ if and only if $km=\ell m$;

$iii$. $k<\ell$ if and only if $k+m<\ell+m$;

$iv$. $k<\ell$ if and only if $kn<\ell n$. $\square$
:::

::: حاشیه-آزاد
Be sure to prove these two theorems for yourself.
:::

The basic properties of $\mathbb{Z}$ given in the next theorem make $\mathbb{Z}$ what is called an ⟦ix-262⟧⟦/⟧ *integral domain*.

::: قضیه
For all $m,n,k\in~\mathbb{Z}$,

$i.$ $m+n$ is an integer;

$ii$. $mn$ is an integer;

$iii$. $(m+n)+k=m+(n+k)$;

$iv$. $(mn)k=m(nk)$;

$v$. $m+n=n+m$;

$vi$. $mn=nm$;

$vii$. $m(n+k)=mn+mk$;

$viii$. $m+0=0+m=m$;

$ix$. $m1=1m=m$;

$x$. $m+(-m)=-m+m=0$;

$xi$. if $mn=0$, then $m=0$ or $n=0$. $\square$
:::

Although $\mathbb{Z}$ has been constructed, we are still at the beginning of the road.

## 5.3 Constructing the Rational Numbers



::: حاشیه-آزاد
The Babylonians paid attention to the reciprocals of numbers, and also to approximations of irrational numbers (numbers that are not rational) such as $\sqrt2$ by rational numbers, long before the Greeks. The Egyptians, too, paid attention to approximating irrational numbers by rational numbers.
:::

Now that we have gained an experience, necessary though not sufficient, of constructing new objects with the help of an [[equivalence relation]], we put our ability to use this experience to the test by constructing the rational numbers. One can predict that, in line with what was done in the previous section, we should begin by defining an equivalence relation.

::: لم #st38
Suppose the relation $\simeq$ on $\mathbb{Z}~\times~(\mathbb{Z}\setminus\{0\})$ is defined by
$$(x,y)\simeq(z,w)\Longleftrightarrow xw=yz$$
Then $\simeq$ is an equivalence relation.
:::

::: اثبات @st38
It is obvious that this relation is well-defined. We prove the conditions of the definition of an equivalence relation.

$i$. $\simeq$ is [[reflexive]]. Let $(x,y)$ be an arbitrary element of $\mathbb{Z}~\times~(\mathbb{Z}\setminus\{0\})$. By the commutativity of multiplication in $\mathbb{Z}$ we have $xy=yx$, and so, by the definition of $\simeq$, we conclude that $(x,y)\simeq(x,y)$.

$ii$. $\simeq$ is [[symmetric]]. Suppose $(x,y)\simeq(z,w)$. Then $xw=yz$ and so $zy=wx$. Consequently $(z,w)\simeq(x,y)$.

$iii$. $\simeq$ is [[transitive]]. Suppose $(x,y)\simeq(z,w)$ and $(z,w)\simeq(u,v)$. Then $xw=yz$ and $zv=wu$. Now if $z=0$, then $x=u=0$, and so it is obvious that $(x,y)\simeq(u,v)$. But if $z\neq 0$, then, in view of $xvz=xwu=uyz$, we have $xv=uy$. Therefore $(x,y)\simeq(u,v)$.
:::

::: تعریف
The [[set]] of all [[equivalence class|equivalence classes]] under the equivalence relation $\simeq$ on $\mathbb{Z}~\times~(\mathbb{Z}\setminus\{0\})$ defined in the lemma above is called the set of ⟦ix-263⟧⟦/⟧ *rational numbers* and is denoted by ⟦sym-65⟧⟦/⟧$\mathbb{Q}$. In other words, we can say $\mathbb{Q}~={\mathbb{Z}~\times~(\mathbb{Z}\setminus\{0\})\over\simeq}$.
:::

::: حاشیه-آزاد
The letter Q is taken from the word Quotient.
:::

Note that in $[(x,y)]$ the number $x$ plays the role of the ⟦ix-264⟧⟦/⟧ *numerator* and the number $y$ the role of the ⟦ix-265⟧⟦/⟧ *denominator* of the fraction $\frac{x}y$, and that is why $y$ cannot be 0.

::: حاشیه-آزاد
With this definition, is the addition [[function]] on the rational numbers really an extension of the addition function on the [[integers]]?
:::

We can extend the operation of addition to $\mathbb{Q}$.

::: تعریف
Let $[(x,y)]$ and $[(z,w)]$ be two arbitrary rational numbers. Then the ⟦ix-266⟧⟦/⟧ *sum* of these two numbers, denoted by $[(x,y)]+[(z,w)]$, is defined to be $[(xw+zy,yw)]$.
:::

Again, the first and most important issue is whether the operation of addition is well-defined.

::: قضیه #st39
The operation of addition on $\mathbb{Q}$ is well-defined.
:::

::: اثبات @st39
Suppose $[(x,y)]=[(a,b)]$ and $[(z,w)]=[(c,d)]$. Then we have $xb=ya$ and $zd=wc$. Hence
$$\begin{eqnarray*} aydw&=&bxdw,\\ bydz&=&bycw.\end{eqnarray*}$$
Consequently $bdxw+bdyz=adyw+bcyw$, and so
$$[(xw+yz,yw)]=[(ad+bc,bd)].$$
Therefore $[(x,y)]+[(z,w)]=[(a,b)]+[(c,d)]$.
:::

::: حاشیه-آزاد
And with this definition, is the multiplication function on the rational numbers really an extension of the multiplication function on the integers?
:::

We can also extend the operation of multiplication to $\mathbb{Q}$.

::: تعریف
Let $[(x,y)]$ and $[(z,w)]$ be two arbitrary rational numbers. Then the ⟦ix-267⟧⟦/⟧ *product* of these two numbers, denoted by $[(x,y)]\cdot[(z,w)]$, is defined to be $[(xz,yw)]$.
:::

Clearly we must also show that the operation of multiplication is well-defined.

::: قضیه #st40
The operation of multiplication on $\mathbb{Q}$ is well-defined.
:::

::: اثبات @st40
Suppose $[(x,y)]=[(a,b)]$ and $[(z,w)]=[(c,d)]$. Then we have $xb=ya$ and $zd=wc$. Hence
$$acyw=bdxz.$$
and so $[(xz,yw)]=[(ac,bd)]$, and consequently
$$[(x,y)]\cdot[(z,w)]=[(a,b)]\cdot[(c,d)].$$
:::

Moreover, we can also define a less-than relation on $\mathbb{Q}$. Note that for $[(x,y)]$ there is always a representative $(x',y')$ with $y'>0$.

::: تعریف
Let $[(x,y)]$ and $[(z,w)]$ be two arbitrary rational numbers. We say that $[(x,y)]$ is ⟦ix-268⟧⟦/⟧ *less than* $[(z,w)]$, and we write
$$[(x,y)]<[(z,w)]$$
if $xw<yz$.
:::

::: قضیه #st41
The less-than relation on $\mathbb{Q}$ is well-defined.
:::

::: اثبات @st41
Suppose $[(x,y)]=[(a,b)]$, $[(z,w)]=[(c,d)]$ and $[(x,y)]<[(z,w)]$. Then $xb=ya$, $zd=wc$ and $xw<yz$. We may assume that $y,w,b,d>0$. Hence $bdxyw^2<bdy^2wz$, and consequently $ady^2w^2<bcy^2w^2$. Hence $ad<bc$. Thus $[(a,b)]<[(c,d)]$.
:::

::: حاشیه-آزاد
In fact, we have given the sign of the fraction to its numerator.
:::

Here, too, the set of integers can be embedded in the set of rational numbers.

::: قضیه #st42
Let $\varphi:\mathbb{Z}\hookrightarrow\mathbb{Q}$ be defined by $\varphi(x)=[(x,1)]$. Then $\varphi$ is a [[one-to-one]] function from $\mathbb{Z}$ into $\mathbb{Q}$.
:::

::: اثبات @st42
That $\varphi$ is well-defined is obvious. For its being one-to-one, suppose $\varphi(x)=\varphi(y)$. Then $[(x,1)]=[(y,1)]$, and so $(x,1)\simeq(y,1)$. Thus $x1=1y$. Consequently $x=y$.
:::

From now on we denote rational numbers simply by letters $r$, $s$ and the like instead of the symbol $[(x,y)]$. Some properties of $\mathbb{Q}$ are given in the following theorem, which can be proved easily.

::: قضیه
Let $p,q,r,s\in~\mathbb{Q}$ with $r\neq 0$ and $s>0$. Then

$i$. $p=q$ if and only if $p+r=q+r$;

$ii$. $p=q$ if and only if $pr=qr$;

$iii$. $p<q$ if and only if $p+r<q+r$;

$iv$. $p<q$ if and only if $ps<qs$. $\square$
:::

::: حاشیه-آزاد
Never accept these statements until you have proved them for yourself!
:::

The basic properties of $\mathbb{Q}$ given in the next theorem make $\mathbb{Q}$ what is called a ⟦ix-269⟧⟦/⟧ *field*.

::: قضیه
For all $r,s,t\in~\mathbb{Q}$,

$i.$ $r+s$ is a rational number;

$ii$. $rs$ is a rational number;

$iii$. $(r+s)+t=r+(s+t)$;

$iv$. $(rs)t=r(st)$;

$v$. $r+s=s+r$;

$vi$. $rs=sr$;

$vii$. $r(s+t)=rs+rt$;

$viii$. $r+0=0+r=r$;

$ix$. $r1=1r=r$;

$x$. $r+(-r)=-r+r=0$;

$xi$. if $r\neq 0$, then its ⟦ix-270⟧⟦/⟧ *inverse*, namely $r^{-1}$, exists in $\mathbb{Q}$, with $rr^{-1}=r^{-1}r=1$. $\square$
:::

::: حاشیه-آزاد
Prove that a number $x$ is rational if and only if its decimal representation is repeating.
:::

But what has been proved here guarantees something more than a field for $\mathbb{Q}$. In fact, $\mathbb{Q}$ is a field that is at the same time an [[ordered set]]. The structure created by the operations on $\mathbb{Q}$ is called an *algebraic structure*, and what is obtained from $\leq$ on $\mathbb{Q}$ gives it an *order structure*. When we deal with two different structures on one set, we are often interested in relating the two structures to each other in some way. If we do not do this, each of the structures is studied separately in a branch of mathematics, and so we do not gain much new information. But if those structures are related to each other, then we can talk about new problems and gain a better understanding of the set under discussion.

For example, $\mathbb{Q}$, with its algebraic structure, has problems concerning algebraic equations, and with its order structure it will bring problems such as determining the [[supremum]] and [[infimum]] of a set. But these two structures together give rise to *inequalities*, which is a topic other than algebraic and order problems.

What links these two structures together is the following definition.

::: تعریف
Let $(A,+,\cdot,\preceq)$ be a set together with two operations, addition and multiplication, that has the properties stated in the theorem above (that is, $A$ is a field), and in which an order structure $\preceq$ is also defined. Then we call $A$ an ⟦ix-271⟧⟦/⟧⟦ix-272⟧⟦/⟧ *ordered field* if it has the following two properties:

$i$. for all $a,b\in A$ with $a\preceq b$ and every $c\in A$, we have $a+c\preceq b+c$;

$ii$. for all $a,b\in A$ with $a\preceq b$ and every $c\in A$ with $0\preceq c$, we have $ac\preceq bc$.
:::

Note that what links being a field to being ordered are conditions in which both the operations and the order appear.

::: قضیه
$(\mathbb{Q},+,.,\leq)$ is an ordered field that obeys the trichotomy principle. $\square$
:::

Our alphabet is nearing completion. We have constructed $\mathbb{N}$, $\mathbb{W}$, $\mathbb{Z}$ and $\mathbb{Q}$. But as for the next set, namely $\mathbb{R}$, the job is not that simple.

## 5.4 Dedekind Cuts: Constructing the Real Numbers



::: حاشیه-نقل‌قول
Numbers are free creations of the human mind.
گوینده: Julius Wilhelm Richard Dedekind
سال‌ها: 6 Oct 1831 – 12 Feb 1916
:::

In this section we turn to constructing the real numbers. There are two different methods for constructing the real numbers. The first method draws on the concepts of analysis and on limits to construct the real numbers. Put informally, in this way the real numbers can be regarded as *approximately* the [[rational numbers]]. Of course, this way of putting it is not precise at all, and nothing is expected to be drawn from it, but at any rate one can imagine that the terminating or recurring decimal representations of rational numbers can *approximate* the real numbers. In this way the [[set]] of real numbers will be a set in which the rational numbers are *dense*. Since presenting the real numbers by this method requires specialised definitions that do not fit within the preliminaries we have provided so far, we pass over constructing the real numbers in this way.

In the second method, however, to construct the real numbers we make use of the *order structure* of the rational numbers. With this method we shall have no need for the concept of limit, and we can pursue it with the few prerequisites we have gathered in this book so far.

::: حاشیه-آزاد
In 1768 Lambert published his result on the irrationality of $\pi$. (**Johann Heinrich Lambert**, 26 Aug 1728 – 25 Sept 1777)
:::

At any rate, we are looking to construct a set of numbers that does not have the gap from which $\mathbb{Q}$ suffers, the lack of a [[supremum]] for sets bounded above. We know that $\mathbb{Q}$ is a [[field]] and that the operations work in it in the best possible way. We can add, subtract, multiply or divide its members, and it seems that we lack nothing as far as performing the basic operations is concerned. But solving algebraic equations in $\mathbb{Q}$ is not fully possible. For example, $x^2=2$ cannot be solved in $\mathbb{Q}$. One might imagine that this is the only weakness of $\mathbb{Q}$, and that by adding the roots of such polynomials with rational coefficients we could free $\mathbb{Q}$ of this weakness; but the weakness of $\mathbb{Q}$ is not limited to this little. For example, numbers such as $\pi$, of which, unfortunately or fortunately, there are not few at all, are not roots of such equations, and $\mathbb{Q}$ also has gaps because it lacks such numbers.

::: حاشیه-آزاد
The roots of such equations are called algebraic numbers. We shall see later that the set of algebraic numbers is truly negligible compared with the set of non-algebraic numbers.
:::

But how do we notice the lack of irrational numbers before we know them? One way of grasping the existence of a number such as $\sqrt2$ is to look at the equation $x^2=2$, in whose statement only rational numbers

appear, while its solution lies among the irrational numbers. But how shall we notice $\pi$? Another way of grasping the existence of $\sqrt2$ is to consider the set $\{x\in\mathbb{Q}:x^2<2\}$; this set too is introduced using rational numbers only, and yet it reminds us of the existence of the irrational number $\sqrt2$. Looking at the second way turned the creative mind of Dedekind towards *cuts*.

::: حاشیه-آزاد
In 1858 Dedekind found his rigorous method of defining irrational numbers by means of cuts. The idea came to him while he was thinking about how to teach calculus (differential and integral calculus).
:::

::: تعریف
A ⟦ix-273⟧⟦/⟧ *cut*, or *Dedekind cut*, of the rational numbers is a [[subset]] $C$ of $\mathbb{Q}$ such that

$i$. $\phi\neq C\neq~\mathbb{Q}$;

$ii$. if $p\in C$ and $q<p$, then $q\in C$;

$iii$. if $p\in C$, then there exists $p'\in C$ such that $p<p'$.
:::

By this definition, every cut [[partition|partitions]] the rational numbers into two sets, the cut itself and its [[complement]], where every member of the cut is less than every member of its complement. We call the cut the ⟦ix-274⟧⟦/⟧ *lower set* and its complement the ⟦ix-275⟧⟦/⟧ *upper set*.

::: تعریف
We call the set of all cuts of the rational numbers the set of ⟦ix-276⟧⟦/⟧ *real numbers* and denote it by ⟦sym-66⟧⟦/⟧$\mathbb{R}$.
:::

An order relation can be defined on $\mathbb{R}$ as follows.

::: تعریف
Let $C$ and $C'$ be two real numbers. We say that $C$ is *less than* $C'$, and write $C<C'$, if $C~ \subsetneqq ~C'$.
:::

The first question that arises is: is $\mathbb{Q}~\subseteq~\mathbb{R}$? And if this is really not so, can $\mathbb{Q}$ be embedded in $\mathbb{R}$?

::: قضیه #st43
For every rational number $r$, the set
$$C_r=\{p\in\mathbb{Q}:p<r\}$$
is a cut and hence a real number.
:::

::: حاشیه-آزاد
The real number $\hat{x}$ can be interpreted as $(-\infty,x)\cap\mathbb{Q}$. Interpret the results and concepts presented in this section for yourself in this way.
:::

::: اثبات @st43
We show that $C_r$ satisfies the three conditions of the definition of a cut.

$i$. $C_r$ is not empty, since $r-1\in C_r$. Also, $C_r$ is not equal to $\mathbb{Q}$, since $r\notin C_r$.

$ii$. Suppose $p\in C_r$ and also $q<p$. Then $q<p<r$, and hence $q<r$.

$iii$. Suppose $q\in C_r$. Then $\frac{q+r}2$ is a rational number with $q<\frac{q+r}2<r$, and hence $\frac{q+r}2\in C_r$.
:::

::: قضیه
Let $\varphi:\mathbb{Q}\hookrightarrow\mathbb{R}$ be defined by $\varphi(r)=C_r$. Then $\varphi$ is a [[one-to-one]] [[function]] on $\mathbb{Q}$ into $\mathbb{R}$. $\square$
:::

From now on we denote real numbers by $\hat{x}$, $\hat{y}$ and the like. Thus for $r\in~\mathbb{Q}$ we shall denote the real number $C_r$ by $\hat{r}$.

::: لم #st44
Let $r$ be an arbitrary rational number and $\hat{r}<\hat{x}$. Then $r\in\hat{x}$.
:::

::: اثبات @st44
We have $\hat{r}=\{p:p<r\}\subset\hat{x}$, and hence there is some $t\in\hat{x}$ with $t\notin\hat{r}$. Therefore $t\geq r$. If $t=r$, then there is nothing left to prove, and if $t>r$, then by the second condition for a cut we have $r\in\hat{x}$.
:::

::: قضیه #st45
The relation $<$ on the real numbers satisfies the strong trichotomy principle.
:::

::: اثبات @st45
For every $\hat{x}$ and $\hat{y}$ in $\mathbb{R}$, if $\hat{x}\neq\hat{y}$, then there exists a rational number $r$ such that $r\in\hat{x}\setminus\hat{y}$ or $r\in\hat{y}\setminus\hat{x}$. Suppose, for example, that $r\in\hat{x}\setminus\hat{y}$. Then for every $p\in\hat{y}$ we have $p\leq r$, since otherwise the second condition of the definition of a cut would give $r\in\hat{y}$. Now since $p\leq r$ and $r\in\hat{x}$, by the second condition of the definition of a cut we have $p\in\hat{x}$. Hence $\hat{y}\subseteq\hat{x}$, and since $\hat{y}\neq\hat{x}$, we get $\hat{y}\subset\hat{x}$ and consequently $\hat{y}<\hat{x}$. In the same way, $r\in\hat{y}\setminus\hat{x}$ implies that $\hat{x}<\hat{y}$.
:::

::: تعریف
We call a real number $\hat{x}$ ⟦ix-277⟧⟦/⟧ *positive* if $\hat{0}<\hat{x}$, and ⟦ix-278⟧⟦/⟧ *negative* if $\hat{x}<\hat{0}$.
:::

We can extend the operation of addition to $\mathbb{R}$.

::: حاشیه-آزاد
Prove that addition on the real numbers is an extension of addition on the rational numbers.
:::

::: تعریف
Let $\hat{x}$ and $\hat{y}$ be two arbitrary real numbers. Then the ⟦ix-279⟧⟦/⟧ *sum* of these two numbers, denoted by $\hat{x}+\hat{y}$, is defined to be the set
$$\{r\in\mathbb{Q}:\exists p\exists q(p\in\hat{x}\wedge q\in\hat{y}\wedge r<p+q)\}$$
This is how the sum is defined.
:::

Before well-definedness, the first and most important question is whether the operation of addition is closed.

::: قضیه #st46
The operation of addition on $\mathbb{R}$ is closed.
:::

::: اثبات @st46
Let $\hat{x}$ and $\hat{y}$ be two real numbers. We must show that $\hat{x}+\hat{y}$ is a cut.

$i$. Since $\hat{x}$ and $\hat{y}$ are non-empty, there exist some $p$ in $\hat{x}$ and some $q$ in $\hat{y}$, and since $p+q-1<p+q$, we get $p+q-1\in\hat{x}+\hat{y}$. Hence $\hat{x}+\hat{y}$ is non-empty. Also, since $\hat{x}\neq~\mathbb{Q}$ and $\hat{y}\neq~\mathbb{Q}$, there is some $r$ with $r\notin\hat{x}$ and some $s$ with $s\notin\hat{y}$, and by the second condition of the definition of a cut, for every $t\in\hat{x}$ we have $t<r$ and for every $u\in\hat{y}$ we have $u<s$. Therefore $r+s>t+u$ for every $t\in\hat{x}$ and every $u\in\hat{y}$. Consequently $r+s\notin\hat{x}+\hat{y}$. So $\hat{x}+\hat{y}\neq~\mathbb{Q}$.

$ii$. Suppose $r\in\hat{x}+\hat{y}$ and $s<r$. By the definition of addition, there are a member $p$ of $\hat{x}$ and a member $q$ of $\hat{y}$ such that $r<p+q$, and hence $s<p+q$. Therefore $s\in\hat{x}+\hat{y}$.

$iii$. Suppose $r\in\hat{x}+\hat{y}$. By the definition of addition, there are a member $p$ of $\hat{x}$ and a member $q$ of $\hat{y}$ such that $r<p+q$. By the third condition for a cut, applied to $\hat{x}$, there is a member $p'$ of $\hat{x}$ such that $p<p'$. Therefore $p+q<p'+q$, and hence $p+q\in\hat{x}+\hat{y}$. Consequently we have found the member $p+q$ of $\hat{x}+\hat{y}$ with $r<p+q$.
:::

::: نتیجه #st47
$\hat{x}+\hat{y}=\{p+q:p\in\hat{x}\wedge q\in\hat{y}\}$.
:::

::: حاشیه-نقل‌قول
Algebra is generous; she often gives more than is asked of her.
گوینده: Jean Le Rond d'Alembert
سال‌ها: 17 Nov 1717 – 29 Oct 1783
:::

::: اثبات @st47
By the proof of part $iii$ of the theorem above, we have
$$\{p+q:p\in\hat{x}\wedge q\in\hat{y}\}\subseteq\{r\in\mathbb{Q}:\exists p\exists q(p\in\hat{x} \wedge q\in\hat{y}\wedge r<p+q)\}\hspace{.3cm}(*)$$
Conversely, if $r\in\hat{x}+\hat{y}$, then there exist some $p$ in $\hat{x}$ and some $q$ in $\hat{y}$ such that $r<p+q$, and consequently $r-p<q\in\hat{y}$. Therefore the second condition of the definition of a cut gives $r-p\in\hat{y}$. So $r=p+(r-p)$, where $p\in\hat{x}$ and $r-p\in\hat{y}$. Hence
$$\{r\in\mathbb{Q}:\exists p\exists q(p\in\hat{x} \wedge q\in\hat{y}\wedge r<p+q)\}\subseteq\{p+q:p\in\hat{x}\wedge q\in\hat{y}\}\hspace{.2cm}(**)$$
Now $(*)$, $(**)$ and the [[axiom of extension]] give the result.
:::

The corollary above makes computing the sum of two real numbers easier, and so we can easily prove that addition is well-defined.

::: قضیه #st48
The operation of addition on $\mathbb{R}$ is well-defined.
:::

::: اثبات @st48
Let $\hat{x}$, $\hat{y}$, $\hat{z}$ and $\hat{w}$ be real numbers with $\hat{x}=\hat{z}$ and $\hat{y}=\hat{w}$. We have
$$\begin{eqnarray*} \hat{x}+\hat{y}&=&\{p+q:p\in\hat{x}\wedge q\in\hat{y}\}\\ &=&\{p+q:p\in\hat{z}\wedge q\in\hat{w}\}\\&=&\hat{z}+\hat{w}. \end{eqnarray*}$$
:::

The following theorem can also be proved easily.

::: قضیه
Let $\hat{x}$, $\hat{y}$ and $\hat{z}$ be three arbitrary real numbers. Then

$i$. $(\hat{x}+\hat{y})+\hat{z}=\hat{x}+(\hat{y}+\hat{z})$;

$ii$. $\hat{x}+\hat{0}=\hat{0}+\hat{x}=\hat{x}$;

$iii$. $\hat{x}+\hat{y}=\hat{y}+\hat{x}$;

$iv$. for all rational $r$ and $s$, $\hat{r}+\hat{s}=\widehat{r+s}$. $\square$
:::

::: حاشیه-آزاد
If we take the interpretation $(-\infty,x)\cap\mathbb{Q}$ for $\hat{x}$, how can we find the definition of $-\hat{x}$?
:::

::: قضیه #st49
For every real number $\hat{x}$, there exists a real number $-\hat{x}$ such that
:::

$$\hat{x}+(-\hat{x})=-\hat{x}+\hat{x}=\hat{0}.$$

::: اثبات @st49
We define $-\hat{x}$ by
$$-\hat{x}=\{q\in\mathbb{Q}:\forall p(p\in\hat{x}\Rightarrow p+q<0)\}$$
First we show that $-\hat{x}$ is a cut.

$i$. Since $\hat{x}\neq~\mathbb{Q}$, there is some rational $r$ with $r\notin\hat{x}$. Hence for every $p\in\hat{x}$ we have $p<r$, or equivalently $-r<-p$. Consequently $-r\in-\hat{x}$. Therefore $-\hat{x}$ is non-empty. Also, for every $p\in\hat{x}$ we have $p+(-p)=0$. Hence $-p\notin-\hat{x}$, and consequently $-\hat{x}\neq~\mathbb{Q}$.

$ii$. Suppose $q\in-\hat{x}$ and $r<q$. Then for every $p\in\hat{x}$ we have $r+p<q+p<0$. Therefore $r\in-\hat{x}$.

$iii$. Suppose $q\in-\hat{x}$. Then for every $p\in\hat{x}$ we have $q+p<0$. Now suppose, for a contradiction, that there exists some $p$ in $\hat{x}$ such that for every rational $r>0$ we have $p+q+r\geq 0$. By the third condition in the definition of a cut, applied to $\hat{x}$, there exists a member $s$ of $\hat{x}$ such that $p<s$. Taking $r=s-p$, we have $r>0$, and hence $p+r=s\in\hat{x}$, which contradicts our assumption. So for every $p\in\hat{x}$ there exists a rational number $r>0$ such that $p+q+r<0$. Therefore we have found $q+r\in-\hat{x}$ with $q<q+r$.

Now we show that $\hat{x}+(-\hat{x})=\hat{0}$. If $r\in\hat{x}+(-\hat{x})$, then there exist some $p$ in $\hat{x}$ and some $q$ in $-\hat{x}$ such that $r=p+q<0$, and hence $\hat{x}+(-\hat{x})\subseteq\hat{0}$.

Conversely, if $s\in\hat{0}$ and $p\in\hat{x}$ are arbitrary, then $s-p\in~\mathbb{Q}$ and $p+(s-p)=s<0$ imply that $s-p\in-\hat{x}$. Therefore $s=p+(s-p)\in\hat{x}+(-\hat{x})$, and hence $\hat{0}\subseteq\hat{x}+(-\hat{x})$. Now the axiom of extension gives $\hat{x}+(-\hat{x})=\hat{0}$, and since addition is commutative we have $-\hat{x}+\hat{x}=\hat{0}$.
:::

::: لم #st50
$-(-\hat{x})=\hat{x}$.
:::

::: حاشیه-آزاد
Prove that for every non-zero real number $\hat{x}$ we always have $\hat0<\hat{x}^2$.
:::

::: اثبات @st50
Since $-\hat{x}$ is the negative of $\hat{x}$ and also $-(-\hat{x})$ is the negative of $-\hat{x}$, we have
$$\hat{x}+(-\hat{x})=\hat{0}=-(-\hat{x})+(-\hat{x}),$$
and hence
$$\hat{x}+\hat{0}=\hat{x}+(-\hat{x})+\hat{x}=-(-\hat{x})+(-\hat{x})+\hat{x}=-(-\hat{x})+\hat{0}.$$
Therefore the result holds.
:::

::: لم #st51
$\hat{0}<\hat{x}$ if and only if $-\hat{x}<\hat{0}$.
:::

::: حاشیه-نقل‌قول
[In a letter to Bessel] We must admit with humility that, while number is purely a product of our minds, space has a reality outside our minds, so that we cannot completely prescribe its properties a priori.
گوینده: Johann Carl Friedrich Gauss
سال‌ها: 30 April 1777 – 23 Feb 1855
:::

::: اثبات @st51
Suppose $\hat{0}<\hat{x}$. Then $0\in\hat{x}$, and hence there is some $p\in\hat{x}$ with $p>0$. Now suppose, for a contradiction, that $-\hat{x}\geq\hat{0}$. Then there is some $q\in-\hat{x}$ with $q>-p$. Hence $q+p>0$, and consequently $\hat{x}+(-\hat{x})>\hat{0}$, which is a contradiction.

Conversely, suppose $-\hat{x}<\hat{0}$. Then there is a rational number $q$ with $q<0$ such that for every $p\in-\hat{x}$ we have $p<q$. Therefore $-q<-p$, and hence $q-p<0$, which will imply $-q\in\hat{x}$. But $0<-q\in\hat{x}$, by the second condition of the definition of a cut, implies that $0\in\hat{x}$, and hence $\hat{0}<\hat{x}$.
:::

::: نتیجه
$-\hat{0}=\hat{0}$. $\square$
:::

::: لم #st52
$-(\hat{x}+\hat{y})=-\hat{x}+(-\hat{y})$.
:::

::: اثبات @st52
We have
$$-\hat{x}+(-\hat{y})=\{r+s:r\in-\hat{x}\wedge s\in-\hat{y}\}.$$
Hence for every $r\in-\hat{x}$ and every $p\in\hat{x}$ we have $r+p<0$, and for every $s\in-\hat{y}$ and every $q\in\hat{y}$ we also have $s+q<0$. Therefore for every $(p+q)\in\hat{x}+\hat{y}$ we have $r+s+p+q<0$, and consequently
$$\begin{eqnarray*}-\hat{x}+(-\hat{y})&=&\{r+s:r\in-\hat{x}\wedge s\in-\hat{y}\\&&\wedge\forall p\forall q((p\in\hat{x}\wedge q\in\hat{y})\Rightarrow r+s+p+q<0\}.\end{eqnarray*}$$
We also have
$$\begin{eqnarray*}&&-(\hat{x}+\hat{y})\\ &=&\{t\in\mathbb{Q}:\forall p\forall q((p\in\hat{x}\wedge q\in\hat{y})\Rightarrow t+(p+q)<0)\}.\end{eqnarray*}$$
And since for every $r\in-\hat{x}$, $s\in-\hat{y}$, $p\in\hat{x}$ and $q\in\hat{y}$ we have $(r+s)+(p+q)<0$, it follows that $r+s\in-(\hat{x}+\hat{y})$. Consequently
$$-\hat{x}+(-\hat{y})\subseteq -(\hat{x}+\hat{y})\hspace{1cm}(*)$$
Conversely, suppose $t\in-(\hat{x}+\hat{y})$. Then $t+(p+q)<0$ for every $p\in\hat{x}$ and every $q\in\hat{y}$. Also $t+(p+q)<\frac{t+(p+q)}2<0$. Hence $\frac{t+(p+q)}2-p+p<0$ for every $p\in\hat{x}$ and every $q\in\hat{y}$. Therefore $\frac{t+(p+q)}2-p\in\hat{x}$. In the same way, $\frac{t+(p+q)}2-q\in-\hat{y}$. But we have $t=\frac{t+(p+q)}2-p+\frac{t+(p+q)}2-q$, and hence $t\in-\hat{x}+(-\hat{y})$. Consequently
$$-(\hat{x}+\hat{y})\subseteq-\hat{x}+(-\hat{y})\hspace{1cm}(**)$$
Now $(*)$, $(**)$ and the axiom of extension give the result.
:::

::: حاشیه-آزاد
Are the definitions we give for numbers and the operations between them the only possible definitions?
:::

We now turn to extending the definition of the operation of multiplication to $\mathbb{R}$. We do this in two stages. First we define multiplication for positive real numbers.

::: تعریف
Let $\hat{x}$ and $\hat{y}$ be two arbitrary positive real numbers. Then the ⟦ix-280⟧⟦/⟧ *product* of these two numbers, denoted by $\hat{x}\cdot\hat{y}$, is defined to be the set
$$\{r\in\mathbb{Q}:\exists p\exists q(0<p\in\hat{x}\wedge 0<q\in\hat{y}\wedge r<pq)\}$$
This is how the product is defined.
:::

We often write $\hat{x}\hat{y}$ instead of $\hat{x}\cdot\hat{y}$.

Before well-definedness, the first and most important question is whether the operation of multiplication is closed. For now we settle this matter for the positive numbers, whose product we have defined.

::: قضیه #st53
The operation of multiplication on the set of positive real numbers is closed.
:::

::: اثبات @st53
Let $\hat{x}$ and $\hat{y}$ be two positive real numbers. We show that $\hat{x}\hat{y}$ is a cut.

$i$. Since $\hat{x},\hat{y}>\hat{0}$, there exist some $p$ in $\hat{x}$ and some $q$ in $\hat{y}$ with $p>0$ and $q>0$. Therefore $pq>0$, and hence $\hat{x}\hat{y}\neq\phi$. Also, since $\hat{x},\hat{y}\neq~\mathbb{Q}$, there exist some $r\in~\mathbb{Q}$ and some $s\in~\mathbb{Q}$ with $r\notin\hat{x}$ and $s\notin\hat{y}$. Hence $rs\notin\hat{x}\hat{y}$, and consequently $\hat{x}\hat{y}\neq~\mathbb{Q}$.

$ii$. Suppose $r\in\hat{x}\hat{y}$. Then there exist some $p$ in $\hat{x}$ and some $q$ in $\hat{y}$ such that $r<pq$. If $s<r$, then $s<pq$, and hence $s\in\hat{x}\hat{y}$.

$iii$. Suppose $r\in\hat{x}\hat{y}$. Then there exist some $p$ in $\hat{x}$ and some $q$ in $\hat{y}$ such that $r<pq$. Now by the third condition of the definition of a cut, applied to $\hat{x}$, there exists a member $s$ of $\hat{x}$ such that $p<s$, and for the same reason there exists a member $t$ of $\hat{y}$ such that $q<t$. Hence $r<pq<st$, and consequently we have found $pq\in\hat{x}\hat{y}$ with $r<pq$.

So far we have shown that $\hat{x}\hat{y}$ is a cut. It remains to show that $\hat{x}\hat{y}$ is positive. Since $\hat{0}<\hat{x}$, we have $0\in\hat{x}$, and hence by the third condition of the definition of a cut, applied to $\hat{x}$, there exists a member $p$ of $\hat{x}$ such that $0<p$. For the same reason there exists a member $q$ of $\hat{y}$ such that $0<q$. Therefore $0<\frac{pq}2\in\hat{x}\hat{y}$, and hence $\hat{x}\hat{y}\neq\hat{0}$. On the other hand, for every $r\in\hat{x}$ and every $s\in\hat{y}$ with $r>0$ and $s>0$ we have $rs>0$, and hence $\hat{0}\subseteq\hat{x}\hat{y}$. So $\hat{0}<\hat{x}\hat{y}$.
:::

Now we extend the operation of multiplication to the whole of $\mathbb{R}$ as follows.

::: تعریف
Let $\hat{x}$ and $\hat{y}$ be two arbitrary real numbers. Then the ⟦ix-281⟧⟦/⟧ *product* of these two numbers, denoted by $\hat{x}\cdot\hat{y}$, is defined by the formula
$$\hat{x}\cdot\hat{y} = \left\{ \begin{array}{lcr}\hat{0} & \hspace{.5cm} \hat{x}=\hat{0}\vee\hat{y}=\hat{0}\\ -(-\hat{x})\hat{y} & \hspace{.5cm} \hat{x}<\hat{0}\wedge\hat{0}<\hat{y}\\ -(\hat{x}(-\hat{y})) & \hspace{.5cm} \hat{0}<\hat{x}\wedge\hat{y}<\hat{0}\\ (-\hat{x})(-\hat{y}) & \hspace{.5cm} \hat{x}<\hat{0}\wedge\hat{y}<\hat{0}\\ \end{array}\right. \hspace{1cm}$$
This is how the product is defined.
:::

::: حاشیه-آزاد
Prove that multiplication of real numbers is an extension of multiplication of rational numbers.
:::

With this definition the following corollary can easily be proved.

::: نتیجه
The operation of multiplication on the set of real numbers is closed. $\square$
:::

Now, since multiplication of rational numbers is commutative and associative, we have

::: قضیه
The operation of multiplication on the set of real numbers is commutative and associative. $\square$
:::

::: لم
For any two rational numbers $r$ and $s$ we have $\hat{r}\hat{s}=\widehat{rs}$. $\square$
:::

::: حاشیه-آزاد
Is this $\hat1$ the same one that we knew before?
:::

::: قضیه #st54
The number $\hat{1}$ is the identity element for multiplication on $\mathbb{R}$; in other words, for every $\hat{x}\in~\mathbb{R}$ we have $\hat{x}\hat{1}=\hat{1}\hat{x}=\hat{x}$.
:::

::: اثبات @st54
First suppose that $\hat{x}>\hat{0}$. Then
$$\hat{x}\hat{1}=\{r\in\mathbb{Q}:\exists p\exists q(0<p\in\hat{x}\wedge 0<q\in\hat{1}\wedge r<pq)\}.$$
Now if $t\in\hat{x}\hat{1}$, then there are some $p$ in $\hat{x}$ and some $q$ in $\hat{1}$ such that $p>0$, $q>0$ and $t<pq<p\in\hat{x}$. Hence $t\in\hat{x}$.

Conversely, if $t\in\hat{x}$, then there is some $q$ in $\hat{x}$ with $t<q$, and we may assume that $q>0$. But we have $t<\frac{t+q}2<q$ and $\frac{t+q}{2q}<1$. So $t<q(\frac{t+q}{2q})$, and hence $t\in\hat{x}\hat{1}$. And by the axiom of extension we have $\hat{x}\hat{1}=\hat{x}$.

Now suppose $\hat{x}=\hat{0}$. Clearly $\hat{0}\hat{1}=\hat{0}$. Also, if $\hat{x}<\hat{0}$, then
$$\hat{x}\hat{1}=-((-\hat{x})\hat{1})=-(-\hat{x})=\hat{x}.$$
:::

::: قضیه #st55
For every real number $\hat{x}$,
:::

$$\hat{x}\neq\hat{0}\Longleftrightarrow\exists\hat{y}(\hat{y}\in\mathbb{R} \wedge\hat{x}\hat{y}=\hat{1}).$$

::: حاشیه-آزاد
Thus, by this theorem, it is proved that every non-zero real number has an inverse. Prove that the inverse, as a function, is an extension of the inverse function on the rational numbers.
:::

::: اثبات @st55
Clearly, if $\hat{x}=\hat{0}$, then for every $\hat{y}\in~\mathbb{R}$ we have $\hat{x}\hat{y}=\hat{0}$, and hence the result holds.

Conversely, suppose $\hat{x}\neq\hat{0}$. If $\hat{x}>\hat{0}$, then we put
$$\hat{y}=\{s\in\mathbb{Q}:\exists p\exists q(p>0\wedge0<q\in\hat{x}\wedge pq<1\wedge s<p)\}.$$
First we show that $\hat{y}$ is a cut.

$i$. Since $\hat{x}>\hat{0}$, we have $0\in\hat{x}$, and hence there is some $q$ in $\hat{x}$ with $q>0$, and we may assume that $q<1$. Now taking $p=1$, we have $p,q>0$, $q\in\hat{x}$, $pq=q<1$ and $0<p$. Therefore $0\in\hat{y}$, and hence $\hat{y}\neq\phi$. On the other hand, $q^{-1}\notin\hat{y}$. For if, for a contradiction, this were not so, then there would have to exist some $p$ with $q^{-1}<p<q^{-1}$, which is impossible.

$ii$. Suppose $s\in\hat{y}$ and $t<s$. Then there exist $p>0$ and also $0<q\in\hat{x}$ such that $s<p<q^{-1}$. Hence $t<p<q^{-1}$, and consequently $t\in\hat{y}$.

$iii$. Suppose $s\in\hat{y}$. Then there exist $p>0$ and $0<q\in\hat{x}$ such that $s<p<q^{-1}$. Now we have $s<\frac{s+p}2<p<q^{-1}$, and consequently we have found $\frac{s+p}2$ in $\hat{y}$, which is greater than $s$.

Hence it is proved that $\hat{y}$ is a real number. It suffices to show that $\hat{y}\hat{x}=\hat{1}$. For every $s\in\hat{y}$ we know that there exist $p>0$ and $0<q\in\hat{x}$ such that $s<p<q^{-1}$, and hence $sq<pq<1$. Therefore
$$\begin{eqnarray*}\hat{y}\hat{x}&=&\{r\in\mathbb{Q}:\exists p\exists q\exists s\\&&(p>0\wedge(0<q\in\hat{x} \wedge s\in\mathbb{Q}\wedge r<sq<pq<1))\}\\&=&\{r\in\mathbb{Q}:r<1\}\\&=&\hat{1}.\end{eqnarray*}$$
The only thing that remains is to prove the result for the case $\hat{x}<\hat{0}$. But in this case $-\hat{x}>\hat{0}$, and hence there exists some $\hat{y}$ with $(-\hat{x})\hat{y}=\hat{1}$. So $\hat{x}(-\hat{y})=-\hat{x}\hat{y}=(-\hat{x})\hat{y}=\hat{1}$.
:::

The only thing that remains for $\mathbb{R}$ to be a field is to prove the distributivity of multiplication over addition. To do this we need the following lemma.

::: لم #st56
Suppose $p\in\hat{x}$, $q\in\hat{y}$ and $p,q>0$. Then $pq\in\hat{x}\hat{y}$.
:::

::: اثبات @st56
There exists some $r$ in $\hat{x}$ with $p<r$, and hence $pq<rq$. Therefore $pq\in\hat{x}\hat{y}$.
:::

::: قضیه #st57
In the set of real numbers, the operation of multiplication is distributive over addition; in other words, for all real $\hat{x}$, $\hat{y}$ and $\hat{z}$,
:::

$$\hat{x}(\hat{y}+\hat{z})=\hat{x}\hat{y}+\hat{x}\hat{z}.$$

::: حاشیه-آزاد
State the difference-of-two-squares identity and prove it directly.
:::

::: حاشیه-آزاد
*Is there really no simpler way to construct the real numbers and prove their properties?*
:::

::: حاشیه-آزاد
*Who would have thought this would be so exhausting?*
:::

::: اثبات @st57
We give the proof in six cases.

**Case 1.** Suppose $\hat{x},\hat{y}+\hat{z}>\hat{0}$. Then $\hat{y}$ or $\hat{z}$ is positive. We have
$$\hat{x}(\hat{y}+\hat{z})=\{t:\exists p\exists s(0<p\in\hat{x}\wedge 0<s\in\hat{y}+\hat{z}\wedge t<ps)\}.$$

$i$. If $\hat{y}$ and $\hat{z}$ are both positive, then for $s\in\hat{y}+\hat{z}$ we can write $s=q+r$, where $q\in\hat{y}$, $r\in\hat{z}$ and $q,r>0$. Hence we have
$$\begin{eqnarray*}&&\hat{x}(\hat{y}+\hat{z})=\{t:\exists p\exists q\exists r\\ &&(0<p\in\hat{x}\wedge 0<q\in\hat{y}\wedge 0<r\in\hat{z}\wedge t<p(q+r)=pq+pr)\}.\end{eqnarray*}$$
On the other hand,
$$\begin{eqnarray*}\hat{x}\hat{y}+\hat{x}\hat{z}&=&\{t:\exists u\exists v(u\in\hat{x}\hat{y}\wedge v\in\hat{x}\hat{z} \wedge t<u+v)\}\\ &=&\{t:\exists p\exists p'\exists q\exists r\\ &&(0<p,p'\in\hat{x}\wedge q\in\hat{y}\wedge r\in\hat{z}\wedge t<pq+p'r)\}.\end{eqnarray*}$$
Hence
$$\hat{x}(\hat{y}+\hat{z})\subseteq\hat{x}\hat{y}+\hat{x}\hat{z}\hspace{1cm}(*)$$
Conversely, suppose $0<p,p'\in\hat{x}$. Then
$$pq+p'r=p(q+\frac{p'}p r)=p'(\frac{p}{p'} q+r).$$
But $\frac{p'}p\leq 1$ or $\frac{p}{p'}\leq1$, and hence $\frac{p}{p'}q\in\hat{y}$ or $\frac{p'}p r\in\hat{z}$. Therefore
$$\hat{x}\hat{y}+\hat{x}\hat{z}\subseteq\hat{x}(\hat{y}+\hat{z})\hspace{1cm}(**),$$
and, as usual, $(*)$, $(**)$ and the axiom of extension give the result.

$ii$. Without loss of generality, suppose $\hat{y}>\hat{0}$ and $\hat{z}\leq\hat{0}$. Then we have
$$\hat{x}(\hat{y}+\hat{z})=\{t:\exists p\exists s(0<p\in\hat{x}\wedge 0<s\in\hat{y}+\hat{z}\wedge t<ps)\}.$$
Now we can write $s=q-r$, where $0<q\in\hat{y}$, $-r\in\hat{z}$ and $r>0$. Hence
$$\begin{eqnarray*}&&\hat{x}(\hat{y}+\hat{z})=\{t:\exists p\exists q\exists r\\&&(0<p\in\hat{x}\wedge 0<q\in\hat{y}\wedge 0>-r\in\hat{z}\wedge t<p(q-r)=pq-pr)\}.\end{eqnarray*}$$
On the other hand, we have
$$\begin{eqnarray*}\hat{x}\hat{y}+\hat{x}\hat{z}&=&\hat{x}\hat{y}-\hat{x}(-\hat{z})\\&=& \{t:\exists p\exists q(p\in\hat{x}\hat{y}\wedge q\in\hat{x}(-\hat{z})\wedge t<p-q)\},\end{eqnarray*}$$
and we can write $p=su$ and $q=rv$, where $s\in\hat{x}$, $u\in\hat{y}$, $r\in\hat{x}$ and $v\in-\hat{z}$. Hence
$$\begin{eqnarray*}\hat{x}\hat{y}+\hat{x}\hat{z}&=&\hat{x}\hat{y}-\hat{x}(-\hat{z})\\&=&\{t:\exists s \exists u\exists r\exists v\\&&(s\in\hat{x}\wedge u\in\hat{y}\wedge r\in\hat{x}\wedge v\in-\hat{z}\wedge t<su-rv)\}.\end{eqnarray*}$$
Hence $(*)$ holds again.

Also, as we said in $i$, either $\frac{r}s<1$ or $\frac{s}r<1$. Therefore $\frac{s}r u\in\hat{y}$ or $\frac{r}s v\in-\hat{z}$. Hence $su-rv=s(u-\frac{r}s v)=r(\frac{s}r u-v)$, and one of these two lies in $\hat{x}(\hat{y}+\hat{z})$. So $(**)$ also holds again, and the axiom of extension will give the result.

**Case 2.** Suppose $\hat{x}>\hat{0}$ and $\hat{y}+\hat{z}<\hat{0}$. Then
$$\begin{eqnarray*} \hat{x}(\hat{y}+\hat{z})&=&-(\hat{x}(-(\hat{y}+\hat{z})))\\ &=&-(\hat{x}(-\hat{y}-\hat{z}))\\&=&-(-\hat{x}\hat{y}-\hat{x}\hat{z})\\&=&\hat{x}\hat{y}+\hat{x}\hat{z}.\end{eqnarray*}$$
**Case 3.** Suppose $\hat{x}<\hat{0}$ and $\hat{y}+\hat{z}>\hat{0}$. Then
$$\begin{eqnarray*} \hat{x}(\hat{y}+\hat{z})&=&-(-\hat{x}(\hat{y}+\hat{z}))\\ &=&-(-\hat{x}\hat{y}-\hat{x}\hat{z})\\&=&\hat{x}\hat{y}+\hat{x}\hat{z}.\end{eqnarray*}$$
**Case 4.** Suppose $\hat{x}<\hat{0}$ and $\hat{y}+\hat{z}<\hat{0}$. Then
$$\begin{eqnarray*} \hat{x}(\hat{y}+\hat{z})&=&(-\hat{x})(-(\hat{y}+\hat{z}))\\ &=&(-\hat{x})(-\hat{y}-\hat{z})\\&=&(-\hat{x})(-\hat{y})+(-\hat{x})(-\hat{z})\\ &=&-(\hat{x}(-\hat{y})+\hat{x}(-\hat{z}))\\&=&-(-(\hat{x}\hat{y}+\hat{x}\hat{z}))\\&=&\hat{x}\hat{y}+\hat{x}\hat{z}.\end{eqnarray*}$$
**Case 5.** Suppose $\hat{y}+\hat{z}=\hat{0}$. Then $\hat{z}=-\hat{y}$, and we have $\hat{x}(\hat{y}+\hat{z})=\hat{x}\hat{0}=\hat{0}$ and $\hat{x}\hat{y}+\hat{x}\hat{z}=\hat{x}\hat{y}+\hat{x}(-\hat{y})=\hat{x}\hat{y}-\hat{x}\hat{y}=\hat{0}$. So the result holds.

**Case 6.** Suppose $\hat{x}=\hat{0}$. Then
$$\hat{x}(\hat{y}+\hat{z})=\hat{0}(\hat{y}+\hat{z})=\hat{0}= \hat{0}\hat{y}+\hat{0}\hat{z}=\hat{x}\hat{y}+\hat{x}\hat{z}.$$
:::

What we have proved so far shows that $\mathbb{R}$ is an [[ordered field]]. We saw that $\mathbb{Q}$ is an ordered field too. So what is all this trouble for? Have we merely constructed a new set that has the same property as the previous one? In fact $\mathbb{R}$ is much more than this. $\mathbb{R}$ is a *complete* ordered field. Not being complete counts as the greatest gap in $\mathbb{Q}$, and $\mathbb{R}$ is free of this gap. This is the enormous difference between $\mathbb{R}$ and $\mathbb{Q}$.

::: مثال
The set
$$\{r\in\mathbb{Q}:r^2<2\}$$
is a non-empty subset of $\mathbb{Q}$, bounded above, that has no supremum (why?). Hence the ordered field $\mathbb{Q}$ is not complete.
:::

::: حاشیه-آزاد
And hence every non-empty subset of $\mathbb{R}$ that is bounded below has an [[infimum]]. (Why?)
:::

::: قضیه #st58
Every non-empty subset of $\mathbb{R}$ that is bounded above has a supremum.
:::

::: حاشیه-آزاد
This theorem is known as the ⟦ix-327⟧⟦/⟧ *axiom of completeness*. We stress once again that an axiom cannot be proved; rather, another axiom can be put in its place.
:::

::: اثبات @st58
Let $A$ be a non-empty subset of the real numbers of which $\hat{u}$ is an [[upper bound]]. We claim that $\hat{\alpha}=\bigcup_{\hat{x}\in A}\hat{x}$ is the supremum of $A$. First we must show that $\hat{\alpha}\in~\mathbb{R}$. To this end we prove the three conditions of the definition of a cut.

$i$. Let $\widehat{x_0}$ be a fixed member of $A$. Since $\widehat{x_0}\neq\phi$, there is some $p$ with $p\in\widehat{x_0}$, and hence $p\in\widehat{x_0}\subseteq\bigcup_{\hat{x}\in A}\hat{x}=\hat{\alpha}$. So $\hat{\alpha}$ is non-empty. Also, since $\hat{u}$ is a cut, $\hat{u}\neq~\mathbb{Q}$, and hence there is some $q$ with $q\notin\hat{u}$. Now for every $\hat{x}\in A$ we have $\hat{x}\subseteq\hat{u}$, and hence $q\notin\hat{x}$. So $q\notin\hat{\alpha}$, and consequently $\hat{\alpha}\neq~\mathbb{Q}$.

$ii$. Suppose $p\in\hat{\alpha}$ and $q<p$. Then there exists some $\widehat{x_0}$ in $A$ with $p\in\widehat{x_0}$, and hence $q\in\widehat{x_0}\subseteq\hat{\alpha}$.

$iii$. Suppose $p\in\hat{\alpha}$. Then there exists some $\widehat{x_0}$ in $A$ with $p\in\widehat{x_0}$. Since $\widehat{x_0}$ is a cut, by the third condition of the definition of a cut there exists a member $q$ of $\widehat{x_0}$ such that $p<q$. But $\widehat{x_0}\subseteq\hat{\alpha}$, and hence we have found the member $q$ of $\hat{\alpha}$ with $p<q$.

Therefore $\hat{\alpha}$ is a cut and hence a real number. Now we show that $\hat{\alpha}=\sup A$.

First, for every $\hat{x}$ in $A$ we have $\hat{x}\subseteq\hat{\alpha}$, and hence $\hat{x}\leq\hat{\alpha}$. Therefore $\hat{\alpha}$ is an upper bound for $A$.

Second, if $\hat{y}<\hat{\alpha}$, then there is some $p$ with $p\in\hat{\alpha}$ but $p\notin\hat{y}$. Since $p\in\hat{\alpha}$, there exists some $\widehat{x_0}$ in $A$ with $p\in\widehat{x_0}$, and since $p\notin\hat{y}$, we get $\hat{y}<\hat{p}$. Hence $\hat{y}<\hat{p}<\widehat{x_0}$. Therefore $\hat{y}$ cannot be an upper bound of $A$, and hence $\hat{\alpha}$ is the least upper bound of $A$.
:::

::: حاشیه-آزاد
In 1572 Bombelli published the first three parts of his book entitled *Algebra*. He was the first to give rules for calculations with complex numbers. (**Rafael Bombelli**, Jan 1526 – 1572)
:::

Although $\mathbb{R}$ is complete, the equation $x^2=-1$ still has no solution in this set. What shall we do about this new problem?

## 5.5 Constructing the Complex Numbers



To find a new [[set]] in which the equation $x^2=-1$ has a solution, one method is to add to $\mathbb{R}$ a new object that is a root of this equation and see how the operations must be defined. Although we shall show later that our method in this section leads to the same result, we shall nevertheless not use that method to construct our new numbers. If that method is used, everything rests on an assumption, and in fact the existence of $\sqrt{-1}$ has to be assumed in some way. What is done here, however, is not to assume the existence of $\sqrt{-1}$; rather, it can in a sense be regarded as the *discovery* of $\sqrt{-1}$ among the points of the plane.

::: حاشیه-آزاد
In 1707 de Moivre used trigonometric [[function|functions]] for the polar representation of a complex number ⟦sym-68⟧⟦/⟧$z=x+{\mathrm{i}}y$ in the form $r\mbox{cis}\theta$. (**Abraham de Moivre**, 26 May 1667 – 27 Nov 1754)
:::

If we wish to give a picture of the sets of numbers we have constructed so far, we can represent the natural, arithmetic and [[integers|integer]] numbers by points next to one another, at equal distances, on paper. In this way the set of [[rational numbers]] will be like a line full of gaps: between any two rational points there is another rational point, but between any two rational points there will also be irrational points. Hence the [[real numbers]] can be regarded as a continuous line, free of the gaps present in the set of rational numbers. We cannot expect anything from this line in finding a solution of the equation $x^2=-1$, since for every real $x$ it can easily be shown that $x^2\geq 0$, and hence $x^2$ cannot equal $-1$. So what is to be done? We must step beyond the real number line, and the first place to search for $\sqrt{-1}$ is the plane.

::: تعریف
We call the set
$$\mathbb{R}^2=\mathbb{R}\times\mathbb{R}=\{(x,y):x,y\in\mathbb{R}\}$$
the ⟦ix-282⟧⟦/⟧ *Euclidean plane*, and each of its members a ⟦ix-283⟧⟦/⟧ *point* of this plane.
:::

As soon as we say that we want to regard the points of the plane as numbers, what we need are operations between these numbers.

::: تعریف
Let $(x,y)$ and $(u,v)$ be two arbitrary points of the Euclidean plane. The ⟦ix-284⟧⟦/⟧ *sum* of these two points, denoted by $(x,y)+(u,v)$, is defined to be $(x+u,y+v)$. Also, the ⟦ix-285⟧⟦/⟧ *product* of these two points, denoted by $(x,y)\cdot(u,v)$, is defined to be $(xu-yv,xv+yu)$.
:::

The definition of addition is predictable, but why did we define multiplication in this way? A little later we shall see that this is the only way to define multiplication.

::: حاشیه-آزاد
In other words, the new addition and multiplication must be extensions of the previous addition and multiplication.
:::

What we expect of the definition of addition and multiplication is that they satisfy all 11 [[field]] properties, and moreover that the addition and multiplication functions be extensions of the definitions of addition and multiplication on the real numbers. Let us say more about this last sentence. If we represent the points of the Euclidean plane by two mutually perpendicular lines whose horizontal line is the set of real numbers itself, then we can say that $\mathbb{R}$ is a [[subset]] of the Euclidean plane, since $\mathbb{R}$ can be embedded in $\mathbb{R}^2$ by $x\hookrightarrow(x,0)$. Therefore we expect that if the sum of two real numbers $x$ and $u$ was previously $x+u$, then now too the sum of their corresponding points, namely $(x,0)$ and $(u,0)$, should be equal to the point corresponding to $x+u$, that is, to $(x+u,0)$. We also expect $(x,0)\cdot(u,0)$ to be equal to $(xu,0)$. Thus we expect 13 properties of the new addition and multiplication. Fortunately, these 13 properties all hold for this addition and multiplication.

::: قضیه
Let $(x,y)$, $(u,v)$ and $(r,s)$ be three arbitrary points of the Euclidean plane. Then

$i$. $(x,y)+(u,v)$ is also a point of the plane (closure of addition);

$ii$. $((x,y)+(u,v))+(r,s)=(x,y)+((u,v)+(r,s))$ (associativity of addition);

$iii$. $(x,y)+(0,0)=(0,0)+(x,y)=(x,y)$ (existence of an identity element for addition);

$iv$. $(x,y)+(-x,-y)=(-x,-y)+(x,y)=(0,0)$ (existence of a negative for every element);

$v$. $(x,y)+(u,v)=(u,v)+(x,y)$ (commutativity of addition);

$vi$. $(x,y)\cdot(u,v)$ is also a point of the plane (closure of multiplication);

$vii$. $((x,y)\cdot(u,v))\cdot(r,s)=(x,y)\cdot((u,v)\cdot(r,s))$ (associativity of multiplication);

$viii$. $(x,y)\cdot(1,0)=(1,0)\cdot(x,y)=(x,y)$ (existence of an identity element for multiplication);

$ix$. $(x,y)\cdot(\frac{x}{x^2+y^2},\frac{-y}{x^2+y^2})=(\frac{x}{x^2+y^2},\frac{-y}{x^2+y^2})\cdot(x,y)=(1,0)$, provided that $(x,y)\neq(0,0)$ (existence of an inverse for every non-zero element);

$x$. $(x,y)\cdot(u,v)=(u,v)\cdot(x,y)$ (commutativity of multiplication);

$xi$. $(x,y)\cdot((u,v)+(r,s))=(x,y)\cdot(u,v)+(x,y)\cdot(r,s)$ (distributivity of multiplication over addition);

$xii$. $(x,0)+(u,0)=(x+u,0)$ for all $x,u\in~\mathbb{R}$;

$xiii$. $(x,0)\cdot(u,0)=(xu,0)$ for all $x,u\in~\mathbb{R}$. $\square$
:::

::: حاشیه-آزاد
And so you must prove them!
:::

These results are easily proved using the properties of the real numbers.

::: تعریف
We call the set of points of the plane, together with the addition and multiplication defined above, the field of ⟦ix-286⟧⟦/⟧ *complex numbers* and denote it by ⟦sym-67⟧⟦/⟧$\mathbb{C}$.
:::

We adopt the convention that $x$ and $(x,0)$ are the same, and hence $\mathbb{R}~\subseteq~\mathbb{C}$. Now consider the number $(0,1)$. We have
$$(0,1)^2=(0,1)\cdot(0,1)=(0-1,0-0)=(-1,0)=-1.$$
Therefore we have managed to find a solution of the equation $x^2=-1$.

::: تعریف
We call the complex number $(0,1)$ the ⟦ix-287⟧⟦/⟧ *imaginary unit* and denote it by $\mathrm{i}$.
:::

::: حاشیه-آزاد
Note the difference between $i$ and $\mathrm{i}$. From now on we shall use $\mathrm{i}$ only for the imaginary unit.
:::

::: حاشیه-آزاد
*Life is complex. It has both a real part and an imaginary part!*
:::

Let $z=(x,y)$ be an arbitrary complex number. Then we can write
$$z=(x,y)=(x,0)+(0,y)=(x,0)+(0,1)(y,0)=x+{\mathrm{i}}y.$$
Hence the complex number $z=(x,y)$ can also be represented in the form $z=x+{\mathrm{i}}y$. In this representation we call $x$ the ⟦ix-288⟧⟦/⟧ *real part* and $y$ the ⟦ix-289⟧⟦/⟧ *imaginary part* of the number $z$. This representation is more tangible for us, because with it we have no need to memorise the definitions of addition and multiplication. We can write the numbers in this form, carry out the calculations in the usual way, and treat $\mathrm{i}$ as a parameter with ${\mathrm{i}}^2=-1$. For example, for $z=(x,y)$ and $w=(u,v)$ we have
$$z\cdot w=(x+{\mathrm{i}}y)(u+{\mathrm{i}}v)=xu+{\mathrm{i}}xv+{\mathrm{i}}yu+{\mathrm{i}}^2yv=(xu-yv)+{\mathrm{i}}(xv+yu).$$
This justifies the definition of multiplication and removes its complexity.

Had we wanted to construct the set $\mathbb{C}$ by adding $\mathrm{i}$ to $\mathbb{R}$, we would have had to *assume* that ${\mathrm{i}}^2=-1$ and then add $\mathrm{i}$ to $\mathbb{R}$. But since we want addition and multiplication to be closed, we would also have had to put ${\mathrm{i}}y$ and $x+{\mathrm{i}}y$ into this new set. Hence the set $\{x+{\mathrm{i}}y:x,y\in\mathbb{R}\}$ would have been obtained, and the result would have been no different. But the first way of constructing it is safer.

What we have done so far is to obtain a new set in which we are sure that the equation $x^2=-1$ has a solution. But now we have new equations, and the question is whether these new equations with complex coefficients have roots in $\mathbb{C}$, or whether we are forced to construct a new set, and how far we must continue doing this. Fortunately the following theorem puts our minds at rest.

::: حاشیه-آزاد
In 1746 d'Alembert developed the theory of complex numbers further and made the first serious attempt to prove the fundamental theorem of algebra.
:::

::: قضیه «Fundamental theorem of algebra»
Every equation of the form
$$a_0+a_1z+\ldots+a_nz^n=0,$$
where $a_0$, $a_1$, $\ldots$, $a_n$ are complex and $n\in~\mathbb{N}$, has at least one root in $\mathbb{C}$. $\square$
:::

With what we have learnt, we cannot prove this theorem here. A consequence of this theorem is that every equation of the above form has $n$ *not necessarily distinct* roots in $\mathbb{C}$, since as soon as the existence of one root $z_0$ has been proved, dividing the left-hand side by $z-z_0$ leads to an equation of degree $n-1$, and hence an inductive proof shows that the equation has $n$ roots. This property of $\mathbb{C}$ is often expressed by saying that *the field $\mathbb{C}$ is algebraically closed*. But what can be said about order on $\mathbb{C}$?

::: قضیه #st59
There is no order relation $\preceq$ on $\mathbb{C}$ that makes $(\mathbb{C},+,\cdot,\preceq)$ an [[ordered field]].
:::

::: اثبات @st59
Suppose, for a contradiction, that such an order relation exists. Then ${\mathrm{i}\preceq 0}$ or ${\mathrm{i}=0}$ or $0\preceq{\mathrm{i}}$. But ${\mathrm{i}\neq0}$, since ${\mathrm{i}=(0,1)}$ and $0=(0,0)$.

If ${\mathrm{i}\preceq 0}$, then by the first condition of the definition of ordered fields ${\mathrm{i}-{\mathrm{i}}\preceq 0-{\mathrm{i}}}$, and hence $0\preceq-{\mathrm{i}}$. Consequently, by the second condition of the definition of ordered fields, we have $0\preceq(-{\mathrm{i})(-{\mathrm{i})={\mathrm{i}^2=-1}}}$. And if $0\preceq{\mathrm{i}}$, then for a similar reason we have $0\preceq{\mathrm{i}^2=-1}$.

So in either case we have $0\preceq -1$. Therefore $1\preceq 0$, and hence $1(-1)\preceq 0(-1)$. So $-1\preceq 0$, and consequently $0\preceq 1$. Now by the anti-symmetry of $\preceq$ we have $1=0$, which is a contradiction.
:::

::: حاشیه-آزاد
Nevertheless, there are many orders that make $\mathbb{C}$ an [[ordered set]].
:::

::: حاشیه-آزاد
In 1751 Euler published his theory of logarithms of complex numbers.
:::

So we have gained something (being algebraically closed) and lost something (being ordered). At any rate, nothing can be done about it. Each of $\mathbb{R}$ and $\mathbb{C}$ has strengths that matter to us. The question may arise whether we can turn ordered triples, ordered quadruples and so on into fields. Unfortunately, the answer is negative. The only case that is somewhat good is that of ordered quadruples. The set of these elements has an addition and a multiplication with all the field properties except commutativity of multiplication, and discussing them is beyond the scope of this book.

## 5.6 Exercises



::: تمرین #x5-6-1 [محض]
Prove that $7-(9-5)=3$, where $m-n$ means $m+(-n)$.
--- راهنمایی 1
The natural number $n$ is $[(n,0)]$ and $-n$ is $[(0,n)]$; read the subtraction $m-n$ as $m+(-n)$. Then work with the definition of addition in $\mathbb{Z}$ and the definition of the relation $\simeq$.
--- راهنمایی 2
First show that $9-5=[(9,5)]=[(4,0)]=4$. Then compute $7+(-4)$.
--- پاسخ
By the convention following @st37, the number $n$ is $[(n,0)]$, $-n$ is $[(0,n)]$, and $m-n$ means $m+(-n)$.

First we compute the bracket. By the definition of addition in $\mathbb{Z}$,
$$9-5=[(9,0)]+[(0,5)]=[(9+0,0+5)]=[(9,5)].$$
Since $9+0=5+4$ in $\mathbb{N}$, we have $(9,5)\simeq(4,0)$, so $9-5=[(4,0)]=4$. Consequently $-(9-5)=-4=[(0,4)]$.

Now
$$7-(9-5)=[(7,0)]+[(0,4)]=[(7+0,0+4)]=[(7,4)].$$
Since $7+0=4+3$, we have $(7,4)\simeq(3,0)$, and therefore $7-(9-5)=[(3,0)]=3$.
:::

::: تمرین #x5-6-2 [محض]
Let $a$, $b$, $c$ and $d$ be [[integers]] with $b,d\neq0$. Prove that $\frac{a}b+\frac{c}d=\frac{ad+bc}{bd}$.
--- راهنمایی 1
The fraction $\frac{a}b$ (with $a,b\in\mathbb{Z}$ and $b\neq0$) is the rational number $[(a,b)]$. Write down the definition of addition in $\mathbb{Q}$.
--- پاسخ
Let $a,c\in\mathbb{Z}$ and $b,d\in\mathbb{Z}\setminus\{0\}$, and let $\frac{a}b$ denote the rational number $[(a,b)]$. First note that $bd\neq0$, because by property $xi$ of the integral domain $\mathbb{Z}$, if $bd=0$ then $b=0$ or $d=0$. So $\frac{ad+bc}{bd}$ is a rational number. Now, by the definition of addition in $\mathbb{Q}$ and the commutativity of multiplication in $\mathbb{Z}$,
$$\frac{a}b+\frac{c}d=[(a,b)]+[(c,d)]=[(ad+cb,bd)]=[(ad+bc,bd)]=\frac{ad+bc}{bd}.$$
By @st39 the result does not depend on the choice of representatives.

The same statement holds for arbitrary elements $a$, $b$, $c$, $d$ of any field (for instance $\mathbb{Q}$ or $\mathbb{R}$) with $b,d\neq0$, if $\frac{a}b$ is read as $ab^{-1}$. Note that $(bd)(b^{-1}d^{-1})=(bb^{-1})(dd^{-1})=1$, so by the uniqueness of inverses $(bd)^{-1}=b^{-1}d^{-1}$. Hence $ab^{-1}=ab^{-1}(dd^{-1})=(ad)(bd)^{-1}$ and likewise $cd^{-1}=(bc)(bd)^{-1}$. Distributivity now gives
$$\frac{a}b+\frac{c}d=(ad)(bd)^{-1}+(bc)(bd)^{-1}=(ad+bc)(bd)^{-1}=\frac{ad+bc}{bd}.$$
:::

::: تمرین #x5-6-3 [محض]
Prove that $(a^2-b^2)(c^2-d^2)\leq(ac-bd)^2$. State and prove the necessary and sufficient condition for equality to hold.
--- راهنمایی 1
Expand and simplify the difference $(ac-bd)^2-(a^2-b^2)(c^2-d^2)$.
--- راهنمایی 2
The result is a square. Remember that the square of every real number is non-negative, and only the square of zero is zero.
--- پاسخ
Let $a,b,c,d\in\mathbb{R}$. We have
$$\begin{aligned}(ac-bd)^2-(a^2-b^2)(c^2-d^2)&=(a^2c^2-2abcd+b^2d^2)-(a^2c^2-a^2d^2-b^2c^2+b^2d^2)\\&=a^2d^2-2abcd+b^2c^2\\&=(ad-bc)^2.\end{aligned}$$
The square of every real number is non-negative (if $t\neq0$ then $t^2>0$, and $0^2=0$). So $(ac-bd)^2-(a^2-b^2)(c^2-d^2)\geq0$, and adding $(a^2-b^2)(c^2-d^2)$ to both sides gives the required inequality.

The condition for equality. Equality holds if and only if $(ad-bc)^2=0$. If $ad-bc\neq0$ then $(ad-bc)^2>0$, and if $ad-bc=0$ then $(ad-bc)^2=0$. So the necessary and sufficient condition for equality is $ad=bc$.
:::

::: تمرین #x5-6-4 [محض]
Let $A$ be a non-empty bounded [[subset]] of the [[real numbers]]. Prove that every lower bound of $A$ is less than or equal to every [[upper bound]] of $A$. Deduce that $\inf(A)\leq\sup(A)$.
--- راهنمایی 1
Take a lower bound $\ell$ and an upper bound $u$. Since $A$ is non-empty, pick an element $a$ of it and compare $a$ with $\ell$ and with $u$.
--- پاسخ
Note that the inequality need not be strict. For example, for $A=\{1\}$ the number $1$ is both a lower bound and an upper bound.

Let $\ell$ be a lower bound and $u$ an upper bound of $A$. Since $A$ is non-empty, there is an element $a\in A$. By the definition of a lower bound $\ell\leq a$, and by the definition of an upper bound $a\leq u$. Since $\leq$ is transitive, $\ell\leq u$.

Now $A$ is non-empty and bounded above, so by @st58 it has a supremum. Also $A$ is non-empty and bounded below, and since $\mathbb{R}$ is complete, by @st25 it has an infimum. The number $\inf(A)$ is a lower bound and the number $\sup(A)$ is an upper bound of $A$. So by what we have just proved, $\inf(A)\leq\sup(A)$.
:::

::: تمرین #x5-6-5 [محض]
Let $A$ be a non-empty subset of the real numbers that is bounded below, and
$$-A=\{-a: a\in A\}.$$
Prove that $-A$ is bounded above and $\sup(-A)=-\inf(A)$.
--- راهنمایی 1
If $\ell$ is a lower bound of $A$, show that $-\ell$ is an upper bound of $-A$. Use the fact that in an ordered field $x\leq y$ implies $-y\leq-x$.
--- راهنمایی 2
Let $m=\inf(A)$. To prove that $-m$ is the least upper bound of $-A$, take an arbitrary upper bound $u$ of $-A$ and show that $-u$ is a lower bound of $A$.
--- پاسخ
First note that in the ordered field $\mathbb{R}$, if $x\leq y$ then adding $-x-y$ to both sides gives $-y\leq-x$.

Since $A$ is non-empty and bounded below and $\mathbb{R}$ is complete (@st58), by @st25 the number $m=\inf(A)$ exists. We show that $-m$ is an upper bound of $-A$. Every element of $-A$ has the form $-a$ with $a\in A$. Since $m\leq a$, we get $-a\leq-m$. So $-A$ is bounded above. Also $-A$ is non-empty, because $A$ is non-empty.

Now let $u$ be an arbitrary upper bound of $-A$. For every $a\in A$ we have $-a\in-A$, so $-a\leq u$, which gives $-u\leq a$. So $-u$ is a lower bound of $A$, and since $m$ is the greatest lower bound of $A$, $-u\leq m$. Consequently $-m\leq u$.

Therefore $-m$ is an upper bound of $-A$ and is less than or equal to every upper bound of $-A$. That is, $-m$ is the least element of the set of upper bounds of $-A$, and so $\sup(-A)=-m=-\inf(A)$.
:::

::: تمرین #x5-6-6 [محض]
Let $A$ be a non-empty subset of the real numbers that is bounded above. Prove that $\alpha=\sup(A)$ if and only if $\alpha$ is an upper bound for $A$ and for every $\varepsilon>0$ there exists a member $a_0$ of $A$ such that $\alpha-\varepsilon<a_0$.
--- راهنمایی 1
For the "only if" part: if $\varepsilon>0$ then $\alpha-\varepsilon<\alpha$. Can $\alpha-\varepsilon$ be an upper bound of $A$?
--- راهنمایی 2
For the "if" part: suppose $\beta$ is an upper bound of $A$ with $\beta<\alpha$, and put $\varepsilon=\alpha-\beta$.
--- پاسخ
Suppose $\alpha=\sup(A)$. Then $\alpha$ is an upper bound of $A$. Now let $\varepsilon>0$. We have $\alpha-\varepsilon<\alpha$, and since $\alpha$ is the least upper bound of $A$, $\alpha-\varepsilon$ is not an upper bound of $A$. So there is an element $a_0\in A$ for which $a_0\leq\alpha-\varepsilon$ fails. By the strong trichotomy principle for $<$ on $\mathbb{R}$ (@st45), we conclude that $\alpha-\varepsilon<a_0$.

Conversely, suppose $\alpha$ is an upper bound of $A$ and for every $\varepsilon>0$ there is an element $a_0\in A$ with $\alpha-\varepsilon<a_0$. Let $\beta$ be an arbitrary upper bound of $A$. Suppose, for a contradiction, that $\beta<\alpha$. Putting $\varepsilon=\alpha-\beta>0$, we find an element $a_0\in A$ with $\beta=\alpha-\varepsilon<a_0$, which contradicts $\beta$ being an upper bound. So by trichotomy $\alpha\leq\beta$. Therefore $\alpha$ is an upper bound of $A$ and is less than or equal to every upper bound of $A$; that is, it is the least element of the set of upper bounds of $A$, and so $\alpha=\sup(A)$.
:::

::: حاشیه-آزاد
Prove that $\sqrt3$ is not rational.
:::

::: تمرین #x5-6-7 [محض]
Let
$$A=\{r\in\mathbb{Q}: r^2\leq 3\}.$$
Prove that the [[supremum]] of $A$ in $\mathbb{R}$ exists and is equal to $\sqrt3$, the unique non-negative real number whose square is $3$ (@x5-6-16).
--- راهنمایی 1
Regard $A$ as a subset of $\mathbb{R}$ via the embedding of $\mathbb{Q}$ in $\mathbb{R}$. Show that it is non-empty and bounded above (for example by $2$), so that by @st58 its supremum, say $s$, exists. It then suffices to show that $s>0$ and $s^2=3$.
--- راهنمایی 2
Rule out the two cases $s^2<3$ and $s^2>3$ by contradiction. In the first case find a small number $h>0$ with $(s+h)^2<3$ and place a rational number between $s$ and $s+h$ (@x5-6-17). In the second case find $h>0$ with $(s-h)^2>3$ and show that $s-h$ is also an upper bound of $A$.
--- پاسخ
Recall that this set has no supremum in $\mathbb{Q}$, which is why we look for its supremum in $\mathbb{R}$.

The set $A$ is non-empty, since $1\in A$. Also $2$ is an upper bound of $A$, since if $r>2$ then $r^2>4>3$, so $r\notin A$. So by @st58 the number $s=\sup(A)$ exists, and since $1\in A$ we have $s\geq1>0$. We show that $s^2=3$.

The case $s^2<3$. Choose $h$ with $0<h<1$ and $h<\frac{3-s^2}{2s+1}$. Then
$$(s+h)^2=s^2+h(2s+h)<s^2+h(2s+1)<s^2+(3-s^2)=3.$$
By @x5-6-17 there is a rational number $r$ with $s<r<s+h$. Since $0<r<s+h$, we have $r^2<(s+h)^2<3$, so $r\in A$. But $r>s$, contradicting the fact that $s$ is an upper bound.

The case $s^2>3$. Choose $h$ with $0<h<s$ and $h<\frac{s^2-3}{2s}$. Then
$$(s-h)^2=s^2-2sh+h^2>s^2-2sh>s^2-(s^2-3)=3.$$
We claim that $s-h$ is an upper bound of $A$. If $r\in A$ and $r>s-h$, then since $s-h>0$ we have $r^2>(s-h)^2>3$, contradicting $r\in A$. So $r\leq s-h$ for every $r\in A$. But $s-h<s$, contradicting the fact that $s$ is the least upper bound.

By trichotomy, $s^2=3$. Since $s>0$, the uniqueness in @x5-6-16 gives $s=\sqrt3$. So $\sup(A)=\sqrt3$.
:::

::: تمرین #x5-6-8 [محض]
Write the [[proposition]] $\alpha=\sup(A)$ in logical language and obtain its [[negation]].
--- راهنمایی 1
The definition of the supremum has two parts: $\alpha$ is an upper bound of $A$, and $\alpha$ is less than or equal to every upper bound of $A$. Write each with quantifiers, then apply the rules for negating quantifiers and De Morgan's laws.
--- پاسخ
By definition, $\alpha=\sup(A)$ means that $\alpha$ is an upper bound of $A$ and is less than or equal to every upper bound of $A$:
$$\forall a(a\in A\Rightarrow a\leq\alpha)\wedge\forall\beta\big(\forall a(a\in A\Rightarrow a\leq\beta)\Rightarrow\alpha\leq\beta\big).$$
By De Morgan's law, the rules for negating quantifiers and $\sim(p\Rightarrow q)\equiv p\wedge\sim q$, its negation is
$$\exists a(a\in A\wedge\sim(a\leq\alpha))\vee\exists\beta\big(\forall a(a\in A\Rightarrow a\leq\beta)\wedge\sim(\alpha\leq\beta)\big).$$
Since $\leq$ is a total order on $\mathbb{R}$, $\sim(a\leq\alpha)$ is the same as $\alpha<a$. So the negation becomes
$$\exists a(a\in A\wedge\alpha<a)\vee\exists\beta\big(\forall a(a\in A\Rightarrow a\leq\beta)\wedge\beta<\alpha\big).$$
That is, either $\alpha$ is not an upper bound of $A$, or there is an upper bound of $A$ strictly less than $\alpha$.

If $A$ is a non-empty subset of $\mathbb{R}$ that is bounded above, then by @x5-6-6 one can also write
$$\forall a(a\in A\Rightarrow a\leq\alpha)\wedge\forall\varepsilon\big(\varepsilon>0\Rightarrow\exists a_0(a_0\in A\wedge\alpha-\varepsilon<a_0)\big),$$
whose negation is
$$\exists a(a\in A\wedge\alpha<a)\vee\exists\varepsilon\big(\varepsilon>0\wedge\forall a(a\in A\Rightarrow a\leq\alpha-\varepsilon)\big).$$
:::

::: تمرین #x5-6-9 [محض]
Prove that $\sup$, defined on the subsets of $\mathbb{R}$ that are bounded above, is a [[function]].
--- راهنمایی 1
By the book's definition, a relation is a function if it relates each element to at most one element. Consider the relation $\{(A,\alpha):\alpha=\sup(A)\}$ and prove that the supremum is unique.
--- راهنمایی 2
If $\alpha$ and $\alpha'$ are both least elements of the set of upper bounds of $A$, then $\alpha\leq\alpha'$ and $\alpha'\leq\alpha$. Use the anti-symmetry of $\leq$.
--- پاسخ
Let $\mathcal{B}$ be the family of all non-empty subsets of $\mathbb{R}$ that are bounded above, and let $\sup$ be the set of all ordered pairs $(A,\alpha)\in\mathcal{B}\times\mathbb{R}$ in which $\alpha$ is the least element of the set of upper bounds of $A$. This is a relation from $\mathcal{B}$ to $\mathbb{R}$. For it to be a function we must show that for every $A\in\mathcal{B}$ there is at most one $\alpha$ with $(A,\alpha)\in\sup$.

Suppose $(A,\alpha)$ and $(A,\alpha')$ are both in $\sup$, and let $U$ be the set of upper bounds of $A$. Since $\alpha$ is the least element of $U$ and $\alpha'\in U$, we have $\alpha\leq\alpha'$. Likewise $\alpha'\leq\alpha$. Since $\leq$ is anti-symmetric, $\alpha=\alpha'$. So $\sup$ is a function.

Moreover, by @st58 every $A\in\mathcal{B}$ has at least one supremum. So the domain of this function is the whole of $\mathcal{B}$, and $\sup:\mathcal{B}\to\mathbb{R}$ assigns exactly one real number to each member of $\mathcal{B}$. Note that the empty set must be left out: it is bounded above (every real number is an upper bound of it), but since $\mathbb{R}$ has no least element, it has no supremum.
:::

::: تمرین #x5-6-10 [محض]
Prove that for every real number $x$ there is a [[natural numbers|natural number]] $n$ such that $x<n$.
--- راهنمایی 1
Argue by contradiction. If no such $n$ exists, then $x$ is an upper bound of $\mathbb{N}$.
--- راهنمایی 2
Then $s=\sup\mathbb{N}$ exists. The number $s-1$ is not an upper bound of $\mathbb{N}$. Think about $n+1$.
--- پاسخ
We regard the natural numbers as a subset of $\mathbb{R}$ via the successive embeddings. Suppose, for a contradiction, that there is a real number $x$ such that $x<n$ fails for every $n\in\mathbb{N}$, that is, by trichotomy, $n\leq x$. Then $\mathbb{N}$ is a non-empty subset of $\mathbb{R}$ that is bounded above, and by @st58 the number $s=\sup\mathbb{N}$ exists.

Since $s-1<s$, the number $s-1$ is not an upper bound of $\mathbb{N}$, so there is an $n\in\mathbb{N}$ with $s-1<n$. Hence $s<n+1$. But $n+1\in\mathbb{N}$, contradicting the fact that $s$ is an upper bound of $\mathbb{N}$. Therefore for every $x\in\mathbb{R}$ there is a natural number $n$ with $x<n$.
:::

::: حاشیه-آزاد
This fact is called the *Archimedean property of the real numbers*.
:::

::: تمرین #x5-6-11 [محض]
Prove that for every $\varepsilon>0$ there exists a number $n_0\in~\mathbb{N}$ such that $\frac1{n_0}<\varepsilon$.
--- راهنمایی 1
Apply the Archimedean property (@x5-6-10) to the number $\frac1\varepsilon$.
--- پاسخ
Let $\varepsilon>0$. Then $\frac1\varepsilon$ is a real number, and by @x5-6-10 there is a natural number $n_0$ with $\frac1\varepsilon<n_0$. Since $\varepsilon>0$ and $n_0>0$, the number $\frac{\varepsilon}{n_0}$ is positive. Multiplying both sides of a strict inequality by a positive number preserves the strict inequality (by the second condition in the definition of an ordered field and the cancellation law for multiplication). So multiplying both sides by $\frac{\varepsilon}{n_0}$ gives $\frac1{n_0}<\varepsilon$.
:::

::: تمرین #x5-6-12 [محض]
Let
$$A=\{\frac1n: n\in\mathbb{N}\}.$$
Determine $\inf(A)$, giving reasons.
--- راهنمایی 1
Guess that $\inf(A)=0$. First show that $0$ is a lower bound of $A$.
--- راهنمایی 2
If $\ell>0$ were a lower bound of $A$, use @x5-6-11 with $\varepsilon=\ell$.
--- پاسخ
We claim that $\inf(A)=0$.

First, for every $n\in\mathbb{N}$ we have $n>0$, so $\frac1n>0$. So $0$ is a lower bound of $A$.

Second, let $\ell$ be an arbitrary lower bound of $A$. If $\ell>0$, then by @x5-6-11 there is a natural number $n_0$ with $\frac1{n_0}<\ell$. But $\frac1{n_0}\in A$, contradicting the fact that $\ell$ is a lower bound. So by trichotomy $\ell\leq0$.

Therefore $0$ is the greatest lower bound of $A$, that is, $\inf(A)=0$. Note that $0\notin A$, so $A$ has no minimum.
--- جواب عددی: 0 | کادر: «the infimum of A»
:::

::: تمرین #x5-6-13 [محض]
Let $A$ and $B$ be two non-empty subsets of the real numbers that are bounded above, and
$$A+B=\{a+b:a\in A\wedge b\in B\}.$$
Prove that $\sup(A+B)$ exists and is equal to $\sup(A)+\sup(B)$.
--- راهنمایی 1
Let $\alpha=\sup(A)$ and $\beta=\sup(B)$. Show that $\alpha+\beta$ is an upper bound of $A+B$.
--- راهنمایی 2
Use @x5-6-6 with $\frac\varepsilon2$ for each of $A$ and $B$.
--- پاسخ
The assumption that the sets are non-empty is needed, because if, say, $A=\phi$, then $A+B=\phi$, and neither $\sup(A)$ nor $\sup(A+B)$ exists.

By @st58 the numbers $\alpha=\sup(A)$ and $\beta=\sup(B)$ exist. The set $A+B$ is non-empty. For every $a\in A$ and $b\in B$ we have $a\leq\alpha$ and $b\leq\beta$, so by the first condition in the definition of an ordered field
$$a+b\leq\alpha+b\leq\alpha+\beta.$$
So $\alpha+\beta$ is an upper bound of $A+B$. Hence $A+B$ is non-empty and bounded above, and by @st58 the number $\sup(A+B)$ exists.

Now let $\varepsilon>0$. By @x5-6-6 there is an element $a_0\in A$ with $\alpha-\frac\varepsilon2<a_0$ and an element $b_0\in B$ with $\beta-\frac\varepsilon2<b_0$. So $a_0+b_0\in A+B$ and
$$(\alpha+\beta)-\varepsilon<a_0+b_0.$$
Therefore $\alpha+\beta$ is an upper bound of $A+B$ satisfying the condition of @x5-6-6. So $\sup(A+B)=\alpha+\beta=\sup(A)+\sup(B)$.
:::

::: تمرین #x5-6-14 [محض]
Prove that every real number lies between two integers.
--- راهنمایی 1
Apply the Archimedean property (@x5-6-10) once to $x$ and once to $-x$.
--- پاسخ
Let $x\in\mathbb{R}$. By @x5-6-10 there is a natural number $n$ with $x<n$. Also, by the same exercise applied to the real number $-x$, there is a natural number $m$ with $-x<m$, so $-m<x$. So $-m$ and $n$ are two integers and
$$-m<x<n.$$
:::

::: تمرین #x5-6-15 [محض]
Prove that for every real number $x$ there is a unique integer $n$ such that $n\leq x<n+1$.
--- راهنمایی 1
By @x5-6-14 there is an integer $m$ with $m<x$. Consider the set $T=\{j\in\mathbb{N}:x<m+j\}$ and apply the well-ordering principle (@st9).
--- راهنمایی 2
For uniqueness, note that there is no other integer between the two integers $n$ and $n+1$.
--- پاسخ
Existence. By @x5-6-14 there is an integer $m$ with $m<x$. Let
$$T=\{j\in\mathbb{N}:x<m+j\}.$$
By @x5-6-10 there is a natural number $N$ with $x-m<N$, so $N\in T$ and $T$ is non-empty. By @st9 the set $T$ has a least element. Let $j_0$ be the least element of $T$ and $n=m+j_0-1$. Then $x<m+j_0=n+1$. Also $n\leq x$: if $j_0=1$ then $n=m<x$, and if $j_0>1$ then $j_0-1\in\mathbb{N}$, and since $j_0-1<j_0$ we have $j_0-1\notin T$, that is, $m+(j_0-1)\leq x$. So $n\leq x<n+1$.

Uniqueness. Let $n$ and $n'$ be two integers with $n\leq x<n+1$ and $n'\leq x<n'+1$. If $n<n'$, then $n'-n$ is a positive integer, that is, a natural number, so $n'-n\geq1$. Hence $n+1\leq n'\leq x$, contradicting $x<n+1$. In the same way $n'<n$ is impossible. So by trichotomy $n=n'$.
:::

::: تمرین #x5-6-16 [محض]
Prove that for every non-negative real number $x$ and every natural number $n$ there exists a unique non-negative real number $y$ such that $y^n=x$.
--- راهنمایی 1
The case $x=0$ is easy. For $x>0$ consider the set $S=\{t\in\mathbb{R}:t\geq0\wedge t^n\leq x\}$, show that it is non-empty and bounded above, and take $y=\sup S$.
--- راهنمایی 2
Use the inequality $b^n-a^n\leq n(b-a)b^{n-1}$ for $0\leq a\leq b$ to bring each of the cases $y^n<x$ and $y^n>x$ to a contradiction, as in @x5-6-7.
--- پاسخ
Two preliminary facts. First, if $0\leq a<b$ then $a^n<b^n$ (by induction on $n$: if $a^k<b^k$ then $a^{k+1}=a^ka\leq a^kb<b^kb$, the last inequality following from $b>0$). Second, if $0\leq a\leq b$ then
$$b^n-a^n=(b-a)(b^{n-1}+b^{n-2}a+\cdots+a^{n-1})\leq n(b-a)b^{n-1}.$$

Uniqueness. If $y_1$ and $y_2$ are non-negative and $y_1^n=y_2^n=x$, then $y_1=y_2$; for if, say, $y_1<y_2$, then by the first fact $y_1^n<y_2^n$.

Existence. If $x=0$ we put $y=0$. Suppose $x>0$ and
$$S=\{t\in\mathbb{R}:t\geq0\wedge t^n\leq x\}.$$
We have $0\in S$. Also $1+x$ is an upper bound of $S$: if $t>1+x$ then $t>1$, so $t^n\geq t>x$ (by induction, $t^{k+1}=t^kt\geq t^k$). So by @st58 the number $y=\sup S$ exists. For $t_0=\frac{x}{1+x}$ we have $0<t_0<1$, so $t_0^n\leq t_0<x$. So $t_0\in S$ and $y\geq t_0>0$.

The case $y^n<x$. Take $h$ with $0<h<1$ and $h<\frac{x-y^n}{n(y+1)^{n-1}}$. Then
$$(y+h)^n-y^n\leq nh(y+h)^{n-1}<nh(y+1)^{n-1}<x-y^n.$$
So $(y+h)^n<x$ and $y+h\in S$, contradicting the fact that $y$ is an upper bound.

The case $y^n>x$. Take $k$ with $0<k<y$ and $k<\frac{y^n-x}{ny^{n-1}}$. Then
$$y^n-(y-k)^n\leq nky^{n-1}<y^n-x,$$
that is, $(y-k)^n>x$. If $t\in S$ and $t>y-k$, then by the first fact $t^n>(y-k)^n>x$, which is impossible. So $y-k$ is an upper bound of $S$. But $y-k<y$, contradicting the fact that $y$ is the least upper bound.

By trichotomy $y^n=x$, and $y\geq0$.
:::

::: تمرین #x5-6-17 [محض]
Prove that for every real number $x$ and every $\varepsilon>0$ there exists a [[rational numbers|rational number]] $r$ such that $x-\varepsilon<r<x+\varepsilon$.
--- راهنمایی 1
First take $n\in\mathbb{N}$ with $\frac1n<\varepsilon$ (@x5-6-11). Then think about the multiples of $\frac1n$.
--- راهنمایی 2
By @x5-6-15 there is an integer $m$ with $m\leq nx<m+1$. Try the number $r=\frac{m}n$.
--- پاسخ
Let $x\in\mathbb{R}$ and $\varepsilon>0$. By @x5-6-11 there is a natural number $n$ with $\frac1n<\varepsilon$. By @x5-6-15, for the real number $nx$ there is an integer $m$ with $m\leq nx<m+1$. Dividing by $n>0$ we get
$$\frac{m}n\leq x<\frac{m}n+\frac1n.$$
Put $r=\frac{m}n$, which is a rational number. Then
$$x-\varepsilon<x-\frac1n<r\leq x<x+\varepsilon.$$
So $x-\varepsilon<r<x+\varepsilon$.
:::

::: حاشیه-آزاد
Is there a relation on $\mathbb{C}$ that makes it a complete [[set]]?
:::

::: تمرین #x5-6-18 [محض]
We define the relation $\prec$ on the [[complex numbers]] by
$$x_1+{\mathrm{i}y_1\prec x_2+{\mathrm{i}y_2\Longleftrightarrow(x_1<x_2\vee(x_1=x_2\wedge y_1<y_2))}}$$
for all $x_1+{\mathrm{i}y_1,x_2+{\mathrm{i}y_2\in~}}\mathbb{C}$. Is this relation an order? Does this relation make $\mathbb{C}$ an ordered [[field]]? Is $\mathbb{C}$ complete under this relation?
--- راهنمایی 1
Check that $\prec$ is irreflexive, transitive and satisfies the strong trichotomy principle, and use @preceqprec for $\preceq\;=\;\prec\cup\iota_{\mathbb{C}}$. For the second question recall @st59, or test the second condition in the definition of an ordered field with $a=0$ and $b=c=\mathrm{i}$.
--- راهنمایی 2
For the third question consider the set $\{\mathrm{i}y:y\in\mathbb{R}\}$, the imaginary axis. Is it bounded above? What is its set of upper bounds?
--- پاسخ
$i$. Is it an order? The relation $\prec$ (the lexicographic order) is a strict order. It is irreflexive, since neither $x<x$ nor $y<y$ holds. It is transitive: suppose $z_1\prec z_2$ and $z_2\prec z_3$, where $z_k=x_k+\mathrm{i}y_k$. Then $x_1\leq x_2\leq x_3$. If $x_1<x_2$ or $x_2<x_3$, then $x_1<x_3$, so $z_1\prec z_3$. Otherwise $x_1=x_2=x_3$ and $y_1<y_2<y_3$, so again $z_1\prec z_3$. Moreover, $\prec$ satisfies the strong trichotomy principle: for $z_1$ and $z_2$ exactly one of $x_1<x_2$, $x_1=x_2$, $x_2<x_1$ holds, and in the case $x_1=x_2$ exactly one of $y_1<y_2$, $y_1=y_2$, $y_2<y_1$ holds. So exactly one of $z_1\prec z_2$, $z_1=z_2$, $z_2\prec z_1$ holds. The relation $\prec$ itself is not a partial order (it is not reflexive), but by @preceqprec the relation $\preceq\;=\;\prec\cup\iota_{\mathbb{C}}$ is a partial order, and since $\prec$ satisfies trichotomy, $\preceq$ is connected and hence a total order. So $(\mathbb{C},\preceq)$ is a totally ordered set.

$ii$. Ordered field? No. By @st59 no order relation makes $\mathbb{C}$ an ordered field. Directly as well: the first condition holds (if $z_1\preceq z_2$ then $z_1+w\preceq z_2+w$, since both real and imaginary parts are shifted by the same amount), but the second condition fails. We have $0\prec\mathrm{i}$ (the real parts are equal and $0<1$), so with $a=0$, $b=\mathrm{i}$ and $c=\mathrm{i}$ we would need $0\cdot\mathrm{i}\preceq\mathrm{i}\cdot\mathrm{i}$, that is, $0\preceq-1$. But $-1\prec0$ since $-1<0$, which contradicts strong trichotomy.

$iii$. Completeness? No. The set $M=\{\mathrm{i}y:y\in\mathbb{R}\}$ is non-empty and $1$ is an upper bound of it, since every element of it has real part $0<1$. We find the upper bounds of $M$. Let $u=p+\mathrm{i}q$. If $p<0$ then $u\prec0\in M$, so $u$ is not an upper bound. If $p=0$ then $u\prec\mathrm{i}(q+1)\in M$, so again $u$ is not an upper bound. If $p>0$ then $\mathrm{i}y\prec u$ for every $y$. So the set of upper bounds of $M$ is $U=\{p+\mathrm{i}q:p>0\}$. This set has no least element, because for every $p+\mathrm{i}q\in U$ the number $\frac{p}2+\mathrm{i}q$ is also in $U$ and $\frac{p}2+\mathrm{i}q\prec p+\mathrm{i}q$. So $M$ has no supremum, and $\mathbb{C}$ is not complete under this order.
:::

# Chapter 6 · The Axiom of Choice

## 6.1 Introduction



::: حاشیه-آزاد
In 1902 Levi stated the axiom of choice for the first time. (**Beppo Levi**, 14 May 1875 – 28 Aug 1961)
:::

In this chapter we turn to one of the important axioms of [[set]] theory. As we said before, axioms are usually very obvious statements which, because of their very simplicity, we are unable to prove, and which we accept on the strength of an intuitive understanding. Yet these simple statements carry deep consequences, and many advanced theorems of mathematics are proved by means of them. Sometimes one can find an *equivalent form* of an axiom, meaning that for an axiom $P$ we find a [[proposition]] $Q$ such that $P$ is true if and only if $Q$ is. Equivalent forms are usually not as simple as the axioms themselves and contain deeper consequences. So among the equivalent forms we accept the one that is simplest and closest to our intuition as the basic axiom, and then prove the other forms like theorems so as to use them in the proofs of deeper results. Which form is simpler and closer to our intuition is not something that can be proved; we accept one of the forms as the basic axiom purely as a matter of taste.

The usual form of the ⟦ix-290⟧⟦/⟧ *axiom of choice* is so simple that at first sight one might think that no deep result could be derived from it. This axiom states that *for every nonempty family of nonempty sets, one can choose one member from each set*.

::: حاشیه-آزاد
For example, in topology we use the axiom of choice to prove that an arbitrary product of compact topological spaces is a compact topological space.
:::

In this chapter we state this axiom precisely and give equivalent forms of it. This axiom and its equivalent forms are very important in advanced mathematics, and one might even say that wherever a trace of some grand edifice appears in a subject, this axiom or some form of it is sure to be present there.

## 6.2 Choice Functions, Products of Sets



To be able to state the [[axiom of choice]] precisely, we have to make some preparations.

We have already talked about the [[Cartesian product]] of two [[set|sets]], and we can easily generalise this definition inductively to finitely many sets; but we want to know how we can multiply together the members of a [[family]] of sets.

::: تعریف
Let $\{X_\gamma\}_{\gamma\in\Gamma}$ be an arbitrary family of sets. A [[function]] $f:\Gamma\to\bigcup_{\gamma\in\Gamma}X_\gamma$ is called a ⟦ix-291⟧⟦/⟧⟦ix-292⟧⟦/⟧ *choice function* for this family if for every $\gamma\in\Gamma$ we have $f(\gamma)\in X_\gamma$. The set of all choice functions for the family $\{X_\gamma\}_{\gamma\in\Gamma}$ is called the ⟦ix-293⟧⟦/⟧ *Cartesian product* of this family and is denoted by ⟦sym-69⟧⟦/⟧$\prod_{\gamma\in\Gamma}X_\gamma$. Usually instead of $f(\gamma)$ we write $f_\gamma$, and we denote an arbitrary member of $\prod_{\gamma\in\Gamma}X_\gamma$ by $(f_\gamma)_{\gamma\in\Gamma}$ or simply by $(f_\gamma)$.
:::

::: حاشیه-آزاد
Or, for example, in algebra, when we want to prove that every proper ideal of a commutative ring is contained in a [[maximal]] ideal, we use an equivalent form of the axiom of choice.
:::

It is customary to write $(x_\gamma)$ instead of $(f_\gamma)$. Note that $(x_\gamma)\in\prod_{\gamma\in\Gamma}X_\gamma$ if and only if $x_\gamma\in X_\gamma$ for every $\gamma\in\Gamma$.

When our family is of the form $\{A,B\}$, this definition becomes the earlier one.

::: مثال
Let $A_1=\{\Box,\circ\}$ and $A_2=\{a,b,c\}$. Consider the family ${\mathcal{A}}=\{A_1,A_2\}$. Note that $\Gamma=\{1,2\}$. The choice functions are
$$\begin{eqnarray*} &&f_1:\{1,2\}\to\{\Box,\circ,a,b,c\};~~f_1(1)=\Box,~f_1(2)=a\\ &&f_2:\{1,2\}\to\{\Box,\circ,a,b,c\};~~f_2(1)=\Box,~f_2(2)=b\\ &&f_3:\{1,2\}\to\{\Box,\circ,a,b,c\};~~f_3(1)=\Box,~f_3(2)=c\\ &&f_4:\{1,2\}\to\{\Box,\circ,a,b,c\};~~f_4(1)=\circ,~f_4(2)=a\\ &&f_5:\{1,2\}\to\{\Box,\circ,a,b,c\};~~f_5(1)=\circ,~f_5(2)=b\\ &&f_6:\{1,2\}\to\{\Box,\circ,a,b,c\};~~f_6(1)=\circ,~f_6(2)=c.\end{eqnarray*}$$
Also, the members of $A_1\times A_2$ are
$$(\Box,a),(\Box,b),(\Box,c),(\circ,a),(\circ,b),(\circ,c).$$
We see that these members correspond, in this order, to the choice functions above.
:::

Now we can say that the axiom of choice states that *the Cartesian product of every nonempty family of nonempty sets is a nonempty set*, or in other words, *for every nonempty family of nonempty sets there is at least one choice function*.

One might think that since the set $X_\gamma$ of the family $\{X_\gamma\}_{\gamma\in\Gamma}$ is nonempty, it has at least one member, say $x_\gamma$, and if we *choose* this member then the resulting $(x_\gamma)$ will be a choice function. But the important issue is how to prove that this really is a *function*. In other words, the well-definedness of $(x_\gamma)$ is a very important point.

::: حاشیه-آزاد
*Again, it depends on your definition of socks and shoes!*
:::

To understand the well-definedness of $(x_\gamma)$ better, suppose we have an arbitrary set of different pairs of shoes and we want to choose one shoe from each pair. Without referring to the axiom of choice, we can choose, say, the left shoe of each pair; but if, for an arbitrary set of different pairs of socks, we want to choose one sock from each pair, the possibility of doing this can in no way be justified without referring to the axiom of choice, because in this case we have no *definite rule* for choosing the socks, since the left and right socks of a pair are no different.

To make the matter clearer, let us complete the proof of @onto. The only part that was not proved, and which we promised to prove, is the following.

::: قضیه #onto2
Let $f:X\to Y$ be an onto function. Then $f$ is right invertible.
:::

::: اثبات @onto2
For each $y\in Y$ put $X_y=f^{-1}(\{y\})$. Then $\{X_y\}_{y\in Y}$ is a family of [[subset|subsets]] of $X$ indexed by the set $\Gamma=Y$, and since $f$ is onto, the members of this family are nonempty. *By the axiom of choice* there exists a function $g:\Gamma=Y\to \bigcup_{y\in Y}X_y\subseteq X$ such that for every $y\in Y$ we have $g(y)\in X_y=f^{-1}(\{y\})$. Hence $f(g(y))\in\{y\}$, and consequently $(f\circ g)(y)=y$ for every $y\in Y$. So $f$ is right invertible.
:::

With this brief acquaintance with the axiom of choice, we now turn to its equivalent forms.

## 6.3 Equivalent Forms



In this section we state equivalent forms of the [[axiom of choice]] and prove that they are equivalent to this axiom. To state some of these equivalent forms we need to define new concepts, while some of the forms can be stated easily.

The simplest equivalent form, known as ⟦ix-294⟧⟦/⟧⟦ix-295⟧⟦/⟧ *Zermelo's axiom* or *Zermelo's postulate*, states that *for every nonempty family of pairwise disjoint nonempty sets, say $\{X_\gamma\}_{\gamma\in\Gamma}$, there exists a subset $Y$ of $\bigcup_{\gamma\in\Gamma}X_\gamma$ whose intersection with each $X_\gamma$ is a singleton*.

::: حاشیه-آزاد
In 1904 Zermelo used the axiom of choice to show that every [[set]] can be well-ordered.
:::

::: قضیه #st60
The axiom of choice is equivalent to Zermelo's axiom.
:::

::: اثبات @st60
Suppose the axiom of choice holds and let $\{X_\gamma\}_{\gamma\in\Gamma}$ be a nonempty [[family]] of pairwise disjoint nonempty sets. Then by the axiom of choice there exists a member of the [[Cartesian product]] of this family, say $(x_\gamma)$. Let $Y=\{x_\gamma:\gamma\in\Gamma\}$. Then $Y$ is a [[subset]] of $\bigcup_{\gamma\in\Gamma}X_\gamma$. We claim that for every $\gamma\in\Gamma$ the set $Y\cap X_\gamma$ is a singleton. Let $\gamma$ be an arbitrary member of $\Gamma$.

First, we have $x_\gamma\in Y\cap X_\gamma$, and so $Y\cap X_\gamma$ is nonempty. Second, if $x,y\in Y\cap X_\gamma$ then $x,y\in Y$, and so there exist $\gamma'$ and $\gamma''$ such that $x=x_{\gamma'}$ and $y=x_{\gamma''}$. Hence we have $x_{\gamma'}\in X_\gamma\cap X_{\gamma'}$, and since the $X_\gamma$ are pairwise disjoint, $\gamma=\gamma'$. For the same reason $\gamma=\gamma''$. So $x=x_{\gamma'}=x_\gamma=x_{\gamma''}=y$. Hence $Y\cap X_\gamma$ is a singleton. Consequently Zermelo's axiom holds.

Conversely, suppose Zermelo's axiom holds and let $\{X_\gamma\}_{\gamma\in\Gamma}$ be a nonempty family of nonempty sets. To be able to apply Zermelo's axiom we must build a family of pairwise disjoint sets. For $\gamma\in\Gamma$ put $Y_\gamma=X_\gamma\times\{\gamma\}$. Then clearly $\{Y_\gamma\}_{\gamma\in\Gamma}$ is a family of pairwise disjoint sets. So by Zermelo's axiom there exists a subset $Y$ of $\bigcup_{\gamma\in\Gamma}Y_\gamma$ whose [[intersection]] with each $Y_\gamma$ is a singleton. Consequently, for each $\gamma\in\Gamma$ there exists a unique member of $Y_\gamma$, say $(x_\gamma,\gamma)$, such that $(x_\gamma,\gamma)\in Y_\gamma$. Now define $f:\Gamma\to\bigcup_{\gamma\in\Gamma}X_\gamma$ by $f(\gamma)=x_\gamma$. $f$ is well defined, because if $\gamma=\gamma'$ then $\{(x_\gamma,\gamma)\}=Y\cap Y_\gamma=Y\cap Y_{\gamma'}=\{(x_{\gamma'},\gamma')\}$, and so $x_\gamma=x_{\gamma'}$. So $f(\gamma)=f(\gamma')$. On the other hand, we have $f(\gamma)=x_\gamma\in X_\gamma$. Hence we have produced the choice [[function]] $f$ for the family $\{X_\gamma\}_{\gamma\in\Gamma}$, and so the axiom of choice holds.
:::

::: حاشیه-شخص
نام: Felix Hausdorff
سال‌ها: 8 Nov 1868 – 26 Jan 1942
:::

::: قضیه #st61 «⟦ix-296⟧⟦/⟧Hausdorff maximality principle»
Let $(X,\preceq)$ be an [[ordered set]] and let $\mathcal{C}$ be the family of all [[chain|chains]] of $X$ under $\preceq$. Then the ordered set $({\mathcal{C}},\subseteq)$ has a [[maximal]] element.
:::

::: حاشیه-نقل‌قول
Mathematics is as old as Man.
گوینده: Stefan Banach
:::

::: اثبات @st61
Suppose, for a contradiction, that $\mathcal{C}$ has no maximal member. Then for every chain $C\in{\mathcal{C}}$ there exists a chain $C'\in{\mathcal{C}}$ such that $C\subset C'$. Put
$$C^*=\{C':C'\in{\mathcal{C}}\wedge C\subset C'\}.$$
Then for every $C\in{\mathcal{C}}$ we have $C^*\neq\phi$. Now consider the family $\{C^*\}_{C\in{\mathcal{C}}}$. By the axiom of choice the Cartesian product $\prod_{C\in{\mathcal{C}}}C^*$ is nonempty and so has a member, say $(x_C)_{C\in{\mathcal{C}}}$.

Define the function $f:{\mathcal{C}}\to {\mathcal{C}}$ by $f(C)=x_C$. We claim that ${\mathcal{C}}$ and the function $f$ satisfy the conditions of the generalisation of the Banach–Knaster–Tarski [[fixed point]] theorem.

First, $({\mathcal{C}},\subseteq)$ is an ordered set in which every chain has a [[supremum]]. Let $\mathcal{A}$ be a chain of members of $\mathcal{C}$. By @supinclu we know that $\sup{\mathcal{A}}=\bigcup{\mathcal{A}}$. Let $S=\sup{\mathcal{A}}$. We claim that $S\in {\mathcal{C}}$. For this we must show that $S$ is a chain of members of $X$. Obviously $S\subseteq X$. Let $s$ and $t$ be two arbitrary members of $S$. Since $s,t\in S=\bigcup{\mathcal{A}}$, there exist chains $C_1\in{\mathcal{A}}$ and $C_2\in{\mathcal{A}}$ of members of $X$ such that $s\in C_1$ and $t\in C_2$. But $\mathcal{A}$ is itself a chain, and so $C_1\subseteq C_2$ or $C_2\subseteq C_1$. Suppose, say, $C_1\subseteq C_2$. Then $s,t\in C_2$, and since $C_2$ is a chain, $s\preceq t$ or $t\preceq s$.

Second, for every $C$ in $\mathcal{C}$ we have $f(C)=x_C\in C^*\supset C$. Hence ${\mathcal{C}}$ and the function $f$ satisfy the conditions of the generalisation of the Banach–Knaster–Tarski fixed point theorem, and so $f$ has a fixed point. But $C\subset f(C)$ shows that $f$ cannot have a fixed point.
:::

::: حاشیه-آزاد
Note that this theorem talks about two ordered sets: one is $(X,\preceq)$ and the other is $({\mathcal{C}},\subseteq)$. So be careful, in each part of the proof, about which of $\preceq$ or $\subseteq$ being a chain refers to.
:::

We now intend to give two more equivalent forms of the axiom of choice and to prove their equivalence as well. First we state these two forms.

::: تعریف
Let $(X,\preceq)$ be an ordered set. $X$ is called ⟦ix-297⟧⟦/⟧ *well-ordered* if every nonempty subset of $X$ has a [[least element]] (minimum) under $\preceq$.
:::

::: حاشیه-آزاد
Note that a well-ordered set such as $(X,\preceq)$ must be connected, that is, a chain. This is because for every $x,y\in X$ the set $\{x,y\}$ must have a minimum, and so $x\preceq y$ or $y\preceq x$.
:::

We saw that the set of arithmetic numbers with the usual less-than relation is well-ordered; in other words, we have been able to well-order $\mathbb{W}$. But the ⟦ix-298⟧⟦/⟧ *well-ordering principle* is a much stronger statement than this. This principle states that *every set can be well-ordered*; in other words, *for every arbitrary set $X$ there exists an order relation $\preceq$ on $X$ that makes $X$ well-ordered*.

::: حاشیه-آزاد
In 1935 Zorn presented his famous lemma. (**Max August Zorn**, 6 June 1906 – 9 March 1993)
:::

Another statement, known as ⟦ix-299⟧⟦/⟧ *Zorn's lemma*, states that *if $(X,\preceq)$ is an ordered set in which every chain is bounded above, then $X$ has at least one maximal member*. If we call the axiom of choice $P$, Zorn's lemma $Q$ and the well-ordering principle $R$, we intend to prove that $P\Longleftrightarrow Q\Longleftrightarrow R$. For this we show that $P\Rightarrow Q$, $Q\Rightarrow R$ and $R\Rightarrow P$.

::: قضیه #st62
The axiom of choice, Zorn's lemma and the well-ordering principle are equivalent.
:::

::: حاشیه-آزاد
Using the axiom of choice one can prove that there exists a subset of $\mathbb{R}$ that is not *Lebesgue measurable*.
:::

::: حاشیه-آزاد
Do you know an order relation on $\mathbb{R}$ that makes it well-ordered? If so, you can use [[principle of mathematical induction|induction]] to prove problems about the [[real numbers]] too!
:::

::: اثبات @st62
$i$. The axiom of choice implies Zorn's lemma.

Let $(X,\preceq)$ be an ordered set in which every chain is bounded above. Let $\mathcal{C}$ be the family of all chains of $X$. By the Hausdorff maximality principle, $\mathcal{C}$ has a maximal member, say $M$. Hence $M\in{\mathcal{C}}$, and so $M$ is a chain in $X$, which by hypothesis is bounded above in $X$. Let $m$ be an [[upper bound]] for $M$ in $X$. We claim that $m$ is a maximal element of $X$. Let $x$ be a member of $X$ such that $m\preceq x$. Consider the set $M'=M\cup\{x\}$. $M'$ is a chain in $X$, because for any two members $u$ and $v$ of $M'$, if one of them, say $u$, equals $x$, then $v\preceq m\preceq x=u$, and if neither equals $x$ then both lie in $M$, and since $M$ is a chain we have $u\preceq v$ or $v\preceq u$. So $M'$ is a chain, and consequently $M'\in{\mathcal{C}}$. But $M\subseteq M\cup\{x\}=M'$, in view of the maximality of $M$, implies that $M=M'$, and so $x\in M$. So $x\preceq m$, since $m$ is an upper bound of $M$. Now we have $m\preceq x\preceq m$, and the anti-symmetry of $\preceq$ implies that $x=m$. Hence $m$ is a maximal element of $X$.

$ii$. Zorn's lemma implies the well-ordering principle.

Let $X$ be a nonempty set. We want to find an order relation $\preceq$ on $X$ that makes $X$ well-ordered. Put
$${\mathcal{W}}=\{(Y,\omega):\mbox{the ordered set } (Y,\omega) \mbox{ is well-ordered and } Y\subseteq X\}.$$
In other words, we consider all subsets of $X$ that can be well-ordered, together with the relation that well-orders them. First, since $X$ is nonempty it has a member, say $x$, and since $(\{x\},=)\in{\mathcal{W}}$, $\mathcal{W}$ is nonempty.

Define the relation $\subseteq^*$ on $\mathcal{W}$ as follows:
$$(Y_1,\omega_1)\subseteq^*(Y_2,\omega_2)\Longleftrightarrow (Y_1\subseteq Y_2\wedge \omega_1=\omega_2|_{Y_1}).$$
Obviously $\subseteq^*$ is an order relation on $\mathcal{W}$. We claim that every chain in $({\mathcal{W}},\subseteq^*)$ is bounded above. Let ${\mathcal{C}}=\{(Y_\gamma,\omega_\gamma)\}_{\gamma\in\Gamma}$ be a chain in $\mathcal{W}$. We want to produce an upper bound for this chain in $\mathcal{W}$. This upper bound must be of the form $(Y,\omega)$. Put $Y=\bigcup_{\gamma\in\Gamma}Y_\gamma$. We want to define the relation $\omega$ on $Y$.

Let $x$ and $y$ be two arbitrary members of $Y$. Then there exist $\gamma$ and $\gamma'$ in $\Gamma$ such that $x\in Y_\gamma$ and $y\in Y_{\gamma'}$. Since $\{(Y_\gamma,\omega_\gamma)\}_{\gamma\in\Gamma}$ is a chain, $Y_\gamma\subseteq Y_{\gamma'}$ or $Y_{\gamma'}\subseteq Y_\gamma$. Suppose, say, $Y_{\gamma'}\subseteq Y_\gamma$. Then $x,y\in Y_\gamma$. Now we define $x\omega y$ if and only if $x\omega_\gamma y$. In this way $\omega$ will be an order relation on $Y$ (why is $\omega$ well defined?), and so $(Y,\omega)$ is an ordered set. But the well-orderedness of the $(Y_\gamma,\omega_\gamma)$ implies the well-orderedness of $(Y,\omega)$, and so $(Y,\omega)\in{\mathcal{W}}$. So the conditions of Zorn's lemma hold for $({\mathcal{W}},\subseteq^*)$, and hence $\mathcal{W}$ has a maximal element, say $(M,\preceq)$. If $M=X$ then nothing remains to be proved. But if not, then there is an $x$ in $X$ such that $x\notin M$. Put $M'=M\cup\{x\}$ and
$$\preceq'~=~\preceq\cup~\{(m,x):m\in M\}\cup\{(x,x)\}.$$
Then $(M',\preceq')$ is a member of $\mathcal{W}$ (why?) such that
$$(M,\preceq)\subseteq^*(M',\preceq').$$
Now, by the maximality of $(M,\preceq)$, we have $M=M'=M\cup\{x\}$. So $x\in M$, which is a contradiction.

$iii$. The well-ordering principle implies the axiom of choice.

Let $\{X_\gamma\}_{\gamma\in\Gamma}$ be a nonempty family of nonempty sets. Put $X=\bigcup_{\gamma\in\Gamma}X_\gamma$. By the well-ordering principle there exists a relation $\preceq$ on $X$ that makes it well-ordered. Now let $\gamma$ be an arbitrary member of $\Gamma$. Since $X_\gamma$ is a nonempty subset of $X$, it has a least element. Let $x_\gamma$ be the least element of $X_\gamma$. Define the function $f:\Gamma\to X$ by $f(\gamma)=x_\gamma$. Since the least element is unique, $f$ is a function, and since we have $f(\gamma)=x_\gamma\in X_\gamma$, $f$ is a choice function.
:::

Note that in the part proving the well-ordering principle from Zorn's lemma, we did not really *construct* the relation $\preceq$; rather, we proved its existence in a certain way. Such proofs are called *existence proofs*. In contrast, there are proofs in mathematics which, in order to present a particular object, *construct* it. Such proofs are called *constructive*. The basis of our method in this book for introducing the various sets of numbers is constructive proofs, and so we have in fact been dealing with the *construction of numbers*.

## 6.4 Exercises



::: حاشیه-آزاد
Using the [[axiom of choice]] one can prove the Banach–Tarski paradox. This paradox is in fact a theorem in geometry according to which an orange can be partitioned into finitely many pieces and those pieces reassembled so as to obtain two oranges exactly like the first one!
:::

::: تمرین #x6-4-1 [محض]
Let $A$ and $B$ be two nonempty [[set|sets]]. Prove that there exists a [[function]] from $A$ into $B$.
--- راهنمایی 1
Take a fixed member of $B$ and send every member of $A$ to it.

--- پاسخ
Since $B$ is nonempty, it has a member, say $b_0\in B$. Let $f=A\times\{b_0\}=\{(a,b_0):a\in A\}$. For every $a\in A$ there is exactly one pair in $f$ with first coordinate $a$, namely $(a,b_0)$. So $f$ is a function on $A$ into $B$, and $f(a)=b_0$ for every $a\in A$. Note that here we have made only one choice, and the axiom of choice is not needed.
:::

::: تمرین #x6-4-2 [محض]
Let $A$ be an arbitrary set with more than one member. Prove that there exists a [[one-to-one]] correspondence $f$ between $A$ and $A$ such that for every $a\in A$ we have $f(a)\neq a$.
--- راهنمایی 1
If $A$ is finite, permute its members “cyclically”. In general, consider the family of all one-to-one correspondences without fixed points from a subset of $A$ to itself, ordered by inclusion, and apply Zorn's lemma (@st62).

--- راهنمایی 2
For a maximal element $g$ with domain $M$, if $A\setminus M$ has at least two members, swap two of them with each other. If $A\setminus M$ has only one member, say $x$, insert $x$ in the middle of an “arrow” $m\mapsto g(m)$: $m\mapsto x\mapsto g(m)$.

--- پاسخ
Let $\mathcal{D}$ be the set of all functions $g$ whose domain, $D_g$, is a subset of $A$, such that $g$ is a one-to-one correspondence between $D_g$ and $D_g$ and for every $x\in D_g$ we have $g(x)\neq x$. We regard functions as sets of ordered pairs and order $\mathcal{D}$ by the relation $\subseteq$. The empty function is a member of $\mathcal{D}$, so $\mathcal{D}\neq\phi$.

Let $\mathcal{C}$ be a chain in $\mathcal{D}$ and $G=\bigcup\mathcal{C}$. If $(x,y)$ and $(x,y')$ are in $G$, then they lie in some $g_1,g_2\in\mathcal{C}$, and since, say, $g_1\subseteq g_2$, both are in $g_2$, and hence $y=y'$. So $G$ is a function, and its domain is $D=\bigcup_{g\in\mathcal{C}}D_g$. In the same way $G$ is one-to-one. If $x\in D$ then $x\in D_g$ for some $g\in\mathcal{C}$, and hence $G(x)=g(x)\in D_g\subseteq D$ and $G(x)\neq x$. Also $x=g(z)=G(z)$ for some $z\in D_g$, so $G$ is onto $D$. Therefore $G\in\mathcal{D}$ and $G$ is an upper bound of $\mathcal{C}$. By Zorn's lemma (@st62), $\mathcal{D}$ has a maximal element, say $g$. Let $M=D_g$.

If $A\setminus M$ has two distinct members $x$ and $y$, then $g\cup\{(x,y),(y,x)\}$ is a member of $\mathcal{D}$ that strictly contains $g$, and this contradicts the maximality of $g$. So $A\setminus M$ has at most one member.

If $A\setminus M=\phi$, then $f=g$ is the required correspondence. If $A\setminus M=\{x\}$, then since $A$ has more than one member, $M\neq\phi$. Take a member $m\in M$ and put
$$f=\big(g\setminus\{(m,g(m))\}\big)\cup\{(m,x),(x,g(m))\}.$$
Then $f$ is a function on $A=M\cup\{x\}$. The values of $f$ are $g(z)$ for $z\in M\setminus\{m\}$ (which are pairwise distinct and different from $g(m)$), $x$ (which is not in $M$) and $g(m)$. So $f$ is one-to-one and its range is $\big(M\setminus\{g(m)\}\big)\cup\{x,g(m)\}=A$. Also $f(m)=x\neq m$, $f(x)=g(m)\in M$ and hence $f(x)\neq x$, and for the other $z$ we have $f(z)=g(z)\neq z$. So $f$ is a one-to-one correspondence between $A$ and $A$ without fixed points.

Note that if $A=\{a_1,\ldots,a_n\}$ is finite ($n\geq 2$), then even without the axiom of choice the function $f(a_i)=a_{i+1}$ for $i<n$ and $f(a_n)=a_1$ does the job.
:::

::: تمرین #x6-4-3 [محض]
Give an example of an order relation on $\mathbb{N}\times~\mathbb{N}$ that makes it [[well-ordered]].
--- راهنمایی 1
Try the “dictionary” order: first compare the first coordinates and, if they are equal, the second coordinates.

--- راهنمایی 2
To find the minimum of a nonempty subset, apply the well-ordering @st9 twice: once for the first coordinates and once for the second coordinates.

--- پاسخ
We define the relation $\preceq$ on $\mathbb{N}\times\mathbb{N}$ as follows:
$$(a,b)\preceq(c,d)\Longleftrightarrow a<c\ \vee\ (a=c\wedge b\leq d).$$
This relation is reflexive, because $b\leq b$. It is anti-symmetric, because if $(a,b)\preceq(c,d)$ and $(c,d)\preceq(a,b)$, then $a<c$ and $c<a$ cannot both hold, and $a<c$ is not compatible with $c=a$ either, so $a=c$ and then $b\leq d\leq b$, that is, $b=d$. It is transitive, because if $(a,b)\preceq(c,d)\preceq(e,g)$ then either $a<e$, or $a=c=e$ and $b\leq d\leq g$. So $\preceq$ is an order relation.

Now let $S$ be a nonempty subset of $\mathbb{N}\times\mathbb{N}$. The set $\{a:\exists b\,(a,b)\in S\}$ is a nonempty subset of $\mathbb{W}$ and by @st9 has a least element, say $a_0$. Then the set $\{b:(a_0,b)\in S\}$ is nonempty and has a least element, say $b_0$. So $(a_0,b_0)\in S$. If $(a,b)\in S$ then $a_0\leq a$. If $a_0<a$ then $(a_0,b_0)\preceq(a,b)$, and if $a=a_0$ then $b_0\leq b$ and again $(a_0,b_0)\preceq(a,b)$. Therefore $(a_0,b_0)$ is the minimum of $S$, and $(\mathbb{N}\times\mathbb{N},\preceq)$ is well-ordered.
:::

::: تمرین #x6-4-4 [محض]
Give an example of an order relation on $\mathbb{Q}$ that makes it well-ordered.
--- راهنمایی 1
The usual order of $\mathbb{Q}$ does not work, because, for example, the set of positive rational numbers has no minimum. Associate with each rational number a pair of integers by means of a “canonical representation” $[(p,q)]$ with the smallest natural denominator $q$.

--- راهنمایی 2
Assign to each rational number the “height” $h=|p|+q$. For each height there are only finitely many rational numbers. Compare the numbers first by height and then by the numerator $p$.

--- پاسخ
Every rational number $r$ has a representative $(x,y)$ with $y\in\mathbb{N}$, because $(x,y)\simeq(-x,-y)$. By @st9 there is a smallest $y\in\mathbb{N}$ such that $(x,y)\in r$ for some $x\in\mathbb{Z}$. We call this $y$ $q(r)$. The number $x$ with this denominator is unique, because if $(x,y)\simeq(x',y)$ then $xy=yx'$, and since $y\neq0$ we have $x=x'$. We call this $x$ $p(r)$. So $r=[(p(r),q(r))]$ and the map $r\mapsto(p(r),q(r))$ is one-to-one. We put $h(r)=|p(r)|+q(r)\in\mathbb{N}$. Since $q(r)=h(r)-|p(r)|$, the map $r\mapsto(h(r),p(r))$ is one-to-one as well.

We define the relation $\preceq$ on $\mathbb{Q}$ as follows:
$$r\preceq s\Longleftrightarrow h(r)<h(s)\ \vee\ \big(h(r)=h(s)\wedge p(r)\leq p(s)\big),$$
where $\leq$ is the usual order of $\mathbb{Z}$. As in @x6-4-3, this relation is reflexive and transitive, and its anti-symmetry follows from the fact that $r\mapsto(h(r),p(r))$ is one-to-one. So $\preceq$ is an order relation.

Let $S\subseteq\mathbb{Q}$ be nonempty. By @st9 the set $\{h(r):r\in S\}$ has a least element, say $h_0$. For every $r\in S$ with $h(r)=h_0$ we have $-h_0\leq p(r)\leq h_0$, so the set $\{p(r)+h_0:r\in S,\ h(r)=h_0\}$ is a nonempty subset of $\mathbb{W}$ and by @st9 has a least element. If this least element is $p_0+h_0$, then the rational number $r_0\in S$ with $h(r_0)=h_0$ and $p(r_0)=p_0$ is, by the definition of $\preceq$, the minimum of $S$. Therefore $(\mathbb{Q},\preceq)$ is well-ordered.
:::

::: تمرین #x6-4-5 [محض]
Let $(A,\preceq)$ be a totally [[ordered set]] and $A=\{a_1,\ldots,a_n\}$, where $n\in~\mathbb{N}$. Prove that $A$ is well-ordered.
--- راهنمایی 1
Is a partial order on a two-member set in which the two members are not comparable a well-order? See the margin note after the definition of well-ordered.

--- راهنمایی 2
If the order is total, show by induction on $k$ that every set $\{b_1,\ldots,b_k\}\subseteq A$ has a minimum.

--- پاسخ
The assumption that the order is total is needed: the statement is not true for partial orders. Let $A=\{a_1,a_2\}$ with $a_1\neq a_2$, and let $\preceq$ be the equality relation. This is a partial order, but $\{a_1,a_2\}$ has no minimum. In fact every well-ordered set is a chain.

We take the property $F(k)$, for $k\in\mathbb{N}$, to be: “every set of the form $\{b_1,\ldots,b_k\}$ with $b_i\in A$ has a minimum”. $F(1)$ is true, because $b_1$ is the minimum of $\{b_1\}$. Suppose $F(k)$ is true and let $B=\{b_1,\ldots,b_k,b_{k+1}\}$. By the induction hypothesis $\{b_1,\ldots,b_k\}$ has a minimum, say $m$. Since $\preceq$ is total, $m\preceq b_{k+1}$ or $b_{k+1}\preceq m$. In the first case $m$, and in the second case $b_{k+1}$, is the minimum of $B$ (in the second case use transitivity). So $F(k+1)$ is true, and by induction $F(k)$ holds for every $k\in\mathbb{N}$.

Now every nonempty subset $S$ of $A=\{a_1,\ldots,a_n\}$ is of the form $\{a_{i_1},\ldots,a_{i_k}\}$ with $1\leq k\leq n$, and hence has a minimum. So $A$ is well-ordered.
:::

::: تمرین #x6-4-6 [محض]
Let $(A,\preceq)$ be a totally ordered set. Prove that $A$ is well-ordered if and only if there is no sequence $\{a_n\}$ in $A$ such that $a_1\succ a_2\succ a_3\succ\ldots$.
--- راهنمایی 1
If $A$ is well-ordered, consider the set of terms of the sequence and look at its minimum.

--- راهنمایی 2
For the converse, suppose $S$ is a nonempty subset with no minimum. Using a choice function on the nonempty subsets of $A$, build the sequence inductively: each time choose a member of $S$ that is smaller than the previous term.

--- پاسخ
The assumption that the order is total is needed. If $\preceq$ is only partial, the statement is not true: in $A=\{a,b\}$ with $a\neq b$ and $\preceq$ equal to the equality relation, there is no strictly decreasing sequence, but $A$ is not well-ordered.

Suppose $A$ is well-ordered and there is a sequence with $a_1\succ a_2\succ\ldots$. The set $\{a_n:n\in\mathbb{N}\}$ is nonempty and has a minimum, say $a_k$. But $a_{k+1}\prec a_k$, and this contradicts $a_k$ being the minimum.

Conversely, suppose $A$ is not well-ordered. Then there is a nonempty subset $S$ that has no minimum. For every $x\in S$ put $T_x=\{y\in S:y\prec x\}$. Since $x$ is not the minimum of $S$, there is a $y\in S$ such that $x\not\preceq y$, and since the order is total, $y\prec x$. So $T_x\neq\phi$. By the axiom of choice there is a choice function, say $c$, for the family of nonempty subsets of $A$. We define the sequence inductively as follows: $a_1=c(S)$ and $a_{n+1}=c(T_{a_n})$. By induction all the $a_n$ are in $S$ and $a_{n+1}\in T_{a_n}$, that is, $a_{n+1}\prec a_n$. So $a_1\succ a_2\succ a_3\succ\ldots$, which is contrary to the assumption. Therefore $A$ is well-ordered.
:::

::: تمرین #x6-4-7 [محض]
Let $(A,\preceq)$ be a well-ordered set. For $a,b\in A$ we call the element $a\in A$ the ⟦ix-300⟧⟦/⟧ *father* of $b$ if $a$ is the minimum of the set $\{x\in A: b\prec x\}$. Does every element of $A$ have a father? If not, at most how many elements of $A$ are fatherless?
--- راهنمایی 1
$a$ is the father of $b$ means that $a$ is the “element immediately after” $b$. When is the set $\{x\in A:b\prec x\}$ empty?

--- پاسخ
Note that a well-ordered set is totally ordered. If the set $U_b=\{x\in A:b\prec x\}$ is nonempty, then by well-orderedness it has a minimum, and this minimum (which is unique) is the father of $b$. So $b$ is fatherless if and only if $U_b=\phi$, that is, no member is strictly greater than $b$. Since the order is total, this means that for every $x\in A$ we have $x\preceq b$, that is, $b$ is the greatest member of $A$.

Therefore every member of $A$ has a father, except the greatest member of $A$ (if it exists). The greatest member is unique, so at most one member of $A$ is fatherless. For example, in $\mathbb{W}$ everyone has a father (the father of $n$ is the number $n^+$), and in a finite nonempty well-ordered set exactly one member is fatherless.

--- جواب عددی: 1 | کادر: «the maximum number of fatherless elements»
:::

::: تمرین #x6-4-8 [محض]
Let $(A,\preceq)$ be a well-ordered set. For $a,b\in A$ we call the element $a\in A$ the ⟦ix-301⟧⟦/⟧ *son* of $b$ if $b$ is the minimum of the set $\{x\in A: a\prec x\}$. Does every element of $A$ have a son? If not, at most how many elements of $A$ are sonless?
--- راهنمایی 1
Note that $a$ is the son of $b$ if and only if $b$ is the father of $a$, that is, $a$ is the “element immediately before” $b$.

--- راهنمایی 2
Consider the minimum of $A$. Then, in the order of @x6-4-3 on $\mathbb{N}\times\mathbb{N}$, look at the elements $(k,1)$.

--- پاسخ
By definition, $a$ is the son of $b$ if and only if $b$ is the father of $a$ (@x6-4-7). Every member has at most one son: if $a\prec a'$ are both sons of $b$, then $a'\in\{x:a\prec x\}$ and $a'\prec b$, which contradicts $b$ being the minimum of this set.

Not every element has a son. If $A$ is nonempty, the minimum of $A$ has no son, because a son of $b$ must be strictly smaller than $b$. But the number of sonless elements has no bound and can even be infinite. For example, in $(\mathbb{N}\times\mathbb{N},\preceq)$ of @x6-4-3 every element $(k,1)$ is sonless. For $k=1$ this element is the minimum. For $k\geq2$, if $a$ is a son of $(k,1)$, then $a\prec(k,1)$ and hence $a=(j,m)$ with $j<k$. But then $a\prec(j,m+1)\prec(k,1)$, and hence $(k,1)$ is not the minimum of $\{x:a\prec x\}$. So there are infinitely many sonless elements. By contrast, in $\mathbb{W}$ only $0$ is sonless, because every $n\neq0$ is of the form $p^+$ and $p$ is its son.
:::

::: تمرین #x6-4-9 [محض]
Prove that [[principle of mathematical induction|induction]] holds in every well-ordered set.
--- راهنمایی 1
First write down the appropriate form of induction for a well-ordered set: if a member is in $S$ whenever all the members smaller than it are in $S$, then $S$ is the whole set.

--- راهنمایی 2
Arguing by contradiction, consider the minimum of the set $A\setminus S$.

--- پاسخ
The form of induction in a well-ordered set $(A,\preceq)$ is as follows: suppose $S\subseteq A$ and for every $a\in A$ we have
$$\{x\in A:x\prec a\}\subseteq S\Rightarrow a\in S.$$
Then $S=A$. (For the minimum of $A$ the set on the left is empty, so this condition also contains the “base of the induction”.)

Proof. Suppose, for a contradiction, that $A\setminus S\neq\phi$. Since $A$ is well-ordered, $A\setminus S$ has a minimum, say $a$. If $x\prec a$ then $x\notin A\setminus S$, for otherwise $a\preceq x$, and together with $x\prec a$ this gives a contradiction. So $x\in S$. That is, $\{x:x\prec a\}\subseteq S$, and by the assumption $a\in S$, which contradicts $a\in A\setminus S$. So $S=A$.

Note that the simple form “base and step to the father” is not sufficient in general. For example, in $(\mathbb{N}\times\mathbb{N},\preceq)$ of @x6-4-3 the set $S=\{(1,m):m\in\mathbb{N}\}$ contains the minimum and, along with each member, also contains its father, but $S\neq\mathbb{N}\times\mathbb{N}$. In $\mathbb{W}$ every nonzero member has a son, and hence these two forms are equivalent.
:::

::: تمرین #x6-4-10 [محض]
Prove directly that the axiom of choice implies the [[well-ordering principle]].
--- راهنمایی 1
Let $c$ be a choice function for the nonempty subsets of $X$. The idea is to “line up” the members of $X$ one by one: the first member is $c(X)$, the second is $c$ of the rest, and so on. To make this idea precise, consider the well-ordered subsets $(Y,\leq_Y)$ of $X$ such that for every $y\in Y$ we have $y=c(X\setminus\{z\in Y:z<_Yy\})$.

--- راهنمایی 2
Prove that of any two such sets, one is an “initial segment” of the other. Then consider the union of all of them and show that it is itself of the same kind and is equal to $X$.

--- پاسخ
If $X=\phi$, the empty relation well-orders $X$. Suppose $X\neq\phi$. By the axiom of choice there is a choice function, say $c$, for the family of nonempty subsets of $X$, that is, $c(T)\in T$ for every $\phi\neq T\subseteq X$. For an ordered set $(Y,\leq_Y)$ and $y\in Y$ we put $Y_{<y}=\{z\in Y:z<_Yy\}$. We call a pair $(Y,\leq_Y)$, where $Y\subseteq X$ and $(Y,\leq_Y)$ is well-ordered, a *$c$-chain* if for every $y\in Y$ we have $y=c(X\setminus Y_{<y})$. (This set is nonempty, because it contains $y$.)

Claim. If $Y$ and $Z$ are two $c$-chains, then one is an initial segment of the other, that is, say, $Y\subseteq Z$, the order $\leq_Y$ is the restriction of $\leq_Z$ to $Y$, and if $y\in Y$, $z\in Z$ and $z<_Zy$ then $z\in Y$.

Proof of the claim. Let $U$ be the set of all $u\in Y\cap Z$ such that $Y_{<u}=Z_{<u}$ and the two orders coincide on this set. First, $U$ is downward closed in $Y$: if $u\in U$ and $v<_Yu$, then $v\in Y_{<u}=Z_{<u}$, so $v\in Z$, and since the two orders coincide on $Y_{<u}$, we have $Y_{<v}=Z_{<v}$ and the two orders coincide on it as well. So $v\in U$. In the same way $U$ is downward closed in $Z$. Second, the two orders coincide on $U$: if $u,v\in U$ and $u<_Yv$ then $u\in Y_{<v}=Z_{<v}$, that is, $u<_Zv$.

Now suppose $U\neq Y$ and $U\neq Z$. Let $y$ be the minimum of $Y\setminus U$ in $Y$ and $z$ the minimum of $Z\setminus U$ in $Z$. We have $Y_{<y}=U$: if $w<_Yy$ then by the minimality of $y$ we have $w\in U$. Conversely, if $u\in U$ and $u\not<_Yy$, then since the order is total, $y\leq_Yu$, and since $U$ is downward closed, $y\in U$, which is impossible. In the same way $Z_{<z}=U$. So
$$y=c(X\setminus Y_{<y})=c(X\setminus U)=c(X\setminus Z_{<z})=z.$$
Then $y\in Y\cap Z$, $Y_{<y}=U=Z_{<y}$, and the two orders coincide on $U$. So $y\in U$, which is a contradiction. Therefore $U=Y$ or $U=Z$. If, say, $U=Y$, then $Y\subseteq Z$, the two orders coincide on $Y$, and $Y$ is downward closed in $Z$. The claim is proved.

Now let $W$ be the union of all $c$-chains. For $x,y\in W$ we define $x\leq y$ if, in some $c$-chain $Y$ containing both of them, we have $x\leq_Yy$. By the claim, the $c$-chains containing $x$ and $y$ are nested and their orders are compatible, so this definition does not depend on the choice of $Y$. Also any finitely many members of $W$ lie in a common $c$-chain (the largest of them), so $\leq$ is a total order on $W$.

Every $c$-chain $Y$ is an initial segment of $W$: if $y\in Y$, $w\in W$ and $w<y$, then $w$ is in some chain $Z$. If $Z\subseteq Y$ then $w\in Y$. Otherwise $Y$ is an initial segment of $Z$, and from $w<_Zy$ it follows that $w\in Y$.

$W$ is well-ordered: let $\phi\neq S\subseteq W$, $s\in S$, and let $Y$ be a chain containing $s$. Let $m$ be the minimum of $S\cap Y$ in $Y$. If $t\in S$ and $t<m$, then by the previous paragraph $t\in Y$, which contradicts the minimality of $m$. So, since the order is total, $m\leq t$ for every $t\in S$.

$W$ is itself a $c$-chain: if $w\in W$ and $Y$ is a chain containing $w$, then since $Y$ is an initial segment of $W$, $W_{<w}=Y_{<w}$, and hence $w=c(X\setminus W_{<w})$.

Finally, $W=X$. If not, let $x=c(X\setminus W)$ and consider $W'=W\cup\{x\}$ with the order that is $\leq$ on $W$ and in which $x$ is greater than all members of $W$. $W'$ is well-ordered (the minimum of a nonempty subset $S$ is the minimum of $S\cap W$ if this set is nonempty, and $x$ otherwise). Also for $w\in W$ we have $W'_{<w}=W_{<w}$, and for $x$ we have $W'_{<x}=W$ and $x=c(X\setminus W)$. So $W'$ is a $c$-chain, and hence $W'\subseteq W$, that is, $x\in W$, which is a contradiction. Therefore $X=W$ is well-ordered by the order $\leq$.
:::

::: تمرین #x6-4-11 [محض]
Prove that the axiom of choice and @onto2 are equivalent.
--- راهنمایی 1
One direction has been proved in the text (the proof of @onto2). For the other direction, from the family $\{X_\gamma\}_{\gamma\in\Gamma}$ build the set $X=\bigcup_{\gamma\in\Gamma}X_\gamma\times\{\gamma\}$ and the projection function $p:X\to\Gamma$ with $p(x,\gamma)=\gamma$.

--- پاسخ
The proof of @onto2 shows that the axiom of choice implies the statement of that theorem. Conversely, suppose every onto function is right invertible, and let $\{X_\gamma\}_{\gamma\in\Gamma}$ be a nonempty family of nonempty sets. Put $X=\bigcup_{\gamma\in\Gamma}\big(X_\gamma\times\{\gamma\}\big)$ and define $p:X\to\Gamma$ by $p(x,\gamma)=\gamma$. $p$ is a function, and since every $X_\gamma$ is nonempty, $p$ is onto. By the assumption there is a function $g:\Gamma\to X$ such that $p\circ g=\iota_\Gamma$. For every $\gamma\in\Gamma$ we have $g(\gamma)=(x,\gamma')$ with $x\in X_{\gamma'}$ and $\gamma'=p(g(\gamma))=\gamma$. So $g(\gamma)\in X_\gamma\times\{\gamma\}$. Now we define the function $f:\Gamma\to\bigcup_{\gamma\in\Gamma}X_\gamma$ so that $f(\gamma)$ is the first coordinate of $g(\gamma)$. Then $f(\gamma)\in X_\gamma$ for every $\gamma$, that is, $f$ is a choice function. So the axiom of choice holds, and the two statements are equivalent.
:::

::: تمرین #x6-4-12 [محض]
Prove that every [[partial order]] can be extended to a [[total order]].
--- راهنمایی 1
Consider the family of all partial orders on $A$ that contain $\preceq$, ordered by the relation $\subseteq$, and apply Zorn's lemma (@st62).

--- راهنمایی 2
If two members $a$ and $b$ are not comparable in a maximal order $R$, examine the order $R\cup\{(x,y):xRa\wedge bRy\}$.

--- پاسخ
Let $\preceq$ be a partial order on $A$, and let $\mathcal{E}$ be the set of all partial orders $R$ on $A$ with $\preceq\subseteq R$, ordered by $\subseteq$. $\preceq\in\mathcal{E}$, so $\mathcal{E}\neq\phi$.

If $\mathcal{C}$ is a nonempty chain in $\mathcal{E}$, then $R_0=\bigcup\mathcal{C}$ is in $\mathcal{E}$: it contains $\preceq$ and is therefore reflexive. If $(x,y),(y,z)\in R_0$, then these two pairs are in two members of $\mathcal{C}$, and since $\mathcal{C}$ is a chain, both lie in the larger of the two, say $R$. So by the transitivity of $R$ we have $(x,z)\in R\subseteq R_0$. In the same way the anti-symmetry of $R_0$ is proved. So $R_0$ is an upper bound of $\mathcal{C}$. (For the empty chain, $\preceq$ is an upper bound.) By Zorn's lemma, $\mathcal{E}$ has a maximal element, say $R$.

We claim that $R$ is total. Suppose $a,b\in A$ and neither $aRb$ nor $bRa$. Put
$$R'=R\cup\{(x,y):xRa\wedge bRy\}.$$
$R'$ is reflexive. It is anti-symmetric: suppose $(x,y),(y,x)\in R'$. If both are in $R$, then $x=y$. If $(x,y)\in R$ and $(y,x)$ is new, then $yRa$ and $bRx$, and hence $bRxRyRa$, that is, $bRa$, which is impossible. If both are new, then $bRx$ and $xRa$, and again $bRa$. It is transitive: suppose $(x,y),(y,z)\in R'$. If both are in $R$ the statement is clear. If $(x,y)\in R$ and $(y,z)$ is new, then $xRyRa$ and $bRz$, so $(x,z)$ is new. If $(x,y)$ is new and $(y,z)\in R$, then $xRa$ and $bRyRz$, so $(x,z)\in R'$. If both are new, then $bRy$ and $yRa$, and hence $bRa$, which is impossible. So $R'\in\mathcal{E}$. But $(a,b)\in R'\setminus R$ (because $aRa$ and $bRb$), so $R\subset R'$, which contradicts the maximality of $R$. Therefore $R$ is a total order that extends $\preceq$.
:::

::: تمرین #x6-4-13 [محض]
Prove that every vector space has a basis.
--- راهنمایی 1
Consider the family of all linearly independent subsets of the vector space, ordered by inclusion, and apply Zorn's lemma (@st62).

--- راهنمایی 2
A linear combination is always made of finitely many vectors. Use this point to show that the union of a chain is linearly independent.

--- پاسخ
Let $V$ be a vector space over a field $\mathbb{F}$, and let $\mathcal{L}$ be the family of all linearly independent subsets of $V$, with the relation $\subseteq$. Since $\phi\in\mathcal{L}$, this family is nonempty. If $\mathcal{C}$ is a chain in $\mathcal{L}$, then $L=\bigcup\mathcal{C}$ is linearly independent: if $\sum_{i=1}^k\lambda_iv_i=0$ with distinct $v_i\in L$, then every $v_i$ is in some member of $\mathcal{C}$, and since $\mathcal{C}$ is a chain, all of $v_1,\ldots,v_k$ lie in the largest of these finitely many members, which is linearly independent. So $\lambda_1=\ldots=\lambda_k=0$. Hence $L\in\mathcal{L}$ is an upper bound of $\mathcal{C}$, and by Zorn's lemma $\mathcal{L}$ has a maximal element, say $B$.

$B$ spans the space: if $v\in V$ is not a linear combination of members of $B$, then $B\cup\{v\}$ is linearly independent. For if $\lambda v+\sum\lambda_ib_i=0$ and $\lambda\neq0$, then $v=-\lambda^{-1}\sum\lambda_ib_i$, which is impossible. So $\lambda=0$, and by the independence of $B$ all the $\lambda_i$ are zero. This contradicts the maximality of $B$. So $B$ is linearly independent and spans $V$, that is, $B$ is a basis of $V$.
:::

::: حاشیه-آزاد
A [[field]] such as $\mathbb{F}$ is called algebraically closed if every polynomial with coefficients in $\mathbb{F}$ has a root in $\mathbb{F}$.
:::

::: تمرین #x6-4-14 [محض]
Prove that every field can be embedded in an algebraically closed field.
--- راهنمایی 1
This exercise requires familiarity with rings, ideals and polynomial rings. First recall that if $p$ is an irreducible polynomial over $\mathbb{F}$, then $\mathbb{F}[x]/(p)$ is a field containing (a copy of) $\mathbb{F}$ in which $p$ has a root. Then, for each non-constant polynomial $f$, take a separate variable $x_f$.

--- راهنمایی 2
In the polynomial ring in the variables $x_f$, the ideal generated by the polynomials $f(x_f)$ is proper. Using Zorn's lemma, find a maximal ideal containing it. The quotient is a field in which every polynomial over $\mathbb{F}$ has a root. Repeat this and take the union.

--- پاسخ
Algebraically closed means that every non-constant polynomial with coefficients in the field has a root in that field. Let $\mathbb{F}$ be a field. For each non-constant polynomial $f\in\mathbb{F}[x]$ take a variable $x_f$, and let $R$ be the ring of polynomials with coefficients in $\mathbb{F}$ in the variables $x_f$. Let $I$ be the ideal generated by all the $f(x_f)$.

$I$ is proper. Otherwise $1=\sum_{i=1}^kg_if_i(x_{f_i})$ with $g_i\in R$. By repeating the construction $\mathbb{F}[x]/(p)$ (where $p$ is an irreducible factor of the polynomial in question) we obtain a field $K\supseteq\mathbb{F}$ in which each $f_i$ has a root, say $\alpha_i$. Substituting $x_{f_i}=\alpha_i$ and zero for the other variables (which is a ring homomorphism $R\to K$) gives $1=0$ in $K$, which is impossible.

The family of proper ideals of $R$ that contain $I$ is ordered by $\subseteq$ and is nonempty. The union of a nonempty chain of them is an ideal and, since it does not contain $1$, is proper. By Zorn's lemma (@st62) there is a maximal ideal $M\supseteq I$. So $E_1=R/M$ is a field. The homomorphism $\mathbb{F}\to E_1$ is one-to-one (its kernel is an ideal of $\mathbb{F}$ not containing $1$), and so we regard $\mathbb{F}$ as sitting inside $E_1$. Every non-constant polynomial $f$ over $\mathbb{F}$ has the root $x_f+M$ in $E_1$, because $f(x_f)\in I\subseteq M$.

Repeat the same construction for $E_1$ to build $E_2\supseteq E_1$, and so on, obtaining $\mathbb{F}\subseteq E_1\subseteq E_2\subseteq\ldots$ (by means of the axiom of choice a maximal ideal is chosen at each step, and each $E_n$ is identified with its image in $E_{n+1}$). Let $E=\bigcup_{n}E_n$. Since any two members of $E$ lie in some $E_n$, $E$ is a field with the operations of the $E_n$. If $g$ is a non-constant polynomial with coefficients in $E$, its finitely many coefficients all lie in some $E_n$, and hence $g$ has a root in $E_{n+1}\subseteq E$. So $E$ is an algebraically closed field containing $\mathbb{F}$.
:::

::: تمرین #x6-4-15 [محض]
Let $A_1$, $\ldots$, $A_n$ be nonempty sets. Prove that $\prod_{i=1}^nA_i$ is nonempty. Can you prove this without using the axiom of choice?
--- راهنمایی 1
What happens if one of the $A_i$ is empty?

--- راهنمایی 2
Assuming the $A_i$ are nonempty, proceed by induction on $n$: extend a choice function for $n$ sets by adding a pair $(n+1,a)$.

--- پاسخ
If one of the $A_i$, say $A_j$, is empty, then there is no choice function, because $f(j)\in A_j$ is impossible. So $\prod_{i=1}^nA_i=\phi$. Therefore the assumption that the sets are nonempty is needed.

We prove the statement without using the axiom of choice, by induction on $n\in\mathbb{N}$. For $n=1$, since $A_1\neq\phi$ it has a member, say $a\in A_1$, and $\{(1,a)\}$ is a choice function. Suppose the statement is true for $n$ and $A_1,\ldots,A_{n+1}$ are nonempty. By the induction hypothesis there is a function $f\in\prod_{i=1}^nA_i$. Take a member $a\in A_{n+1}$. Then $f\cup\{(n+1,a)\}$ is a function on $\{1,\ldots,n+1\}$ whose value at $i$ is a member of $A_i$. So $\prod_{i=1}^{n+1}A_i\neq\phi$.

So the answer to the second question is yes: at each step only one choice is made and the number of steps is finite, so the axiom of choice is not needed. The axiom of choice becomes necessary for infinite families.
:::

::: تمرین #x6-4-16 [محض]
Let $(A,\preceq)$ be a totally ordered set of the form $A_1\cup A_2$. Prove that if $(A_1,\preceq)$ and $(A_2,\preceq)$ are well-ordered, then so is $(A,\preceq)$.
--- راهنمایی 1
Could a member of $A_1$ and a member of $A_2$ be incomparable?

--- راهنمایی 2
If $\preceq$ is total, for a nonempty subset $S$ compare the minima of $S\cap A_1$ and $S\cap A_2$ with each other.

--- پاسخ
The assumption that the order is total is needed: if $\preceq$ is only partial, the statement is not true. Let $A=\{a,b\}$ with $a\neq b$, $\preceq$ the equality relation, $A_1=\{a\}$ and $A_2=\{b\}$. Both $A_1$ and $A_2$ are well-ordered, but $\{a,b\}$ has no minimum.

Let $S\subseteq A$ be nonempty. If $S\cap A_2=\phi$ then $S\subseteq A_1$, and the minimum of $S$ in $A_1$ is the minimum of $S$. Similarly if $S\cap A_1=\phi$. Otherwise consider the minimum $m_1$ of $S\cap A_1$ and the minimum $m_2$ of $S\cap A_2$, and take $m$ to be the smaller of $m_1$ and $m_2$ (the order is total). If $s\in S$ then $s\in A_1$ or $s\in A_2$. In the first case $m\preceq m_1\preceq s$ and in the second case $m\preceq m_2\preceq s$. So $m\in S$ is the minimum of $S$, and $(A,\preceq)$ is well-ordered.
:::

::: تمرین #x6-4-17 [محض]
Let $A$ and $B$ be two nonempty sets. Give a [[family]] $\mathcal{F}$ of functions defined on $A$ into $B$ such that for all $f_1,f_2\in{\mathcal{F}}$ with $f_1\neq f_2$ and every $a\in A$ we have $f_1(a)\neq f_2(a)$, and moreover for every function $g$ on $A$ into $B$ there exists a function $f\in{\mathcal{F}}$ such that $g(a)=f(a)$ for some $a\in A$.
--- راهنمایی 1
Consider the simplest functions from $A$ to $B$: the constant functions.

--- پاسخ
Let $\mathcal{F}=\{c_b:b\in B\}$, where $c_b:A\to B$ is the constant function $c_b(a)=b$. If $c_b\neq c_{b'}$ then $b\neq b'$, and hence for every $a\in A$ we have $c_b(a)=b\neq b'=c_{b'}(a)$. Now let $g$ be an arbitrary function on $A$ into $B$. Since $A$ is nonempty, it has a member, say $a_0\in A$. Put $f=c_{g(a_0)}\in\mathcal{F}$. Then $f(a_0)=g(a_0)$. So $\mathcal{F}$ has both properties. Note that here the axiom of choice is not needed.
:::

# Chapter 7 · Cardinal Numbers

## 7.1 Introduction



At last we have reached a stage at which we can talk about the concepts of *finite* and *infinite*. Talking about the finite may be easier, since it agrees with our intuition and the extent of our understanding.

::: حاشیه-نقل‌قول
Nature is an infinite sphere whose centre is everywhere and whose circumference is nowhere.
گوینده: Blaise Pascal
:::

But in any case, we understand the one only when we have also understood the other well. So dealing with both is important, and neither can be dispensed with. But which one is more suitable to start with? The finite or the infinite?

Just as we use numbers to count finite quantities, we want to create new symbols with which we can count the various infinities too. But do infinities differ from one another? After all, however the concept of infinity is expressed, it will surely be something unique. Is that really so?

Let us, for a moment, behave like a child unfamiliar with numbers, or like a human being who as yet knew neither how to read nor how to count. Does it seem obvious to us that for counting we need different things? Might we not think that a single unique thing is enough to count all the objects in the world?

::: حاشیه-نقل‌قول
The real difficulty rests on the fact that only finitely many angels can dance on the point of a needle, whereas a mathematician is more inclined to be interested only in the problem of the infinite angel.
گوینده: Derrick Henry Lehmer
سال‌ها: 23 Feb 1905 – 22 May 1991
:::

What matters is how, if we are not familiar with numbers at all, we can have any idea of counting.

Apparently we, both as children and as humankind across the span of history, first became familiar with *comparison* and then turned to *counting*.

A child who does not know how to count can compare two bowls of apples, one with very few apples and the other with many, and humans who were not familiar with counting certainly had a correct sense of few and many too; indeed all their quarrels were due to this very quantitative and comparative understanding.

But how can one compare without counting? When a flock of sheep went out to graze in the [[field|fields]], people naturally had a way of checking whether they had all come back. One may guess that for each sheep a stone was [[set]] aside, and on their return, by comparing the stones with the sheep, they realised whether all were there or a sheep was missing. And after grasping the differences between quantities, they set about naming the different quantities.

We too, faced with infinity, will act like a child unfamiliar with numbers or a human who did not know how to count. First we understand the infinities, then we compare them with each other, and finally, if we find that they differ, we will give each of them a name. Naturally, as usual, once our objects have gained official status, we will also turn to operations on them.

## 7.2 Finite and Infinite Sets



As one would expect, we must compare before counting, and the best method of comparison is [[one-to-one]] correspondence.

::: تعریف
Let $A$ and $B$ be two arbitrary [[set|sets]] in $\mathcal{V}$. $A$ is called ⟦ix-302⟧⟦/⟧ *equinumerous* or ⟦ix-303⟧⟦/⟧ *equipotential* with $B$, and we write ⟦sym-70⟧⟦/⟧$A\simeq B$, if there exists a [[one-to-one correspondence]] from $A$ onto $B$.
:::

::: مثال
The set $A=\{1,2,3\}$ is equinumerous with the set $B=\{a,b,c\}$, because one can define a one-to-one correspondence $f:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail B$ by $f(1)=a$, $f(2)=b$ and $f(3)=c$.
:::

::: حاشیه-نقل‌قول
The progress of mathematics can be viewed as progress from the infinite to the finite.
گوینده: Gian-Carlo Rota
سال‌ها: 27 April 1932 – 18 April 1999
:::

But can a set be equinumerous with a proper [[subset]] of itself?

::: مثال
The set $\mathbb{N}$ is equinumerous with the set of even numbers, $\mathbb{E}$, because one can define a one-to-one correspondence $f:\mathbb{N}\twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail\mathbb{E}$ by $f(n)=2n$.
:::

::: مثال
The set $\mathbb{N}$ is equinumerous with the set $\mathbb{Z}$, because one can define a one-to-one correspondence $f:\mathbb{N}\twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail\mathbb{Z}$ by $f(n)=(-1)^n\lfloor\frac{n}2\rfloor$.
:::

::: حاشیه-آزاد
By $\lfloor x\rfloor$ we mean the *integer part* of the number $x$, or the *floor* of $x$, which equals the greatest [[integers|integer]] less than or equal to $x$.
:::

These two examples give a suitable suggestion for defining the infinite. Why does it happen that $\mathbb{N}$ is equinumerous with $\mathbb{Z}$? Would we expect such a situation to arise for finite sets as well?

::: تعریف
A set $A$ is called ⟦ix-304⟧⟦/⟧ *infinite* if it is equinumerous with a proper subset of itself. Otherwise $A$ is called ⟦ix-305⟧⟦/⟧ *finite*.
:::

::: قضیه #infinite
A set $A$ is infinite if and only if there exists a one-to-one, non-onto [[function]] $f$ from $A$ into $A$.
:::

::: اثبات @infinite
Suppose $A$ is infinite. Then there exists a proper subset $B$ of $A$ such that $A\simeq B$, and so there exists a one-to-one correspondence $f:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail B$. But $f(A)=B\subset A$, and consequently $f$ is not onto.

Conversely, suppose there exists a one-to-one, non-onto function $f$ from $A$ into $A$. Then, putting $B=f(A)$, we have $B\subset A$, and so $A\simeq B$, where $B$ is a proper subset of $A$.
:::

::: حاشیه-نقل‌قول
We often hear that mathematics consists mainly of “proving theorems.” Is a writer's job mainly that of “writing sentences”?
گوینده: Gian-Carlo Rota
:::

Hence $\mathbb{N}$ and $\mathbb{Z}$ are infinite sets. We can also say that, for example, the set $\phi$ and the set $\{a\}$, where $a$ is an arbitrary object, are finite (why?).

In this way the relation $\simeq$ between sets is defined. We were interested in regarding sets that are in one-to-one correspondence with each other as the same, so we expect the relation of being equinumerous between sets to be an [[equivalence relation]].

::: قضیه #st63
$\simeq$ is an equivalence relation between sets.
:::

::: اثبات @st63
$i$. Let $A$ be an arbitrary set. The function $\iota_A:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail A$ is a one-to-one correspondence from $A$ onto $A$, and so $A\simeq A$.

$ii$. Suppose $A$ is equinumerous with $B$. Then there exists a one-to-one correspondence $f:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail B$. Then $f^{-1}:B \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail A$ is a one-to-one correspondence from $B$ onto $A$, and so $B$ is equinumerous with $A$.

$iii$. Suppose $A$ is equinumerous with $B$ and $B$ is equinumerous with $C$. Then there exist one-to-one correspondences $f:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail B$ and $g:B \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail C$, and so $g\circ f:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail C$ is a one-to-one correspondence from $A$ onto $C$. So $A$ is equinumerous with $C$.
:::

::: حاشیه-آزاد
*A mathematician had organised a competition and announced that he would give a prize of infinitely many tomans to the winner. When the winner was known, he turned to him and said: “Very well. You will receive one toman today, $\frac12$ a toman tomorrow, $\frac13$ of a toman the day after tomorrow, …!”*
:::

In view of the above theorem, instead of saying that $A$ is equinumerous with $B$, we can say that $A$ and $B$ are equinumerous with each other. Now that being equinumerous is an equivalence relation, we can form the [[equivalence class|equivalence classes]] under this equivalence relation. If $[A]_\simeq$ is the equivalence class with representative $A$, what is common to the members of this equivalence class? For example, the equivalence class $[\{\Box,\circ\}]_\simeq$ consists of all sets that are in one-to-one correspondence with $\{\Box,\circ\}$. We already know that such sets all have *2 members*; but if we did not know 2, we could now regard it as precisely this concept common to these sets. In fact, now that we have noticed that the number of members of all sets such as $\{\Box,\circ\}$, $\{.,*\}$, $\{x,y\}$, $\{ \clubsuit , \diamondsuit \}$, $\ldots$ is the same, we can *name* this common number and, for example, denote it by 2. But how should we introduce this common concept? What all these sets have in common is precisely the equivalence class $[\{\Box,\circ\}]_\simeq$, because
$$[\{\Box,\circ\}]_\simeq=[\{.,*\}]_\simeq=[\{x,y\}]_\simeq= [\{ \clubsuit , \diamondsuit \}]_\simeq=\ldots$$
and one can define 2 to be $[\{\Box,\circ\}]_\simeq$; this definition is independent of which representative we take for the equivalence class. For example, with this definition $2=[\{1,2\}]_\simeq$, and so $\{1,2\}\in 2$.

::: حاشیه-آزاد
Don't be surprised. No mistake has been made. Nor is anything being called into question. If you don't like this 2 to be the same 2 that we built in the [[Peano axioms]], you can write it in some other way. But in any case there is a correspondence between those numbers and these.
:::

::: تعریف
Let $A$ be an arbitrary set. The ⟦ix-306⟧⟦/⟧ *cardinal number* of $A$, denoted by ⟦sym-71⟧⟦/⟧${\mathrm{Card}(A)}$, is defined to be $[A]_\simeq$.
:::

Cardinal numbers are usually denoted by letters such as ⟦sym-72⟧⟦/⟧$\mathfrak{a}$, $\mathfrak{b}$, $\mathfrak{c}$ and so on. So when we say, for example, let $\mathfrak{a}$ be an arbitrary cardinal number, we mean let $A$ be an arbitrary set and $\mathfrak{a}={\mathrm{Card}(A)=[A]_\simeq}$. In such a case we say that $A$ is a representative of $\mathfrak{a}$.

::: حاشیه-آزاد
Note the difference between $\mathfrak{a}$ and a. $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ are German Gothic letters, whose capitals are ⟦sym-73⟧⟦/⟧$\mathfrak{A}$, $\mathfrak{B}$ and $\mathfrak{C}$.
:::

::: قضیه #st64
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers. Then $\mathfrak{a}~=~\mathfrak{b}$ if and only if there exist a representative $A_0$ of $\mathfrak{a}$ and a representative $B_0$ of $\mathfrak{b}$ such that $A_0\simeq B_0$. And in such a case every representative of $\mathfrak{a}$ is equinumerous with every representative of $\mathfrak{b}$.
:::

::: اثبات @st64
Let $\mathfrak{a}~={\mathrm{Card}(A)=[A]_\simeq}$ and $\mathfrak{b}~={\mathrm{Card}(B)=[B]_\simeq}$. Then $\mathfrak{a}~=~\mathfrak{b}$ if and only if $[A]_\simeq=[B]_\simeq$. But the latter equality is equivalent to every representative of $[A]_\simeq$ being equinumerous with every representative of $[B]_\simeq$.
:::

Instead of this long statement of the theorem, we often say that the equality of cardinal numbers *is independent of the choice of representatives*.

::: حاشیه-آزاد
In 1895 Cantor set about developing his theory of cardinal numbers. (**Georg Ferdinand Ludwig Philipp Cantor**, 3 March 1845 – 6 Jan 1918)
:::

Now let us increase our knowledge of finite and infinite sets a little.

::: قضیه #superset
Let $A$ and $B$ be two arbitrary sets, $A\subseteq B$, and let the set $A$ be infinite. Then $B$ is infinite too.
:::

::: اثبات @superset
Since $A$ is infinite, by @infinite there exists a one-to-one, non-onto function $f$ from $A$ into $A$. Now define $g:B\to B$ by
$$g(b) = \left\{ \begin{array}{lcr}f(b) & b\in A\\ b & \quad b\in B\setminus A\\ \end{array}\right. \hspace{1cm}$$
$g$ is well defined, because if $b=b'$ then $b,b'\in A$ or $b,b'\in B\setminus A$. In the first case, since $f$ is a function, we have $g(b)=g(b')$, and in the second case obviously $g(b)=g(b')$.

Also, $g$ is one-to-one, because if $g(b)=g(b')$ then either $b$ and $b'$ are both in $A$, or both in $B\setminus A$, or one is in $A$ and the other in $B\setminus A$. In the first case the one-to-oneness of $f$ implies that $b=b'$, in the second case obviously $b=b'$, and the third case cannot happen at all.

Moreover, we have
$$\begin{eqnarray*} g(B)&=&g(A\cup(B\setminus A))\\&=&g(A)\cup g(B\setminus A)\\ &=&f(A)\cup(B\setminus A)\\&\subset& A\cup(B\setminus A)\\&=&B.\end{eqnarray*}$$
So $g$ is not onto.
:::

::: نتیجه #st65
Let $A$ and $B$ be two arbitrary sets, $A\subseteq B$, and let the set $B$ be finite. Then $A$ is finite too.
:::

::: اثبات @st65
Suppose $A$ is infinite. Then by the above theorem $B$ must be infinite too, which is a contradiction.
:::

::: نتیجه #corfin
Let $A\simeq B$. Then $A$ is (in)finite if and only if $B$ is.
:::

::: حاشیه-آزاد
Prove that $A$ is finite if and only if $B$ is.
:::

::: اثبات @corfin
Suppose $A$ is infinite. By @infinite there exists a one-to-one, non-onto function $f$ from $A$ into $A$. On the other hand, since $A\simeq B$, there exists a one-to-one correspondence $g$ from $A$ onto $B$. Define the function $h$ as $g\circ f\circ g^{-1}$. Obviously $h$ is a function, and the one-to-oneness of $f$ and $g$ implies the one-to-oneness of $h$. Also we have
$$\begin{eqnarray*} h(B)&=&(g\circ f\circ g^{-1})(B)\\&=&g(f(g^{-1}(B)))\\&=&g(f(A))\\&\subset& g(A)\\&=&B.\end{eqnarray*}$$
So $h$ is a one-to-one, non-onto function from $B$ into $B$, and so $B$ is infinite. Now, since $\simeq$ is [[symmetric]], by the same argument the infiniteness of $B$ implies the infiniteness of $A$.
:::

We expect that adding or removing one member does not change whether a set is finite or infinite. In other words,

::: حاشیه-آزاد
Also, if $A$ is finite and $a_0\in A$, then $A\setminus\{a_0\}$ is finite too.
:::

::: قضیه #st66
Let $A$ be an infinite set and $a_0\in A$. Then $A\setminus\{a_0\}$ is infinite too.
:::

::: اثبات @st66
Since $A$ is infinite, there exists a one-to-one, non-onto function $f$ from $A$ into $A$. Now one of the following two cases occurs.

$i$. $a_0\in f(A)$.

In this case there is an $a_1$ in $A$ such that $a_0=f(a_1)$. Take a fixed element $a_2$ in the nonempty set $A\setminus f(A)$ and define the function
$$g:A\setminus\{a_0\}\to A\setminus\{a_0\}$$
by
$$g(a) = \left\{ \begin{array}{lcr}f(a) & a\neq a_1\\ a_2 & a=a_1\\ \end{array}\right. \hspace{1cm}$$
Then the well-definedness of $g$ is obvious, and moreover $g$ is a one-to-one function, because if $g(a)=g(a')$ then either $a$ and $a'$ are both equal to $a_1$, or neither is equal to $a_1$, or one of them is equal to $a_1$ and the other is not. In the first case obviously $a=a'$; in the second case, by the one-to-oneness of $f$, we have $a=a'$; and the third case does not occur at all, since $a_2\notin f(A)$. Also we have
$$\begin{eqnarray*} g(A\setminus\{a_0\})&=&f(A\setminus\{a_0,a_1\})\cup\{a_2\}\\&\subset& A\setminus\{f(a_0),a_0\}\cup\{a_2\}\\&\subseteq& A\setminus\{a_0\}.\end{eqnarray*}$$
and so $g$ is not onto.

$ii$. $a_0\notin f(A)$.

In this case we put $g=f|_{A\setminus\{a_0\}}$. Then $g$ is a one-to-one, non-onto function from $A\setminus\{a_0\}$ into $A\setminus\{a_0\}$.
:::

::: نتیجه #st67
Let $A$ be a finite set and $a_0\notin A$. Then $A\cup\{a_0\}$ is finite too.
:::

::: اثبات @st67
Suppose $A\cup\{a_0\}$ is infinite. By the above theorem $A=(A\cup\{a_0\})\setminus\{a_0\}$ would be infinite too, which is a contradiction.
:::

::: نتیجه #st68
For every $n\in~\mathbb{N}$ the set ⟦sym-74⟧⟦/⟧$\mathbb{N}_n=\{1,\ldots,n\}$ is finite.
:::

::: اثبات @st68
We proceed by [[principle of mathematical induction|induction]] on $n$. For $n=1$ the statement holds, since $\{1\}$ has no nonempty proper subset. Suppose $\mathbb{N}_n$ is finite. By the above corollary $\mathbb{N}_{n+1}=\mathbb{N}_n\cup\{n+1\}$ is finite too, and so the induction step holds.
:::

::: حاشیه-آزاد
For this reason a [[natural numbers|natural number]] such as $n$ is called a finite cardinal number.
:::

::: قضیه #nk
A set $A$ is finite if and only if it is empty or $A\simeq\mathbb{N}_n$ for some $n\in~\mathbb{N}$.
:::

::: اثبات @nk
If $A$ is empty it is finite, and if $A\simeq\mathbb{N}_n$ for some $n\in~\mathbb{N}$, then, since $\mathbb{N}_n$ is finite, by @corfin the set $A$ will be finite too.

Conversely, suppose $A$ is a nonempty finite set that is not equinumerous with any $\mathbb{N}_n$. Since $A$ is nonempty, it has a member, say $a_1$. Now $A_1=A\setminus\{a_1\}$ is nonempty too, for otherwise $A=\{a_1\}\simeq\mathbb{N}_1$. So $A_1$ has a member, say $a_2$. For the same reason $A_2=A\setminus\{a_1,a_2\}$ is nonempty and has a member, say $a_3$. Suppose $A_n=A\setminus\{a_1,\ldots,a_n\}$ has been determined. Since $A$ is not equinumerous with $\mathbb{N}_n$, $A_n$ has a member, say $a_{n+1}$.

Hence we have found a subset $B=\{a_1,a_2\ldots\}$ of $A$ which is equinumerous with $\mathbb{N}$, and since $\mathbb{N}$ is infinite, $B$ is infinite too, and by @superset the set $A$ is infinite too, which is a contradiction.
:::

::: حاشیه-آزاد
Note that in this proof we have implicitly used the [[axiom of choice]] at one point. But where?
:::

::: حاشیه-شخص
نام: Johann Peter Gustav Lejeune Dirichlet
سال‌ها: 13 Feb 1805 – 5 May 1859
:::

A principle known as Dirichlet's ⟦ix-307⟧⟦/⟧ *box principle* or ⟦ix-308⟧⟦/⟧ *pigeonhole principle* states that *if $n$ and $m$ are natural numbers, $n<m$, and we want to put $m$ pigeons into $n$ holes, then there is at least one hole containing more than one pigeon*.

By this principle one can conclude that the $n$ mentioned in the above theorem is unique.

Now we know finite and infinite sets, and we know that finite sets need not be in one-to-one correspondence with each other; for example, $\phi$ is not in one-to-one correspondence with $\{\phi\}$.

But the question that arises is whether infinite sets, too, can fail to be in one-to-one correspondence with each other. In other words, can we have two different infinite cardinal numbers? We take up this question in the next section.

## 7.3 Uncountable Sets



::: حاشیه-آزاد
Suppose we have a hotel with ⟦sym-75⟧⟦/⟧$\aleph_0$ rooms, all of which are occupied. If $\aleph_0$ new guests arrive at this hotel, they too can be given rooms! It is enough to move the guests in room number $n$ to room number $2n$. Then the odd-numbered rooms become empty and the new guests can be put in them! This is known as Hilbert's Grand Hotel paradox.
:::

We have seen that $\mathbb{N}$ is [[equinumerous]] with $\mathbb{Z}$ and with $\mathbb{E}$. But are any two [[infinite]] [[set|sets]] equinumerous? Before answering this question, let us first settle matters with $\mathbb{N}$. It seems that the [[cardinal number]] of $\mathbb{N}$ is the smallest infinite cardinal number. Of course, we have no proof of this claim yet, and we hold this view mostly on the basis of our intuition; but our experience so far is that our intuition rarely says anything without good reason.

::: حاشیه-آزاد
That is, if there is any other infinite cardinal number at all.
:::

::: تعریف
We denote the cardinal number of the set $\mathbb{N}$ by $\aleph_0$. A set $A$ is called ⟦ix-309⟧⟦/⟧ *countable* if ${\mathrm{Card}(A)=\aleph_0}$, that is, if $A$ is equinumerous with $\mathbb{N}$. Otherwise $A$ is called ⟦ix-310⟧⟦/⟧ *uncountable*.
:::

::: حاشیه-آزاد
Read *aleph-zero*. The letter $\aleph$ is the first letter of the Hebrew alphabet.
:::

We stress that we do not yet know whether an uncountable set exists at all; but in any case we know that, for example, the sets $\mathbb{N}$, $\mathbb{Z}$ and $\mathbb{E}$ are countable.

::: قضیه #st69
A countable [[union]] of countable sets is a countable set.
:::

::: حاشیه-آزاد
This phrase means that the index set of the [[family]] in question, whose union we want to compute, is countable.
:::

::: حاشیه-نقل‌قول
In mathematics the art of proposing a question must be held of higher value than solving it.
گوینده: Georg Ferdinand Ludwig Philipp Cantor
:::

::: اثبات @st69
Suppose $\{A_n\}_{n\in\mathbb{N}}$ is a countable family of countable sets. Since $A_n$ is countable, we can write $A_n=\{a_{n1},a_{n2},\ldots\}$. Now we want to number the elements of $A=\bigcup_{n\in\mathbb{N}}A_n$ by [[natural numbers]]. To this end we write the elements of $A$ as follows:
$$\begin{eqnarray*}&&a_{11},a_{12},a_{13},a_{14},a_{15},\ldots\\ &&a_{21},a_{22},a_{23},a_{24},a_{25},\ldots\\ &&a_{31},a_{32},a_{33},a_{34},a_{35},\ldots\\ &&a_{41},a_{42},a_{43},a_{44},a_{45},\ldots\\ &&a_{51},a_{52},a_{53},a_{54},a_{55},\ldots\\&&\vdots\end{eqnarray*}$$
Then we start from $a_{11}$ and, moving in the direction $\swarrow$, write down the elements one after another along the parallel lines $\swarrow$. That is,
$$\begin{eqnarray*} &&a_{11},a_{12},a_{21},a_{13},a_{22},a_{31},a_{14},a_{23},a_{32},\\ &&a_{41},a_{15},a_{24},a_{33},a_{42},a_{51},\ldots\end{eqnarray*}$$
Now we number this list from left to right, in order, by the natural numbers. We can even determine exactly the rule of the [[function]] $f$ defined in this way. In fact we have
$$f(a_{ij})=\frac{(i+j-1)(i+j-2)}2+i.$$
Then $f$ is a [[one-to-one]] correspondence from $A$ onto $\mathbb{N}$, and so $A$ is countable.
:::

::: حاشیه-آزاد
In other words, we can say that $\{A_n\}_{n\in\mathbb{N}}$ is a sequence of countable sets.
:::

::: حاشیه-آزاد
If $A$ is countable, then there is a [[one-to-one correspondence]] between $A$ and $\mathbb{N}$, and this means that the elements of $A$ can be *numbered* by the natural numbers. Perhaps the term countable comes from this too. In any case, being countable should not be confused with counting the elements by a number such as $n\in~$$\mathbb{N}$.
:::

::: حاشیه-آزاد
This proof is known as *Cantor's diagonal method*.
:::

::: نتیجه #st70
$\mathbb{Q}$ is countable.
:::

::: اثبات @st70
Letting $A_n=\{\frac{m}n:m,n\in\mathbb{N}\}$ and $-A_n=\{-x:x\in A_n\}$, we can write
$$\begin{eqnarray*}\mathbb{Q}&=&\{r\in\mathbb{Q}:r>0\}\cup\{r\in\mathbb{Q}:r<0\}\cup\{0\}\\ &=&\{\frac{m}n:m,n\in\mathbb{N}\}\cup\{-\frac{m}n:m,n\in\mathbb{N}\}\cup\{0\}\\ &=&(\bigcup_{n\in\mathbb{N}}A_n)\cup(\bigcup_{n\in\mathbb{N}}-A_n)\cup\{0\}\end{eqnarray*}$$
and so $\mathbb{Q}$ is a countable union of countable sets, and by the theorem above it is countable.
:::

::: حاشیه-آزاد
What about a countable product?
:::

::: قضیه #st71
A finite product of countable sets is a countable set.
:::

::: اثبات @st71
Suppose $A_1$, $A_2$, $\ldots$, $A_n$ are countable sets, where $n\in~\mathbb{N}$. We proceed by [[principle of mathematical induction|induction]] on $n$. For $n=2$, letting $A_1=\{a_1,a_2,\ldots\}$ and $A_2=\{b_1,b_2,\ldots\}$, we have
$$\begin{eqnarray*} A_1\times A_2&=&\{(a_n,b_m):n,m\in\mathbb{N}\}\\ &=&\bigcup_{n\in\mathbb{N}}\{(a_n,b_m):m\in\mathbb{N}\}.\end{eqnarray*}$$
and so $A_1\times A_2$ is a countable union of countable sets, and hence it is countable.

Now suppose the statement holds for $n$ and let $A_1$, $A_2$, $\ldots$, $A_{n+1}$ be countable sets. Then, since
$$A_1\times\ldots\times A_n\times A_{n+1}\simeq (A_1\times\ldots\times A_n)\times A_{n+1}$$
and the sets $A_1\times\ldots\times A_n$ and $A_{n+1}$ are countable, by the case $n=2$ the set $A_1\times\ldots\times A_n\times A_{n+1}$ is countable as well.
:::

As for a countable product of countable sets, we shall talk about it later.

::: قضیه
The set of algebraic numbers is countable. $\square$
:::

::: قضیه #infcount
Every infinite set contains a countable [[subset]].
:::

::: اثبات @infcount
Suppose $A$ is an infinite set. Since $A\neq\phi$, it has an element, say $a_1$, and since $A_1=A\setminus\{a_1\}$ is non-empty, it has an element, say $a_2$. In the same way as in the proof of @nk, we find a sequence $\{a_n\}$ in $A$, which is a countable subset of $A$.
:::

At last the time has come to present an infinite, uncountable set.

::: قضیه #st72
The set $]0,1[=\{x\in\mathbb{R}:0<x<1\}$ is uncountable.
:::

::: حاشیه-آزاد
We call this set an ⟦ix-328⟧⟦/⟧ *open interval*. In general we denote the open interval $\{x\in\mathbb{R}:a<x<b\}$ by ⟦sym-76⟧⟦/⟧$]a,b[$. Some denote this interval by the symbol $(a,b)$, which may be confused with the notation for an [[ordered pair]]. Also, a ⟦ix-329⟧⟦/⟧ *closed interval* is a set of the form $\{x\in\mathbb{R}:a\leq x\leq b\}$, which is denoted by ⟦sym-77⟧⟦/⟧$[a,b]$.
:::

::: حاشیه-آزاد
Is this number really new?
:::

::: اثبات @st72
Suppose, for a contradiction, that $]0,1[$ is countable. Then we can write
$$]0,1[=\{x_1,x_2,\ldots\}.$$
Since $x_n$ is a [[real numbers|real number]], it has a *non-terminating decimal representation* of the form $0.x_{n,1}x_{n,2}\ldots$, where $x_{n,m}$ is its $m$th digit after the decimal point. Now consider the new number ⟦sym-78⟧⟦/⟧$\zeta=0.\zeta_1\zeta_2\ldots$, where $\zeta_n$, that is, the $n$th digit of $\zeta$ after the decimal point, is equal to 1 if $x_{n,n}$ is equal to 2, and is equal to 2 otherwise. Clearly $\zeta\in]0,1[$. But $\zeta$ is not equal to any of the $x_n$s, since its $n$th digit after the decimal point differs from the $n$th digit after the decimal point of $x_n$. This contradiction shows that $]0,1[$ cannot be countable.
:::

::: حاشیه-آزاد
In general, every real number $x$ can be represented in the form $y_1y_2\ldots y_k.x_1x_2\ldots$, where the $y_i$s are called the *digits before the decimal point*, the symbol . is called the *decimal point*, and the $x_i$s are called the *digits after the decimal point*. This representation may be *terminating*, that is, from some point on the $x_i$s may all be zero. If $y_1y_2\ldots y_k.x_1x_2\ldots x_\ell$ is a terminating representation of $x$ with $x_\ell\neq 0$, then we can subtract one unit from $x_\ell$ and append infinitely many 9s to the right of the number. In this way the *non-terminating* representation of $x$ is obtained. So we can say that every real number has a non-terminating representation. If in some problem we want to work with the digits of a number after the decimal point, we must make clear which representation we mean, since otherwise, for example, what we mean by the $m$th digit after the decimal point is not determined. To clarify the matter, consider the number $x=0.47=0.46999\ldots$. The third digit after the decimal point of this number is 0 in the terminating representation and 9 in the non-terminating representation. Also, its second digit after the decimal point is 7 in the terminating representation and 6 in the non-terminating representation.
:::

::: حاشیه-آزاد
The letter $\zeta$ is the sixth letter of the Greek alphabet and is read *zeta*. You may ask what is wrong with the ordinary Latin letters, that we do not use them and use these strange letters instead. There are two important reasons. First, in many cases the Latin letters are not enough. For example, for a family such as $\mathfrak{M}$ consisting of families such as $\mathcal{M}$ which contain sets such as $M$, we may consider an element $m$! Second, in this book we are meant to learn the alphabet of mathematical writing, and bringing such letters into proofs and definitions gives us an excuse to become familiar with their appearance, so that when we meet their special meanings they feel more tangible to us. For example, the *Riemann $\zeta$ function* is one of the best-known special functions, and at the very least, seeing this letter here can pave the way for getting to know it.
:::

::: نتیجه #st73
The set of ⟦ix-311⟧⟦/⟧ *irrational* numbers in the interval $]0,1[$ is uncountable.
:::

::: حاشیه-آزاد
That is, non-rational.
:::

::: اثبات @st73
Since the set of [[rational numbers]] of the interval $]0,1[$ is countable, if the set of irrational numbers of this interval were also countable, then their union, that is, the interval $]0,1[$ itself, would have to be countable, which by the theorem above is impossible.
:::

::: حاشیه-آزاد
Prove these statements.
:::

::: نتیجه
The set of irrational numbers is uncountable. $\square$
:::

::: نتیجه
The set of real numbers is uncountable. $\square$
:::

::: نتیجه
The set of [[complex numbers]] is uncountable. $\square$
:::

::: تعریف
We say that a set $A$ has the ⟦ix-312⟧⟦/⟧ *power of continuum*, or the *power of the continuum*, if it is equinumerous with $\mathbb{R}$. We denote the cardinal number of $\mathbb{R}$ by $c$ or ⟦sym-79⟧⟦/⟧$\aleph_1$ or $\aleph$.
:::

Is there another cardinal number between $\aleph_0$ and $\aleph_1$? And what does it mean at all for a cardinal number to lie *between* two cardinal numbers? We shall deal with this notion in the next section.

## 7.4 The Less-Than Relation



Now let us see how we can compare two [[cardinal number|cardinal numbers]]. For this, we must first specify when the number of elements of a [[set]] $A$ is *less than* the number of elements of a set $B$. We have seen that if there is a [[one-to-one]] correspondence between $A$ and $B$, then these two sets have the same number of elements; but what happens if there really is no [[one-to-one correspondence]]?

::: حاشیه-آزاد
Do you know of a set stronger than $\mathbb{R}$?
:::

::: تعریف
Let $A$ and $B$ be two arbitrary sets. We say that $A$ is ⟦ix-313⟧⟦/⟧ *weaker* than $B$, or $B$ is ⟦ix-314⟧⟦/⟧ *stronger* than $A$, and write $A\prec B$ or $B\succ A$, if $A$ is [[equinumerous]] with a proper [[subset]] of $B$ but not with $B$ itself. Also, $A\preceq B$ means that $A$ is weaker than or equinumerous with $B$; in other words, $A\preceq B$ means that $A$ is equinumerous with a subset of $B$.
:::

::: لم #st74
$A\preceq B$ if and only if there is a one-to-one [[function]] from $A$ into $B$.
:::

::: اثبات @st74
Suppose $A\preceq B$. Then $A$ is equinumerous with a subset of $B$, say $B_0$, and so there is a one-to-one correspondence $f:A \twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail B_0\subseteq B$. Hence $f:A \rightarrowtail B$ is a one-to-one function from $A$ into $B$.

Conversely, suppose there is a one-to-one function $f:A \rightarrowtail B$. Put $B_0=f(A)$. Then $B_0$ is a subset of $B$ and $f$ is a one-to-one correspondence between $A$ and $B_0$. So $A$ is equinumerous with a subset of $B$.
:::

::: لم #st75
Let $A\neq\phi$. Then $A\preceq B$ if and only if there is a function from $B$ onto $A$.
:::

::: اثبات @st75
By the lemma above, $A\preceq B$ if and only if there is a one-to-one function $f:A \rightarrowtail B$; but then, if $a_0$ is a fixed member of $A$, the function $g$ that equals $f^{-1}$ on $f(A)$ and takes the value $a_0$ on $B\setminus f(A)$ is from $B$ onto $A$.

The proof of the converse needs the [[axiom of choice]]. If $g$ is a function from $B$ onto $A$, the axiom of choice lets us pick a member $f(a)$ of each non-empty set $g^{-1}(\{a\})$, and this gives a one-to-one function $f:A\to B$.
:::

::: قضیه #presets
The relation $\prec$ between sets is an irreflexive relation.
:::

::: اثبات @presets
For every set $A$ we have $A\simeq A$, and so $A$ cannot be weaker than $A$.
:::

::: حاشیه-آزاد
Is this relation a [[partial order]]?
:::

::: نتیجه
The relation $\preceq$ between sets is a [[reflexive]] relation. $\square$
:::

Now we can define the less-than relation between cardinal numbers.

::: تعریف
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers. We say that $\mathfrak{a}$ is ⟦ix-315⟧⟦/⟧ *less than* $\mathfrak{b}$, or $\mathfrak{b}$ is *greater than* $\mathfrak{a}$, and write $\mathfrak{a}~\prec~\mathfrak{b}$, if there exist a representative $A$ of $\mathfrak{a}$ and a representative $B$ of $\mathfrak{b}$ such that $A\prec B$.
:::

One can predict that $\mathfrak{a}~\preceq~\mathfrak{b}$ means that there exist a representative $A$ of $\mathfrak{a}$ and a representative $B$ of $\mathfrak{b}$ such that $A\preceq B$. But the point worth noting is that this definition is well defined. That is,

::: قضیه #st76
Whether $\mathfrak{a}$ is less than $\mathfrak{b}$ is independent of the choice of representatives.
:::

::: اثبات @st76
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, let $A$ and $C$ be representatives of $\mathfrak{a}$, and let $B$ and $D$ be representatives of $\mathfrak{b}$ such that $A\prec B$. We must prove that $C\prec D$.

Since $A\prec B$, $A$ is equinumerous with a subset of $B$, say $B_0$. But $A\simeq C$, and so $C\simeq B_0$. On the other hand $B\simeq D$, and so there is a one-to-one correspondence $f$ from $B$ onto $D$. Hence $f|_{B_0}$ establishes a one-to-one correspondence between $B_0$ and $D_0=f(B_0)$, which is a subset of $D$, and consequently $C\simeq D_0$. Therefore $C\preceq D$. But $D$ cannot be equinumerous with $C$, because if $D\simeq C$ then $B\simeq D\simeq C\simeq A$, which contradicts $A\prec B$.
:::

::: حاشیه-آزاد
In this way we have in fact shown that it makes no difference which representatives we test to check $\mathfrak{a}$$~\prec~$$\mathfrak{b}$.
:::

::: قضیه
The relation $\prec$ between cardinal numbers is an irreflexive relation. $\square$
:::

But what matters is that $\preceq$ is [[anti-symmetric]].

::: حاشیه-شخص
نام: Friedrich Wilhelm Karl Ernst Schröder
سال‌ها: 25 Nov 1841 – 16 June 1902
:::

::: قضیه #st77 «⟦ix-316⟧⟦/⟧Cantor–Schröder–Bernstein»
The relation $\preceq$ between cardinal numbers is anti-symmetric.
:::

::: حاشیه-شخص
نام: Felix Bernstein
سال‌ها: 24 Feb 1878 – 3 Dec 1956
:::

::: اثبات @st77
Suppose $\mathfrak{a}~\preceq~\mathfrak{b}$ and $\mathfrak{b}~\preceq~\mathfrak{a}$. We claim that $\mathfrak{a}~=~\mathfrak{b}$.

Since $\mathfrak{a}~\preceq~\mathfrak{b}$ and $\preceq$ is independent of the choice of representatives, for every representative $A$ of $\mathfrak{a}$ and every representative $B$ of $\mathfrak{b}$ we have $A\preceq B$. Also, since $\mathfrak{b}~\preceq~\mathfrak{a}$ and $\preceq$ is independent of the choice of representatives, for every representative $B$ of $\mathfrak{b}$ and every representative $A$ of $\mathfrak{a}$ we have $B\preceq A$. So the problem is in fact to prove that $A\preceq B$ and $B\preceq A$ imply $A\simeq B$, because $A\simeq B$ is equivalent to $\mathfrak{a}~=~\mathfrak{b}$.

Since $A\preceq B$, there is a one-to-one correspondence $f$ from $A$ into $B$, and since $B\preceq A$, there is a one-to-one correspondence $g$ from $B$ into $A$. By @supinclu the set ${\mathcal{P}}(A)$ together with the relation $\subseteq$ is a complete partially [[ordered set]] with [[least element]] $\phi$ and greatest element $A$. We show that the function $\varphi:{\mathcal{P}}(A)\to {\mathcal{P}}(A)$ defined by
$$\varphi(C)=A\setminus g(B\setminus f(C))$$
for every $C\in{\mathcal{P}}(A)$ is increasing, and so the conditions of the [[fixed point]] theorem are met. To this end, let $C_1$ and $C_2$ be arbitrary subsets of $A$ with $C_1\subseteq C_2$. We have $f(C_1)\subseteq f(C_2)$, and so $B\setminus f(C_2)\subseteq B\setminus f(C_1)$. Hence $g(B\setminus f(C_2))\subseteq g(B\setminus f(C_1))$, and consequently
$$\varphi(C_1)=A\setminus g(B\setminus f(C_1))\subseteq A\setminus g(B\setminus f(C_2))=\varphi(C_2).$$
Therefore, by the fixed point theorem, there is a $C_0$ in ${\mathcal{P}}(A)$ such that $\varphi(C_0)=C_0$, and so $A\setminus g(B\setminus f(C_0))=C_0$. Therefore $g(B\setminus f(C_0))=A\setminus C_0$, and consequently $B\setminus f(C_0)=g^{-1}(A\setminus C_0)$.

Now define $h:A\to B$ by
$$h(a) = \left\{ \begin{array}{lcr}f(a) & \hspace{.15cm}a\in C_0\\ g^{-1}(a) & \hspace{.75cm}a\in A\setminus C_0\\ \end{array}\right. \hspace{1cm}$$
That $h$ is well defined is obvious, since $f$ and $g^{-1}$ are functions. Suppose $h(a)=h(a')$. If $a,a'\in C_0$, then since $f$ is one-to-one we have $a=a'$. If $a,a'\in A\setminus C_0$, then the fact that $g$ is a function implies $a=a'$. And finally, if, say, $a\in C_0$ and $a'\in A\setminus C_0$, then
$$\begin{eqnarray*} f(a)&=&g^{-1}(a')\\&\in& f(C_0)\cap g^{-1}(A\setminus C_0)\\ &=&f(C_0)\cap(B\setminus f(C_0))\\&=&\phi\end{eqnarray*}$$
which is impossible. So $h$ is one-to-one. We also have
$$\begin{eqnarray*} h(A)&=&h(C_0)\cup h(A\setminus C_0)\\&=&f(C_0)\cup g^{-1}(A\setminus C_0)\\ &=&f(C_0)\cup(B\setminus f(C_0))\\&=&B.\end{eqnarray*}$$
Therefore $h$ is a one-to-one correspondence between $A$ and $B$, and so $A\simeq B$, and consequently $\mathfrak{a}~=~\mathfrak{b}$.
:::

In view of the theorem above, we can say that the relation $\preceq$ between cardinal numbers is a partial order relation.

::: قضیه #st78 «⟦ix-317⟧⟦/⟧Cantor»
For every set $A$ we have $A\prec{\mathcal{P}}(A)$.
:::

::: حاشیه-آزاد
Is $B_0$ really a set?
:::

::: اثبات @st78
Let
$${\mathcal{A}}=\{\{a\}:a\in A\}.$$
Then $\mathcal{A}$ is a subset of ${\mathcal{P}}(A)$, and $f(a)=\{a\}$ establishes a one-to-one correspondence between $A$ and $\mathcal{A}$. So $A$ is equinumerous with a subset of ${\mathcal{P}}(A)$, and hence $A\preceq{\mathcal{P}}(A)$.

We claim that ${\mathcal{P}}(A)$ is not equinumerous with any subset of $A$. Suppose, for a contradiction, that this is not so. Then there is a subset $B$ of $A$ such that $B\simeq {\mathcal{P}}(A)$. Consequently there is a one-to-one function $f$ from $B$ onto ${\mathcal{P}}(A)$. Put
$$B_0=\{b\in B: b\notin f(b)\}.$$
Note that $f(b)$ is an element of ${\mathcal{P}}(A)$ and hence a subset of $A$, so $b\notin f(b)$ makes sense. Since $B_0\subseteq B\subseteq A$, we have $B_0\in{\mathcal{P}}(A)$, and so, $f$ being onto, there is a $b_0$ in $B$ such that $B_0=f(b_0)$. Now if $b_0\in f(b_0)$, then by the definition of $B_0$ we must have $b_0\notin B_0=f(b_0)$, and if $b_0\notin f(b_0)$, then by the definition of $B_0$ we must have $b_0\in B_0=f(b_0)$. So in either case we reach a contradiction; consequently the assumption is false and the statement holds.
:::

::: نتیجه #st79
The set of all sets cannot exist.
:::

::: اثبات @st79
Suppose ⟦sym-80⟧⟦/⟧$\mathcal{U}$ is the set of all sets. Then ${\mathcal{P}}({\mathcal{U}})$ is a subset of $\mathcal{U}$, and so ${\mathcal{P}}({\mathcal{U}})\preceq {\mathcal{U}}$. On the other hand, by Cantor's theorem we have ${\mathcal{U}}\prec{\mathcal{P}}({\mathcal{U}})$. Therefore ${\mathcal{U}}\prec{\mathcal{U}}$, which is a contradiction.
:::

::: نتیجه #st80
There are at least $\aleph_0$ distinct [[infinite]] cardinal numbers.
:::

::: حاشیه-آزاد
Are there any cardinal numbers other than these?
:::

::: اثبات @st80
By Cantor's theorem we have
$$\mathbb{N}\prec{\mathcal{P}}(\mathbb{N})\prec{\mathcal{P}}({\mathcal{P}}(\mathbb{N})) \prec{\mathcal{P}}({\mathcal{P}}({\mathcal{P}}(\mathbb{N})))\prec\ldots$$
and so, if $\aleph_{n-1}$ is the cardinal number of the $n$th set introduced above, then
$$\aleph_0\prec\aleph_1\prec\aleph_2\prec\aleph_3\prec\ldots$$
:::

The question that arises is whether there is another cardinal number between $\aleph_0$ and $\aleph_1$. And, in general, is there another cardinal number between $\aleph_{n-1}$ and ⟦sym-81⟧⟦/⟧$\aleph_n$? One can prove neither that the answer is yes nor that it is no. In fact, by an axiom called the ⟦ix-318⟧⟦/⟧ *continuum hypothesis* we accept that there is no other cardinal number between $\aleph_0$ and $\aleph_1$, and by an axiom called the ⟦ix-319⟧⟦/⟧ *generalized continuum hypothesis* we accept that there is no other cardinal number between $\aleph_{n-1}$ and $\aleph_n$.

Another question is this: we earlier denoted the cardinal number of $\mathbb{R}$ by $\aleph_1$, and now we have denoted the cardinal number of ${\mathcal{P}}({\mathbb{N}})$ by the same symbol; are these two numbers really the same? The answer is yes, but let us postpone it to the next section. We end this section with the following simple statement, which is a direct consequence of @infcount.

::: نتیجه
$\aleph_0$ is the smallest infinite cardinal number. $\square$
:::

## 7.5 Algebra of Cardinal Numbers



In this section we introduce the operations of addition, multiplication and exponentiation between [[cardinal number|cardinal numbers]]. Since we use their representatives to define operations between two cardinal numbers, what matters is proving that our definitions are independent of the choice of representatives. For example, to compute $\aleph_0+\aleph_0$ it does not matter whether we use $\mathbb{N}$ and $\mathbb{N}$ or $\mathbb{N}$ and $\mathbb{Z}$.

::: حاشیه-آزاد
What is $\aleph_{n-1}$ plus $\aleph_n$?
:::

::: تعریف
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, $A$ a representative of $\mathfrak{a}$ and $B$ a representative of $\mathfrak{b}$ such that $A\cap B=\phi$. Then the ⟦ix-320⟧⟦/⟧ *sum* of these two numbers, denoted by $\mathfrak{a}~+~\mathfrak{b}$, is defined to be ${\mathrm{Card}(A\cup B)}$.
:::

But do such representatives always exist?

::: لم #st81
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers. Then there exist a representative $A$ of $\mathfrak{a}$ and a representative $B$ of $\mathfrak{b}$ such that $A\cap B=\phi$.
:::

::: اثبات @st81
Let $A_0$ be an arbitrary representative of $\mathfrak{a}$ and $B_0$ an arbitrary representative of $\mathfrak{b}$. Put
$$A=A_0\times\{*\},\hspace{1cm}B=B_0\times\{\dagger\}.$$
Then clearly $A\simeq A_0$, $B\simeq B_0$ and $A\cap B=\phi$. So $A$ and $B$ are disjoint representatives of $\mathfrak{a}$ and $\mathfrak{b}$ respectively.
:::

Now we must show that addition is well defined, that is, we must prove that

::: قضیه #st82
The definition of the sum of two cardinal numbers is independent of the choice of representatives.
:::

::: حاشیه-آزاد
What is a necessary and sufficient condition for the [[union]] of two [[function|functions]] to be a function?
:::

::: اثبات @st82
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, let $A$ and $C$ be representatives of $\mathfrak{a}$, and let the [[set|sets]] $B$ and $D$ be representatives of $\mathfrak{b}$ such that $A\cap B=C\cap D=\phi$. We claim that $A\cup B\simeq C\cup D$.

Since $A\simeq C$, there is a [[one-to-one]] correspondence $f$ from $A$ onto $C$. Also, since $B\simeq D$, there is a [[one-to-one correspondence]] $g$ from $B$ onto $D$. Now define $h:A\cup B\to C\cup D$ by
$$h(x) = \left\{ \begin{array}{lcr}f(x) & \hspace{.5cm} x\in A\\ g(x) & \hspace{.5cm} x\in B\\ \end{array}\right. \hspace{1cm}$$
and we show that $h$ is a one-to-one function from $A\cup B$ onto $C\cup D$.

First, $h$ is well defined. For suppose $x_1=x_2$; then, since $A\cap B=\phi$, $x_1$ and $x_2$ are either both in $A$ or both in $B$, and in the first case the fact that $f$ is a function, and in the second case the fact that $g$ is a function, implies $h(x_1)=h(x_2)$.

Second, $h$ is one-to-one. For suppose $h(x_1)=h(x_2)$. If $x_1$ and $x_2$ are both in $A$ or both in $B$, then the fact that $f$ is one-to-one and $g$ is one-to-one implies $x_1=x_2$. But if one of them is in $A$ and the other in $B$, then $h(x_1)=h(x_2)\in C\cap D=\phi$, which is impossible.

Third, $h$ is onto, because
$$h(A\cup B)=f(A)\cup g(B)=C\cup D.$$
Therefore $A\cup B\simeq C\cup D$.
:::

::: مثال
We want to show that $2+3=5$. We choose a representative $A=\{\Box,\circ\}$ of 2 and a representative $B=\{\otimes,\oplus,\odot\}$ of 3. We have $A\cap B=\phi$, and so $2+3$ is equal to the cardinal number of $A\cup B=\{\Box,\circ,\otimes,\oplus,\odot\}$.
:::

Note that the example above shows that the condition that the chosen representatives be disjoint is very important, because if, for example, we had chosen the representatives $\{1,2\}$ and $\{1,2,3\}$, then the union of these two representatives would be $\{1,2,3\}$, which obviously would not give us $2+3$.

::: مثال
We want to show that $\aleph_0+\aleph_0=\aleph_0$. Consider the set of even numbers, $\mathbb{E}$, and the set of odd numbers, $\mathbb{O}$. We have $\mathbb{E}~\simeq~\mathbb{N}$, $\mathbb{O}~\simeq~\mathbb{N}$ and $\mathbb{E}~\cap~\mathbb{O}~=\phi$. Therefore $\aleph_0+\aleph_0$ is equal to the cardinal number of $\mathbb{E}~\cup~\mathbb{O}$, that is, the cardinal number of $\mathbb{N}$, and so $\aleph_0+\aleph_0=\aleph_0$.
:::

::: مثال
We want to show that $\aleph_0+\aleph_1=\aleph_1$. We take the representative $\mathbb{Q}$ for $\aleph_0$ and the representative $\mathbb{Q}^c$ for $\aleph_1$. We have $\mathbb{Q}~\cap~\mathbb{Q}^c=\phi$. Therefore $\aleph_0+\aleph_1$ is equal to the cardinal number of $\mathbb{Q}~\cup~\mathbb{Q}^c$, that is, the cardinal number of $\mathbb{R}$, and so $\aleph_0+\aleph_1=\aleph_1$.
:::

For multiplication, things are simpler.

::: حاشیه-آزاد
What is $\aleph_{n-1}$ times $\aleph_n$?
:::

::: تعریف
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, $A$ a representative of $\mathfrak{a}$ and $B$ a representative of $\mathfrak{b}$. Then the ⟦ix-321⟧⟦/⟧ *product* of these two numbers, denoted by $\mathfrak{a}~\cdot~\mathfrak{b}$, is defined to be ${\mathrm{Card}(A\times B)}$.
:::

Again, whether the operation is well defined is an important question.

::: قضیه #st83
The definition of the product of two cardinal numbers is independent of the choice of representatives.
:::

::: اثبات @st83
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, let $A$ and $C$ be representatives of $\mathfrak{a}$, and let the sets $B$ and $D$ be representatives of $\mathfrak{b}$. We claim that $A\times B\simeq C\times D$.

Since $A\simeq C$, there is a one-to-one correspondence $f$ from $A$ onto $C$. Also, since $B\simeq D$, there is a one-to-one correspondence $g$ from $B$ onto $D$. Now define $h:A\times B\to C\times D$ by $h(a,b)=(f(a),g(b))$, and we show that $h$ is a one-to-one function from $A\times B$ onto $C\times D$.

First, $h$ is well defined. For suppose $(a_1,b_1)=(a_2,b_2)$; then, since $f$ and $g$ are functions, we have
$$h(a_1,b_1)=(f(a_1),g(b_1))=(f(a_2),g(b_2))=h(a_2,b_2).$$
Second, $h$ is one-to-one. For suppose $h(a_1,b_1)=h(a_2,b_2)$. Then we have $f(a_1)=f(a_2)$ and $g(b_1)=g(b_2)$, and the fact that $f$ and $g$ are one-to-one implies $a_1=a_2$ and $b_1=b_2$. Therefore $(a_1,b_1)=(a_2,b_2)$.

Third, $h$ is onto, because
$$h(A\times B)=f(A)\times g(B)=C\times D.$$
Therefore $A\times B\simeq C\times D$.
:::

::: مثال
We want to show that $\aleph_0\cdot\aleph_0=\aleph_0$. To this end, we choose the representatives $\mathbb{N}$ and $\mathbb{N}$ for $\aleph_0$. Since the product of two [[countable]] sets is countable, the cardinal number of $\mathbb{N}~\times~\mathbb{N}$ is $\aleph_0$, and so $\aleph_0\cdot\aleph_0=\aleph_0$.
:::

::: حاشیه-آزاد
Is an [[uncountable]] union of countable sets necessarily uncountable?
:::

We can say that $\aleph_0\cdot\aleph_0$ is $\aleph_0$ added to itself $\aleph_0$ times, and so, put differently, we have shown that a countable union of countable sets is a countable set.

But for the definition of exponentiation, the matter is a little harder. First we must define powers for sets.

::: تعریف
Let $A$ and $B$ be two arbitrary sets. We define $A$ to the power $B$ to be the set of all functions defined on $B$ into $A$, and denote it by ⟦sym-82⟧⟦/⟧$A^B$.
:::

Are we entitled to ask *why* this definition was stated in this way? And why did we not define $A^B$ to be the set of all functions defined on $A$ into $B$? The agreement was that there would be no *why* in a definition, but we can give an explanation that justifies the definition for us. See the following example.

::: حاشیه-نقل‌قول
God made the integers, all else is the work of man.
گوینده: Leopold Kronecker
سال‌ها: 7 Dec 1823 – 29 Dec 1891
:::

::: مثال
Let $A=\{\Box,\circ\}$ and $B=\{a,b,c\}$. Then the set of all functions on $B$ into $A$ is precisely the [[Cartesian product|cartesian product]] of the [[family]] ${\mathcal{A}}=\{A_\gamma\}_{\gamma\in\Gamma}$, where $\Gamma=B$. In other words, let $A_a=A_b=A_c=A$. Then ${\mathcal{A}}=\{A_a,A_b,A_c\}$ is a family whose index set is $B$, and so the product of this family is $A_a\times A_b\times A_c=A\times A\times A$, which can also be denoted by $A^3$ and has $2^3$ elements. Since $A_a\cup A_b\cup A_c=A$, these elements are
$$\begin{eqnarray*}&&f_1:B\to A, \hspace{.5cm}f(a)=\Box,~f(b)=\Box,~f(c)=\Box\\ &&f_2:B\to A, \hspace{.5cm}f(a)=\Box,~f(b)=\Box,~f(c)=\circ\\ &&f_3:B\to A, \hspace{.5cm}f(a)=\Box,~f(b)=\circ,~f(c)=\Box\\ &&f_4:B\to A, \hspace{.5cm}f(a)=\Box,~f(b)=\circ,~f(c)=\circ\\ &&f_5:B\to A, \hspace{.5cm}f(a)=\circ,~f(b)=\Box,~f(c)=\Box\\ &&f_6:B\to A, \hspace{.5cm}f(a)=\circ,~f(b)=\Box,~f(c)=\circ\\ &&f_7:B\to A, \hspace{.5cm}f(a)=\circ,~f(b)=\circ,~f(c)=\Box\\ &&f_8:B\to A, \hspace{.5cm}f(a)=\circ,~f(b)=\circ,~f(c)=\circ.\end{eqnarray*}$$
So ${\mathrm{Card}(A^B)={\mathrm{Card}(A)^{{\mathrm{Card}(B)}}}}$, and this may perhaps justify our definition.
:::

Now we can easily define powers for cardinal numbers.

::: حاشیه-آزاد
What is $\aleph_{n-1}$ to the power $\aleph_n$?
:::

::: تعریف
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, $A$ a representative of $\mathfrak{a}$ and $B$ a representative of $\mathfrak{b}$. Then $\mathfrak{a}$ ⟦ix-322⟧⟦/⟧ *to the power* $\mathfrak{b}$, denoted by ⟦sym-83⟧⟦/⟧$\mathfrak{a}^{\mathfrak{b}}$, is defined to be ${\mathrm{Card}(A^B)}$.
:::

But it is not quite that simple. We know that we must prove that the power is well defined.

::: قضیه #st84
The definition of the power of two cardinal numbers is independent of the choice of representatives.
:::

::: اثبات @st84
Let $\mathfrak{a}$ and $\mathfrak{b}$ be two arbitrary cardinal numbers, let $A$ and $C$ be representatives of $\mathfrak{a}$, and let the sets $B$ and $D$ be representatives of $\mathfrak{b}$. We claim that $A^B\simeq C^D$.

Since $A\simeq C$, there is a one-to-one correspondence $f$ from $A$ onto $C$. Also, since $B\simeq D$, there is a one-to-one correspondence $g$ from $B$ onto $D$. Now define $h:A^B\to C^D$ by $h(\varphi)=f\circ\varphi\circ g^{-1}$, and we show that $h$ is a one-to-one function from $A^B$ onto $C^D$.

First, $h$ is well defined. For suppose $\varphi_1=\varphi_2$; then, since $g^{-1}$ and $f$ are functions, we have
$$h(\varphi_1)=f\circ\varphi_1\circ g^{-1}=f\circ\varphi_2\circ g^{-1}=h(\varphi_2).$$
Second, $h$ is one-to-one. For suppose $h(\varphi_1)=h(\varphi_2)$. Then we have
$$f\circ\varphi_1\circ g^{-1}=f\circ\varphi_2\circ g^{-1},$$
and the fact that $g^{-1}$ and $f$ are one-to-one implies $\varphi_1=\varphi_2$.

Third, $h$ is onto, because for every $\psi$ in $C^D$, if we put $\varphi=f^{-1}\circ\psi\circ g$, then $\varphi\in A^B$ and we have
$$\begin{eqnarray*} h(\varphi)&=&f\circ\varphi\circ g^{-1}\\&=&f\circ(f^{-1}\circ\psi\circ g)\circ g^{-1}\\ &=&(f\circ f^{-1})\circ\psi\circ(g\circ g^{-1})\\&=&\iota_C\circ\psi\circ\iota_D\\&=&\psi.\end{eqnarray*}$$
Therefore $A^B\simeq C^D$.
:::

::: حاشیه-آزاد
Note that if $\varphi\in A^B$, then $\varphi$ is a function on $B$ into $A$, and since $g^{-1}$ is a function on $D$ onto $B$ and $f$ is a function on $A$ onto $C$, $f\circ\varphi\circ g^{-1}$ is a function on $D$ into $C$ and hence an element of $C^D$.
:::

::: قضیه #st85
For every arbitrary set $A$ we always have ${\mathcal{P}}(A)\simeq 2^A$.
:::

::: حاشیه-آزاد
Why is $2$ equal to $\{0,1\}$?
:::

::: اثبات @st85
First let us see what $2^A$ means. If we take $2$ to be $\{0,1\}$, then $2^A$ is the set of all functions on $A$ into $\{0,1\}$. Now define $\varphi:2^A\to{\mathcal{P}}(A)$ by $\varphi(f)=f^{-1}(\{1\})$. We claim that $\varphi$ is a one-to-one function from $2^A$ onto ${\mathcal{P}}(A)$.

First, $\varphi$ is well defined. For suppose $f=g$; then $f^{-1}(\{1\})=g^{-1}(\{1\})$, and so $\varphi(f)=\varphi(g)$.

Second, $\varphi$ is one-to-one. For suppose $\varphi(f)=\varphi(g)$. Then we have $f^{-1}(\{1\})=g^{-1}(\{1\})$, and so for every $a\in A$ we have $f(a)=1$ if and only if $g(a)=1$. Now, since $f$ and $g$ take only the two values 0 and 1, we have in addition that $f(a)=0$ if and only if $g(a)=0$, and hence $f=g$.

Third, $\varphi$ is onto, because for every $B\in{\mathcal{P}}(A)$, if we put
$$f(a) = \left\{ \begin{array}{lcr}1 & \hspace{.5cm} a\in B\\ 0 & \hspace{.5cm} a\notin B\\ \end{array}\right. \hspace{1cm}$$
then $f$ is a function on $A$ into $\{0,1\}$ and hence an element of $2^A$, and we have $\varphi(f)=f^{-1}(\{1\})=B$. Therefore $2^A\simeq {\mathcal{P}}(A)$
:::

::: حاشیه-آزاد
Note that if $f$ is an element of $2^A$, then $f$ is a function on $A$ into $\{0,1\}$, and so $f^{-1}(\{1\})$ is a [[subset]] of $A$ and hence an element of ${\mathcal{P}}(A)$.
:::

::: حاشیه-نقل‌قول
If one must choose between rigour and meaning, I shall unhesitatingly choose the latter.
گوینده: René Thom
سال‌ها: 2 Sept 1923 – 25 Oct 2002
:::

The function $f$ mentioned in the “Third” part of the proof above is usually denoted by $\chi_{_B}$ and is called the ⟦ix-323⟧⟦/⟧ *characteristic function of $B$*. The theorem above in fact gives a one-to-one correspondence between the subsets $B$ of $A$ and the characteristic functions $\chi_{_B}$. Because of this result, ${\mathcal{P}}(A)$ is sometimes also denoted by $2^A$, and in this way the term *power set* for ${\mathcal{P}}(A)$ is justified.

::: نتیجه
${\mathrm{Card}({\mathcal{P}}(A))=2^{{\mathrm{Card}(A)}}}$. $\square$
:::

::: حاشیه-آزاد
In fact, Cantor's theorem also states that $\mathfrak{a}\prec 2^{\mathfrak{a}}$.
:::

This is what we had already seen in the finite case: every set with $n$ elements has $2^n$ subsets.

Now let us return to the question we raised at the end of the previous section. Are the cardinal number of $\mathbb{R}$ and the cardinal number of ${\mathcal{P}}(\mathbb{N})$ the same?

::: قضیه #st86
$\mathbb{R}~\simeq{\mathcal{P}}(\mathbb{N})$.
:::

::: اثبات @st86
We show that $\mathbb{R}~\simeq 2^{\mathbb{N}}$. For this, since $[0,1]\simeq~\mathbb{R}$, we may prove that $[0,1]\simeq 2^{\mathbb{N}}$. We know that every number $x$ in $(0,1]$ has a base-2 representation of the form $0.x_1x_2\ldots$, where the $x_i$s are 0 or 1. To make the representation unique, we take it to be non-terminating. Now define $\varphi:(0,1]\to 2^{\mathbb{N}}$ by $\varphi(x)=\chi_{_{A_x}}$, where $A_x$ is the set of all indices $i$ such that $x_i=1$. Then $\varphi$ is one-to-one, but it is not onto, because the sequences that are zero from some point on are not obtained. Since the function $x\mapsto\frac{x+1}2$ is a one-to-one function from $[0,1]$ into $(0,1]$, its composition with $\varphi$ is a one-to-one function from $[0,1]$ into $2^{\mathbb{N}}$, and so by @st74 we have $[0,1]\preceq 2^{\mathbb{N}}$. Conversely, define $\psi:2^{\mathbb{N}}\to[0,1]$ by $\psi(\chi_{_A})=\sum_{i\in A}3^{-(i+1)}$. In other words, $\psi(\chi_{_A})$ is the number whose base-3 representation uses only the digits 0 and 1 and whose $(i+1)$th digit is 1 if and only if $i\in A$. Two different base-3 representations without the digit 2 represent different numbers, and so $\psi$ is one-to-one. Hence $2^{\mathbb{N}}\preceq[0,1]$, and by @st77 we have $[0,1]\simeq 2^{\mathbb{N}}$. So the statement holds.
:::

Now let us list some properties of addition, multiplication and exponentiation. We prove some of these statements and leave others as exercises.

::: حاشیه-آزاد
By now you should have come to the conclusion that you should not move past anything until you have proved it!
:::

::: قضیه
Let $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ be three arbitrary cardinal numbers. Then

$i$. $\mathfrak{a}~+~\mathfrak{b}$ is also a cardinal number (closure of addition);

$ii$. $(\mathfrak{a}+\mathfrak{b})+\mathfrak{c}=\mathfrak{a}+(\mathfrak{b}+\mathfrak{c})$ (associativity of addition);

$iii$. $\mathfrak{a}+0=0+\mathfrak{a}=\mathfrak{a}$ (existence of an identity element for addition);

$iv$. if $\mathfrak{a}$ is an [[infinite]] cardinal number and $\mathfrak{b}$ is a finite cardinal number, then $\mathfrak{a}+\mathfrak{b}=\mathfrak{b}+\mathfrak{a}=\mathfrak{a}$;

$v$. if $\mathfrak{a}$ is an uncountable cardinal number, then $\mathfrak{a}+\aleph_0=\aleph_0+\mathfrak{a}=\mathfrak{a}$;

$vi$. $\mathfrak{a}+\mathfrak{b}=\mathfrak{b}+\mathfrak{a}$ (commutativity of addition). $\square$
:::

::: قضیه
Let $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ be three arbitrary cardinal numbers. Then

$i$. $\mathfrak{a}~\cdot~\mathfrak{b}$ is also a cardinal number (closure of multiplication);

$ii$. $(\mathfrak{a}\cdot\mathfrak{b})\cdot\mathfrak{c}=\mathfrak{a}\cdot(\mathfrak{b}\cdot\mathfrak{c})$ (associativity of multiplication);

$iii$. $\mathfrak{a}\cdot 1=1\cdot\mathfrak{a}=\mathfrak{a}$ (existence of an identity element for multiplication);

$iv$. if $\mathfrak{a}$ is an infinite cardinal number and $\mathfrak{b}$ is a finite cardinal number, then $\mathfrak{a}\cdot\mathfrak{b}=\mathfrak{b}\cdot\mathfrak{a}=\mathfrak{a}$;

$v$. if $\mathfrak{a}$ is an uncountable cardinal number, then $\mathfrak{a}\cdot\aleph_0=\aleph_0\cdot\mathfrak{a}=\mathfrak{a}$;

$vi$. $\mathfrak{a}\cdot\mathfrak{b}=\mathfrak{b}\cdot\mathfrak{a}$ (commutativity of multiplication). $\square$
:::

::: قضیه #st87
Multiplication is distributive over addition.
:::

::: اثبات @st87
Let $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ be three arbitrary cardinal numbers and let $A$, $B$ and $C$ be representatives of $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ respectively, such that $B\cap C=\phi$. To prove that $\mathfrak{a}\cdot(\mathfrak{b}+\mathfrak{c})=\mathfrak{a}\cdot\mathfrak{b}+\mathfrak{a}\cdot\mathfrak{c}$, it is enough to show that
$$A\times(B\cup C)\simeq (A\times B)\cup (A\times C).$$
But we know a stronger statement than this; in fact, instead of equinumerosity, equality holds.
:::

::: حاشیه-آزاد
Where did we use the assumption $B\cap C=\phi$?
:::

::: حاشیه-نقل‌قول
Mathematics is the tool specially suited for dealing with abstract concepts of any kind and there is no limit to its power in this field.
گوینده: Paul Adrien Maurice Dirac
سال‌ها: 8 Aug 1902 – 20 Oct 1984
:::

We end this chapter here and leave some of the statements about the arithmetic of cardinal numbers to you as exercises. Do not forget that it is through repetition and constant writing that you can engrave what you know in your mind, so that you always carry it with you. No book is enough for learning everything.

## 7.6 Exercises



::: تمرین #x7-6-1 [محض]
Let $A$ and $B$ be two non-empty [[set|sets]]. Prove that there is a [[one-to-one]] correspondence from $A$ into $B$ or a [[one-to-one correspondence]] from $B$ into $A$, and deduce that $A\preceq B$ or $B\preceq A$.
--- راهنمایی 1
Consider the set of all one-to-one functions whose domain is a subset of $A$ and whose range is a subset of $B$. Order this set by the relation $\subseteq$ and apply Zorn's lemma.
--- راهنمایی 2
If $f$ is a maximal element, show that the domain of $f$ is $A$ or its range is $B$. Otherwise an ordered pair can be added to $f$.
--- پاسخ
Let $\mathcal{K}$ be the set of all one-to-one functions $f$ with $f\subseteq A\times B$, that is, the domain of $f$ is a subset of $A$ and its range is a subset of $B$. Then $(\mathcal{K},\subseteq)$ is an ordered set, and since $\phi\in\mathcal{K}$, it is non-empty.

Let $\mathcal{C}$ be a chain in $\mathcal{K}$ and $g=\bigcup\mathcal{C}$. If $(x,y),(x,y')\in g$ then $(x,y)\in f_1$ and $(x,y')\in f_2$ for some $f_1,f_2\in\mathcal{C}$. Since $\mathcal{C}$ is a chain, say $f_1\subseteq f_2$, so both pairs lie in the function $f_2$ and $y=y'$. So $g$ is a function. In the same way, if $(x,y),(x',y)\in g$ then both lie in a single element of $\mathcal{C}$, and since that element is one-to-one, $x=x'$. So $g$ is one-to-one, $g\subseteq A\times B$, and $g\in\mathcal{K}$ is an upper bound for $\mathcal{C}$. By Zorn's lemma (@st62) there is a maximal element $f$ in $\mathcal{K}$.

We claim that the domain of $f$ is $A$ or the range of $f$ is $B$. If not, there exist $a\in A$ outside the domain of $f$ and $b\in B$ outside the range of $f$. Then $f\cup\{(a,b)\}$ is a one-to-one function that belongs to $\mathcal{K}$ and properly contains $f$. This contradicts the maximality of $f$.

If the domain of $f$ is $A$, then $f$ is a one-to-one function from $A$ into $B$. If the range of $f$ is $B$, then $f^{-1}$ is a one-to-one function from $B$ into $A$. By @st74, in the first case $A\preceq B$ and in the second case $B\preceq A$. Note that the non-emptiness of $A$ and $B$ was not used in this proof.
:::

::: تمرین #x7-6-2 [محض]
Suppose $A\subseteq B$. Prove that ${\mathrm{Card}(A)\preceq{\mathrm{Card}(B)}}$.
--- راهنمایی 1
Consider the inclusion function $x\mapsto x$ from $A$ to $B$.
--- پاسخ
The function $i:A\to B$ given by $i(x)=x$ is a one-to-one function from $A$ into $B$, because $A\subseteq B$. By @st74 we have $A\preceq B$. Since $A$ is a representative of ${\mathrm{Card}(A)}$ and $B$ is a representative of ${\mathrm{Card}(B)}$, by the definition (and its well-definedness, @st76) ${\mathrm{Card}(A)}\preceq{\mathrm{Card}(B)}$.
:::

::: تمرین #x7-6-3 [محض]
Let $n$ be a finite [[cardinal number]]. Prove that $n\prec\aleph_0$.
--- راهنمایی 1
Choose representatives of $\mathbb{N}_n$ and $\mathbb{N}$ and check the definition of $\prec$ between sets.
--- پاسخ
If $n=0$, then $\phi$ is a representative of it. $\phi$ is a proper subset of $\mathbb{N}$ and is not equinumerous with $\mathbb{N}$, because there is no function from $\phi$ onto the non-empty set $\mathbb{N}$. So $\phi\prec\mathbb{N}$.

If $n\in\mathbb{N}$, we choose the representative $\mathbb{N}_n=\{1,\ldots,n\}$ for $n$ and $\mathbb{N}$ for $\aleph_0$. $\mathbb{N}_n$ is a subset of $\mathbb{N}$, and a proper one, because $n+1\notin\mathbb{N}_n$. So $\mathbb{N}_n$ is equinumerous with a proper subset of $\mathbb{N}$ (namely itself). On the other hand, by @st68 the set $\mathbb{N}_n$ is finite, while $\mathbb{N}$ is infinite (it is equinumerous with $\mathbb{E}$). By @corfin these two sets cannot be equinumerous. Hence $\mathbb{N}_n\prec\mathbb{N}$, and consequently $n\prec\aleph_0$.
:::

::: تمرین #x7-6-4 [محض]
Define a [[function]] from $\mathbb{R}$ onto $\mathbb{N}$. Is there a one-to-one function from $\mathbb{R}$ onto $\mathbb{N}$?
--- راهنمایی 1
Use the integer part of $|x|$, and note that $\mathbb{N}$ starts at 1.
--- راهنمایی 2
For the second part, if such a function existed, what kind of set would $\mathbb{R}$ be?
--- پاسخ
We define the function $f:\mathbb{R}\to\mathbb{N}$ by $f(x)=\lfloor|x|\rfloor+1$. Since $\lfloor|x|\rfloor$ is a non-negative integer, $f(x)\in\mathbb{N}$. Moreover, for every $n\in\mathbb{N}$ we have $f(n-1)=(n-1)+1=n$, so $f$ is onto.

There is no one-to-one function from $\mathbb{R}$ onto $\mathbb{N}$. If there were such a function, $\mathbb{R}$ would be equinumerous with $\mathbb{N}$ and hence countable. Then $]0,1[$ would be an infinite subset of a countable set (it is infinite because it contains the countable set $\{\frac1{n+1}:n\in\mathbb{N}\}$, and we apply @superset), and by @x7-6-8 it would be countable. This contradicts @st72.
:::

::: تمرین #x7-6-5 [محض]
Prove that if $A\subseteq B$ then $A^C\subseteq B^C$.
--- راهنمایی 1
Recall that $A^C$ is the set of all functions defined on $C$ into $A$.
--- پاسخ
Let $f\in A^C$. Then $f$ is a function with domain $C$ whose range is a subset of $A$. Since $A\subseteq B$, the range of $f$ is also a subset of $B$, and so $f$ is a function on $C$ into $B$, that is, $f\in B^C$. So $A^C\subseteq B^C$.
:::

::: تمرین #x7-6-6 [محض]
Let $A$ be a set, $\mathcal{W}$ the set of all [[partial order|partial orders]] on $A$ and $\mathcal{S}$ the set of all strict orders on $A$. Prove that ${\mathcal{W}}\simeq{\mathcal{S}}$.
--- راهنمایی 1
Recall @preceqprec. Remove the diagonal $\iota_A$ from a partial order, and add the diagonal to a strict order.
--- پاسخ
We define the function $\Phi:\mathcal{W}\to\mathcal{S}$ by $\Phi(R)=R\setminus\iota_A$ and the function $\Psi:\mathcal{S}\to\mathcal{W}$ by $\Psi(R)=R\cup\iota_A$. By @preceqprec these two functions are well defined, that is, their values lie in $\mathcal{S}$ and $\mathcal{W}$ respectively.

If $R\in\mathcal{W}$ then $R$ is reflexive, and so $\iota_A\subseteq R$. Hence $\Psi(\Phi(R))=(R\setminus\iota_A)\cup\iota_A=R$. If $R\in\mathcal{S}$ then $R$ is irreflexive, and so $R\cap\iota_A=\phi$. Hence $\Phi(\Psi(R))=(R\cup\iota_A)\setminus\iota_A=R$.

Therefore $\Psi\circ\Phi=\iota_{\mathcal{W}}$ and $\Phi\circ\Psi=\iota_{\mathcal{S}}$. So $\Phi$ is one-to-one and onto, and consequently $\mathcal{W}\simeq\mathcal{S}$.
:::

::: تمرین #x7-6-7 [محض]
Let $A$ be a set, $\mathcal{E}$ the set of all [[equivalence relation|equivalence relations]] on $A$ and $\mathcal{P}$ the set of all [[partition|partitions]] of $A$. Prove that ${\mathcal{E}}\simeq{\mathcal{P}}$.
--- راهنمایی 1
Assign to each equivalence relation its quotient set (@st20), and to each partition the equivalence relation it induces (@st21).
--- پاسخ
We define the function $\Phi:\mathcal{E}\to\mathcal{P}$ by $\Phi(E)=A/E$, which is well defined by @st20. We define the function $\Psi:\mathcal{P}\to\mathcal{E}$ by $\Psi(\mathcal{M})=\simeq_{\mathcal{M}}$, where $a\simeq_{\mathcal{M}}b$ means that $a$ and $b$ lie in the same element of $\mathcal{M}$. By @st21 this function is also well defined.

By @st22, for every partition $\mathcal{M}$ we have $\Phi(\Psi(\mathcal{M}))=A/\simeq_{\mathcal{M}}=\mathcal{M}$.

Now let $E\in\mathcal{E}$. We have $a\,\Psi(\Phi(E))\,b$ if and only if there is a class $[c]$ such that $a,b\in[c]$. If $aEb$ then $a,b\in[a]$. Conversely, if $a,b\in[c]$ then by @st19 we have $[a]=[c]=[b]$, so $b\in[a]$, that is, $aEb$. So $\Psi(\Phi(E))=E$.

Therefore $\Phi$ and $\Psi$ are inverses of each other, and $\Phi$ is a one-to-one correspondence from $\mathcal{E}$ onto $\mathcal{P}$. So $\mathcal{E}\simeq\mathcal{P}$. This is exactly the statement of @st23.
:::

::: تمرین #x7-6-8 [محض]
Prove that every [[infinite]] [[subset]] of a [[countable]] set is a countable set.
--- راهنمایی 1
It is enough to prove the statement for infinite subsets of $\mathbb{N}$. Why?
--- راهنمایی 2
Number the elements of the infinite subset $T\subseteq\mathbb{N}$ in increasing order: $t_1=\min T$ and $t_{n+1}=\min(T\setminus\{t_1,\ldots,t_n\})$.
--- پاسخ
Let $B$ be countable and $S\subseteq B$ infinite. There is a one-to-one correspondence $g:B\to\mathbb{N}$. Put $T=g(S)$. Then $g|_S$ is a one-to-one correspondence between $S$ and $T$, so $S\simeq T$, and by @corfin the set $T\subseteq\mathbb{N}$ is infinite. It is enough to show that $T\simeq\mathbb{N}$.

By the well-ordering principle of the arithmetic numbers (@st9) we put $t_1=\min T$, and if $t_1,\ldots,t_n$ have been determined, $t_{n+1}=\min(T\setminus\{t_1,\ldots,t_n\})$. The latter set is non-empty, because otherwise $T=\{t_1,\ldots,t_n\}\simeq\mathbb{N}_n$, and by @st68 and @corfin the set $T$ would be finite.

Since $t_{n+1}$ is an element of $T\setminus\{t_1,\ldots,t_{n-1}\}$ and $t_n$ is the minimum of this set, $t_n\leq t_{n+1}$, and since $t_{n+1}\neq t_n$ we have $t_n<t_{n+1}$. So the sequence is strictly increasing, and the function $h:\mathbb{N}\to T$ given by $h(n)=t_n$ is one-to-one. Moreover, by induction $t_n\geq n$, because $t_1\geq1$ and $t_{n+1}>t_n\geq n$.

$h$ is onto. Suppose $t\in T$ and $t\notin\{t_1,\ldots,t_t\}$. Then for every $k\leq t$ we have $t\in T\setminus\{t_1,\ldots,t_{k-1}\}$, and so $t_k\leq t$. In particular $t_t\leq t$. On the other hand $t_t\geq t$, so $t_t=t$, which contradicts the assumption. Therefore $h$ is a one-to-one correspondence between $\mathbb{N}$ and $T$, and $S\simeq T\simeq\mathbb{N}$, that is, $S$ is countable.
:::

::: حاشیه-آزاد
It is clear that the set of prime numbers is countable, but do you know a one-to-one correspondence between the set of prime numbers and the set of [[natural numbers]]?
:::

::: تمرین #x7-6-9 [محض]
Let $P_n$ be the set of all $p^n$ where $p$ is a prime number. Put $M=\cup_{n=1}^\infty P_n$. Prove that $M$ is countable.
--- راهنمایی 1
$M$ is a subset of $\mathbb{N}$. You only need to show that $M$ is infinite and apply @x7-6-8.
--- راهنمایی 2
Consider the powers of the prime number 2.
--- پاسخ
Every element of $M$ is a natural number, so $M\subseteq\mathbb{N}$. The set $D=\{2^n:n\in\mathbb{N}\}$ is a subset of $M$, because 2 is a prime number and $2^n\in P_n$. The function $n\mapsto 2^n$ is strictly increasing and hence one-to-one, so $D\simeq\mathbb{N}$ and $D$ is infinite. By @superset the set $M$ is infinite too. Now $M$ is an infinite subset of the countable set $\mathbb{N}$, and by @x7-6-8 it is countable.

Another way is to note that, since there are infinitely many prime numbers, each $P_n$ is an infinite subset of $\mathbb{N}$ and hence countable, and then to apply @st69.
:::

::: تمرین #x7-6-10 [محض]
Let $A$ be a finite non-empty set and $B$ a countable set. Prove that $A\times B$ is countable.
--- راهنمایی 1
$A$ is equinumerous with $\mathbb{N}_k$. So $A\times B$ is equinumerous with $\mathbb{N}_k\times\mathbb{N}$, which is a subset of $\mathbb{N}\times\mathbb{N}$.
--- پاسخ
The assumption that $A$ is non-empty is needed, because if $A=\phi$ then $A\times B=\phi$ is not countable.

By @nk there is a number $k\in\mathbb{N}$ such that $A\simeq\mathbb{N}_k$. Also $B\simeq\mathbb{N}$. As in the proof of @st83, if $f:A\to\mathbb{N}_k$ and $g:B\to\mathbb{N}$ are one-to-one correspondences, then $(a,b)\mapsto(f(a),g(b))$ is a one-to-one correspondence between $A\times B$ and $\mathbb{N}_k\times\mathbb{N}$.

The set $\mathbb{N}_k\times\mathbb{N}$ is a subset of $\mathbb{N}\times\mathbb{N}$, which is countable by @st71. Moreover, it contains $\{1\}\times\mathbb{N}\simeq\mathbb{N}$, and so by @superset it is infinite. By @x7-6-8 the set $\mathbb{N}_k\times\mathbb{N}$ is countable, and consequently $A\times B$ is countable too.
:::

::: تمرین #x7-6-11 [محض]
Prove directly that the intervals $[a,b]$, $[a,b[$, $]a,b]$ and $]a,b[$ are [[equinumerous]] with $\mathbb{R}$.
--- راهنمایی 1
First map $]a,b[$ to $]-1,1[$ by a linear function, and then use $x\mapsto\frac{x}{1-|x|}$.
--- راهنمایی 2
To add the endpoints, use the idea of Hilbert's hotel: move a sequence of distinct points inside the interval forward by one or two places, so as to make room for the endpoints.
--- پاسخ
We assume $a<b$. All the functions we construct below are one-to-one correspondences, and since $\simeq$ is an equivalence relation (@st63), it is enough to make each interval equinumerous with $]a,b[$ and $]a,b[$ equinumerous with $\mathbb{R}$.

$]a,b[\simeq\mathbb{R}$. The function $u(x)=\frac{2x-a-b}{b-a}$ is a one-to-one correspondence between $]a,b[$ and $]-1,1[$ (its inverse is $y\mapsto\frac{(b-a)y+a+b}2$). The function $v:]-1,1[\to\mathbb{R}$ given by $v(x)=\frac{x}{1-|x|}$ is also a one-to-one correspondence, because $v$ maps positive numbers to positive numbers and negative ones to negative ones, and its inverse is $w(y)=\frac{y}{1+|y|}$: for $y\in\mathbb{R}$ we have $|w(y)|<1$, and one easily checks that $v(w(y))=y$ and $w(v(x))=x$. So $v\circ u$ is a one-to-one correspondence between $]a,b[$ and $\mathbb{R}$.

For the remaining intervals we put $c_n=a+\frac{b-a}{2^n}$ for $n\in\mathbb{N}$. These numbers are distinct and all lie in $]a,b[$.

$[a,b[\simeq]a,b[$. We define the function $h(a)=c_1$, $h(c_n)=c_{n+1}$, and $h(x)=x$ for all other $x$. $h$ is one-to-one and its range is $\{c_1\}\cup\{c_2,c_3,\ldots\}\cup(]a,b[\setminus\{c_n:n\in\mathbb{N}\})=]a,b[$.

$]a,b]\simeq]a,b[$. In the same way, $h(b)=c_1$, $h(c_n)=c_{n+1}$, and $h(x)=x$ for all other $x$.

$[a,b]\simeq]a,b[$. We define the function $h(a)=c_1$, $h(b)=c_2$, $h(c_n)=c_{n+2}$, and $h(x)=x$ for all other $x$. This function is also one-to-one and its range is $]a,b[$.

Therefore all four intervals are equinumerous with $\mathbb{R}$.
:::

::: تمرین #x7-6-12 [محض]
Prove that $1+2+\ldots+n+\ldots=\aleph_0$.
--- راهنمایی 1
The sum of a family of cardinal numbers, like the sum of two cardinal numbers, is the cardinal number of the union of pairwise disjoint representatives. For $n$ take the representative $\{n\}\times\mathbb{N}_n$.
--- راهنمایی 2
The union of these representatives is the set $\{(n,k):1\leq k\leq n\}$. Number them row by row.
--- پاسخ
We define the sum of a family of cardinal numbers, as for the sum of two numbers, to be the cardinal number of the union of pairwise disjoint representatives of them. For $n\in\mathbb{N}$ we choose the representative $A_n=\{n\}\times\mathbb{N}_n$ for $n$. These sets are pairwise disjoint and
$$U=\bigcup_{n\in\mathbb{N}}A_n=\{(n,k):n\in\mathbb{N},\ 1\leq k\leq n\}.$$

Put $T_n=\frac{n(n+1)}2$ and $T_0=0$. We define the function $\varphi:U\to\mathbb{N}$ by $\varphi(n,k)=T_{n-1}+k$. Since $1\leq k\leq n$, we have $T_{n-1}<\varphi(n,k)\leq T_{n-1}+n=T_n$.

The blocks $\{T_{n-1}+1,\ldots,T_n\}$ for $n\in\mathbb{N}$ are pairwise disjoint and cover $\mathbb{N}$, because $T_n$ is strictly increasing and exceeds every natural number. So for every $m\in\mathbb{N}$ there is a unique $n$ with $T_{n-1}<m\leq T_n$, and with $k=m-T_{n-1}$ we have $(n,k)\in U$ and $\varphi(n,k)=m$. The uniqueness shows that $\varphi$ is one-to-one and the existence shows that $\varphi$ is onto. So $U\simeq\mathbb{N}$ and
$$1+2+\ldots+n+\ldots={\mathrm{Card}(U)}=\aleph_0.$$
:::

::: تمرین #x7-6-13 [محض]
Is a countable product of countable sets a countable set?
--- راهنمایی 1
The answer is negative. By choosing one-to-one correspondences $A_n\simeq\mathbb{N}$, turn the problem into one about $\mathbb{N}^{\mathbb{N}}$.
--- راهنمایی 2
Embed $2^{\mathbb{N}}$ in $\mathbb{N}^{\mathbb{N}}$ in a one-to-one way and use Cantor's theorem. For the upper bound, identify each function with its graph, which is a subset of $\mathbb{N}\times\mathbb{N}$.
--- پاسخ
No. Let $\{A_n\}_{n\in\mathbb{N}}$ be a family of countable sets. By the axiom of choice, for each $n$ we choose a one-to-one correspondence $h_n:\mathbb{N}\to A_n$. The function $x\mapsto(h_n^{-1}(x_n))_{n\in\mathbb{N}}$ is a one-to-one correspondence between $\prod_{n=1}^\infty A_n$ and $\mathbb{N}^{\mathbb{N}}$. So it is enough to examine $\mathbb{N}^{\mathbb{N}}$.

The lower bound. The function $\chi\mapsto\chi+1$ (that is, $n\mapsto\chi(n)+1$) from $2^{\mathbb{N}}$ to $\mathbb{N}^{\mathbb{N}}$ is one-to-one. So by @st74 and @st85 we have ${\mathcal{P}}(\mathbb{N})\simeq2^{\mathbb{N}}\preceq\mathbb{N}^{\mathbb{N}}$. If $\mathbb{N}^{\mathbb{N}}$ were countable, we would get ${\mathcal{P}}(\mathbb{N})\preceq\mathbb{N}$, and together with $\mathbb{N}\preceq{\mathcal{P}}(\mathbb{N})$ and @st77 we would conclude ${\mathcal{P}}(\mathbb{N})\simeq\mathbb{N}$, which contradicts Cantor's theorem (@st78). So the product is uncountable.

In fact its cardinal number can be determined exactly. The function that maps each $f\in\mathbb{N}^{\mathbb{N}}$ to its graph $f\subseteq\mathbb{N}\times\mathbb{N}$ is one-to-one, so $\mathbb{N}^{\mathbb{N}}\preceq{\mathcal{P}}(\mathbb{N}\times\mathbb{N})$. Since $\mathbb{N}\times\mathbb{N}\simeq\mathbb{N}$ (@st71), by @st84 and @st85 we have ${\mathcal{P}}(\mathbb{N}\times\mathbb{N})\simeq2^{\mathbb{N}\times\mathbb{N}}\simeq2^{\mathbb{N}}\simeq{\mathcal{P}}(\mathbb{N})$. By @st77 and @st86
$${\mathrm{Card}\Big(\prod_{n=1}^\infty A_n\Big)}={\mathrm{Card}(\mathbb{N}^{\mathbb{N}})}=2^{\aleph_0}=\aleph_1.$$
:::

::: تمرین #x7-6-14 [محض]
Let $\{A_n\}$ be a sequence of finite sets, each with at least two elements. Determine ${\mathrm{Card}(\prod_{n=1}^\infty A_n)}$.
--- راهنمایی 1
Choose two distinct elements from each $A_n$ so as to embed $2^{\mathbb{N}}$ in the product.
--- راهنمایی 2
For the upper bound, embed each $A_n$ in $\mathbb{N}$ in a one-to-one way and use @x7-6-13.
--- پاسخ
The answer is $\aleph_1$, that is, the product is equinumerous with $\mathbb{R}$.

The lower bound. By the axiom of choice, for each $n$ we choose two distinct elements $u_n\neq v_n$ of $A_n$. We define the function $\Phi:2^{\mathbb{N}}\to\prod_{n=1}^\infty A_n$ so that the $n$th coordinate of $\Phi(\chi)$ is $u_n$ if $\chi(n)=0$ and $v_n$ if $\chi(n)=1$. If $\chi\neq\chi'$, then at some index $n$ we have $\chi(n)\neq\chi'(n)$, and the $n$th coordinates of $\Phi(\chi)$ and $\Phi(\chi')$ are different. So $\Phi$ is one-to-one and $2^{\mathbb{N}}\preceq\prod_{n=1}^\infty A_n$.

The upper bound. Each $A_n$ is finite and non-empty, and by @nk it is equinumerous with a set $\mathbb{N}_{k_n}\subseteq\mathbb{N}$. By the axiom of choice, for each $n$ we choose a one-to-one function $g_n:A_n\to\mathbb{N}$. The function $x\mapsto(g_n(x_n))_{n\in\mathbb{N}}$ from $\prod_{n=1}^\infty A_n$ to $\mathbb{N}^{\mathbb{N}}$ is one-to-one. In the solution of @x7-6-13 we saw that $\mathbb{N}^{\mathbb{N}}\preceq{\mathcal{P}}(\mathbb{N})\simeq2^{\mathbb{N}}$.

So $2^{\mathbb{N}}\preceq\prod_{n=1}^\infty A_n\preceq2^{\mathbb{N}}$, and by @st77 and @st86
$${\mathrm{Card}\Big(\prod_{n=1}^\infty A_n\Big)}=2^{\aleph_0}=\aleph_1.$$
:::

::: تمرین #x7-6-15 [محض]
Let $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ be three arbitrary cardinal numbers. Prove that $\mathfrak{a}^{\mathfrak{b}+\mathfrak{c}}=\mathfrak{a}^{\mathfrak{b}}\cdot\mathfrak{a}^{\mathfrak{c}}$, $(\mathfrak{a}^{\mathfrak{b}})^{\mathfrak{c}}=\mathfrak{a}^{{\mathfrak{b}}\cdot{\mathfrak{c}}}$ and $(\mathfrak{a}{\mathfrak{b}})^{\mathfrak{c}}=\mathfrak{a}^{\mathfrak{c}}\cdot\mathfrak{b}^{\mathfrak{c}}$.
--- راهنمایی 1
Take representatives of $A$, $B$ and $C$ (with $B\cap C=\phi$ in the first law), and for each law build a one-to-one correspondence between the two sets of functions.
--- راهنمایی 2
In the first law, restrict the function to $B$ and to $C$. In the second law, view the function of two variables $f(b,c)$, for each fixed $c$, as a function of $b$. In the third law, split the function into its two coordinates.
--- پاسخ
Let $A$, $B$ and $C$ be representatives of $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ respectively, and by @st81 assume $B\cap C=\phi$. Recall that $X^Y$ is the set of functions on $Y$ into $X$.

$i$. $\mathfrak{a}^{\mathfrak{b}+\mathfrak{c}}$ is the cardinal number of $A^{B\cup C}$ and $\mathfrak{a}^{\mathfrak{b}}\cdot\mathfrak{a}^{\mathfrak{c}}$ is the cardinal number of $A^B\times A^C$. We define the function $\Phi(f)=(f|_B,f|_C)$. If $\Phi(f)=\Phi(g)$ then $f$ and $g$ are equal on $B$ and on $C$, and hence on $B\cup C$, so $f=g$. For $(g,h)\in A^B\times A^C$, since the domains of $g$ and $h$ are disjoint, $f=g\cup h$ is a function on $B\cup C$ into $A$ and $\Phi(f)=(g,h)$. So $\Phi$ is a one-to-one correspondence.

$ii$. $(\mathfrak{a}^{\mathfrak{b}})^{\mathfrak{c}}$ is the cardinal number of $(A^B)^C$ and $\mathfrak{a}^{\mathfrak{b}\cdot\mathfrak{c}}$ is the cardinal number of $A^{B\times C}$. For $F\in(A^B)^C$ we define the function $\Psi(F)\in A^{B\times C}$ by $\Psi(F)(b,c)=F(c)(b)$. If $\Psi(F)=\Psi(G)$ then for every $c$ and every $b$ we have $F(c)(b)=G(c)(b)$, so $F(c)=G(c)$ for every $c$ and $F=G$. For $f\in A^{B\times C}$ we put $F(c)=(b\mapsto f(b,c))$. Then $F\in(A^B)^C$ and $\Psi(F)=f$. So $\Psi$ is a one-to-one correspondence.

$iii$. $(\mathfrak{a}\mathfrak{b})^{\mathfrak{c}}$ is the cardinal number of $(A\times B)^C$ and $\mathfrak{a}^{\mathfrak{c}}\cdot\mathfrak{b}^{\mathfrak{c}}$ is the cardinal number of $A^C\times B^C$. If $\pi_1(x,y)=x$ and $\pi_2(x,y)=y$, we define the function $\Theta(h)=(\pi_1\circ h,\pi_2\circ h)$. If $\Theta(h)=\Theta(k)$ then for every $c$ both coordinates of $h(c)$ and $k(c)$ are equal, so $h=k$. For $(u,v)\in A^C\times B^C$ the function $h(c)=(u(c),v(c))$ is in $(A\times B)^C$ and $\Theta(h)=(u,v)$. So $\Theta$ is a one-to-one correspondence.

By the well-definedness of the operations (@st82, @st83 and @st84), all three equalities hold.
:::

::: تمرین #x7-6-16 [محض]
Let $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ be three arbitrary cardinal numbers with $\mathfrak{a}$ $\preceq$ $\mathfrak{b}$. Prove that $\mathfrak{a}\mathfrak{c}\preceq\mathfrak{b}\mathfrak{c}$.
--- راهنمایی 1
If $f:A\to B$ is one-to-one, consider the function $(x,z)\mapsto(f(x),z)$ on $A\times C$.
--- پاسخ
Let $A$, $B$ and $C$ be representatives of $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$. Since $\mathfrak{a}\preceq\mathfrak{b}$, by @st74 there is a one-to-one function $f:A\to B$. We define the function $F:A\times C\to B\times C$ by $F(x,z)=(f(x),z)$. If $F(x,z)=F(x',z')$ then $f(x)=f(x')$ and $z=z'$, and since $f$ is one-to-one, $x=x'$. So $F$ is one-to-one, and by @st74 we have $A\times C\preceq B\times C$, that is, $\mathfrak{a}\cdot\mathfrak{c}\preceq\mathfrak{b}\cdot\mathfrak{c}$.
:::

::: تمرین #x7-6-17 [محض]
Let $\mathfrak{a}$ be an arbitrary cardinal number. Prove that $\mathfrak{a}^1=\mathfrak{a}$ and $1^{\mathfrak{a}}=1$.
--- راهنمایی 1
Take the representative $\{*\}$ for 1. A function on $\{*\}$ is determined by a single value, and there is only one function on $A$ into $\{*\}$.
--- پاسخ
Let $A$ be a representative of $\mathfrak{a}$ and $\{*\}$ a representative of 1.

$\mathfrak{a}^1$ is the cardinal number of $A^{\{*\}}$. The function $\Phi:A^{\{*\}}\to A$ given by $\Phi(f)=f(*)$ is a one-to-one correspondence. Indeed, two functions on $\{*\}$ that agree at $*$ are equal, and for every $a\in A$ the function $f=\{(*,a)\}$ is in $A^{\{*\}}$ and $\Phi(f)=a$. So $\mathfrak{a}^1=\mathfrak{a}$.

$1^{\mathfrak{a}}$ is the cardinal number of $\{*\}^A$. Every function on $A$ into $\{*\}$ maps all elements of $A$ to $*$, and so equals $A\times\{*\}$. So $\{*\}^A=\{A\times\{*\}\}$ has one element (even when $A=\phi$, in which case its only element is the empty function), and $1^{\mathfrak{a}}=1$.
:::

::: تمرین #x7-6-18 [محض]
Let $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$ be three arbitrary cardinal numbers with $\mathfrak{a}$ $\preceq$ $\mathfrak{b}$. Prove that if $\mathfrak{c}\neq0$ then $\mathfrak{c}^{\mathfrak{a}}\preceq\mathfrak{c}^{\mathfrak{b}}$. Also prove that $\mathfrak{a}^{\mathfrak{c}}\preceq\mathfrak{b}^{\mathfrak{c}}$. Note that if $\mathfrak{c}=0$ and $\mathfrak{a}\neq0$, then $\mathfrak{c}^{\mathfrak{a}}=\mathfrak{c}^{\mathfrak{b}}=0$ and the first statement still holds. The only case in which the first statement fails is $\mathfrak{c}=0$ and $\mathfrak{a}=0\neq\mathfrak{b}$, since $0^0=1$ and $0^{\mathfrak{b}}=0$.
--- راهنمایی 1
For the second statement, if $f:A\to B$ is one-to-one, consider $\varphi\mapsto f\circ\varphi$.
--- راهنمایی 2
For the first statement, extend a function on $A$, with the help of $f$, to a function on $B$, and outside $f(A)$ give it a constant value from $C$. The assumption $\mathfrak{c}\neq0$ guarantees that such a value exists.
--- پاسخ
Let $A$, $B$ and $C$ be representatives of $\mathfrak{a}$, $\mathfrak{b}$ and $\mathfrak{c}$, and by @st74 let $f:A\to B$ be a one-to-one function.

$\mathfrak{a}^{\mathfrak{c}}\preceq\mathfrak{b}^{\mathfrak{c}}$. We define the function $\Phi:A^C\to B^C$ by $\Phi(\varphi)=f\circ\varphi$. If $f\circ\varphi=f\circ\psi$ then for every $z\in C$ we have $f(\varphi(z))=f(\psi(z))$, and since $f$ is one-to-one, $\varphi(z)=\psi(z)$. So $\Phi$ is one-to-one and $A^C\preceq B^C$.

$\mathfrak{c}^{\mathfrak{a}}\preceq\mathfrak{c}^{\mathfrak{b}}$. The assumption $\mathfrak{c}\neq0$ is needed, because this statement is false when $\mathfrak{c}=0$ and $\mathfrak{a}=0\neq\mathfrak{b}$: $0^0={\mathrm{Card}(\phi^\phi)}=1$, because the empty function is the only function on $\phi$, but $0^{\mathfrak{b}}=0$ for $\mathfrak{b}\neq0$, because there is no function on a non-empty set into $\phi$. (If $\mathfrak{c}=0$ and $\mathfrak{a}\neq0$ then $\mathfrak{c}^{\mathfrak{a}}=0$ and the statement is trivial.) Since $\mathfrak{c}\neq0$, the set $C$ is non-empty.

We choose an element $c_0\in C$. For $\varphi\in C^A$ we define the function $\Psi(\varphi):B\to C$ as follows: if $y=f(x)$ then $\Psi(\varphi)(y)=\varphi(x)$, and if $y\notin f(A)$ then $\Psi(\varphi)(y)=c_0$. Since $f$ is one-to-one, $x$ is uniquely determined by $y$, and $\Psi(\varphi)$ is well defined. If $\Psi(\varphi)=\Psi(\psi)$ then for every $x\in A$ we have $\varphi(x)=\Psi(\varphi)(f(x))=\Psi(\psi)(f(x))=\psi(x)$. So $\Psi$ is one-to-one and $C^A\preceq C^B$.
:::

::: تمرین #x7-6-19 [محض]
Prove that $\aleph_3^{\aleph_2}=2^{\aleph_2}$.
--- راهنمایی 1
By the book's definition, $\aleph_n$ is the cardinal number of ${\mathcal{P}}$ applied $n$ times to $\mathbb{N}$, so $\aleph_{n+1}=2^{\aleph_n}$.
--- راهنمایی 2
Use the laws of exponents (@x7-6-15). It is enough to show that $\aleph_2\cdot\aleph_2=\aleph_2$, and for this first prove $\aleph_1+\aleph_1=\aleph_1$.
--- پاسخ
By the proof of @st80, $\aleph_n$ is the cardinal number of ${\mathcal{P}}({\mathcal{P}}(\cdots{\mathcal{P}}(\mathbb{N})\cdots))$ ($n$ times), and by the corollary @st85 we have $\aleph_{n+1}=2^{\aleph_n}$.

First, $\aleph_1+\aleph_1=\aleph_1$. By @x7-6-11 the intervals $]0,1[$ and $]1,2[$ are disjoint representatives of $\aleph_1$. Their union is a subset of $\mathbb{R}$, so $\aleph_1+\aleph_1\preceq\aleph_1$. On the other hand $]0,1[$ is a subset of this union, so $\aleph_1\preceq\aleph_1+\aleph_1$. By @st77 equality holds.

Now by the first law of @x7-6-15
$$\aleph_2\cdot\aleph_2=2^{\aleph_1}\cdot2^{\aleph_1}=2^{\aleph_1+\aleph_1}=2^{\aleph_1}=\aleph_2.$$
and by the second law of @x7-6-15
$$\aleph_3^{\aleph_2}=\left(2^{\aleph_2}\right)^{\aleph_2}=2^{\aleph_2\cdot\aleph_2}=2^{\aleph_2}.$$
:::

::: تمرین #x7-6-20 [محض]
Suppose $2\prec\mathfrak{a}\preceq\mathfrak{b}$ and $\mathfrak{b}$ is infinite. Prove that $2^{\mathfrak{b}}=\mathfrak{a}^{\mathfrak{b}}$.
--- راهنمایی 1
Using @x7-6-18, show that $2^{\mathfrak{b}}\preceq\mathfrak{a}^{\mathfrak{b}}\preceq\mathfrak{b}^{\mathfrak{b}}\preceq(2^{\mathfrak{b}})^{\mathfrak{b}}$.
--- راهنمایی 2
For an infinite cardinal number $\mathfrak{b}$ we have $\mathfrak{b}\cdot\mathfrak{b}=\mathfrak{b}$ (this is the statement of @x7-6-24, assuming the axiom of choice).
--- پاسخ
Since $2\prec\mathfrak{a}$, we have $2\preceq\mathfrak{a}$, and by @x7-6-18 we conclude $2^{\mathfrak{b}}\preceq\mathfrak{a}^{\mathfrak{b}}$.

On the other hand $\mathfrak{a}\preceq\mathfrak{b}$, and by Cantor's theorem $\mathfrak{b}\prec2^{\mathfrak{b}}$ (@st78 and @st85). Applying @x7-6-18 twice (with the fixed exponent $\mathfrak{b}$) we get
$$\mathfrak{a}^{\mathfrak{b}}\preceq\mathfrak{b}^{\mathfrak{b}}\preceq(2^{\mathfrak{b}})^{\mathfrak{b}}=2^{\mathfrak{b}\cdot\mathfrak{b}},$$
where the last equality is from @x7-6-15. Assuming the axiom of choice, since $\mathfrak{b}$ is infinite, $\mathfrak{b}\cdot\mathfrak{b}=\mathfrak{b}$ (@x7-6-24). So $\mathfrak{a}^{\mathfrak{b}}\preceq2^{\mathfrak{b}}$.

By @st77 we have $2^{\mathfrak{b}}=\mathfrak{a}^{\mathfrak{b}}$.
:::

::: تمرین #x7-6-21 [محض]
Let $n$ be a natural number. Prove that $\mathbb{Q}^n$ is countable.
--- راهنمایی 1
$\mathbb{Q}^n$ is the finite product of $n$ copies of $\mathbb{Q}$.
--- پاسخ
By @st70 the set $\mathbb{Q}$ is countable. For $n=1$ this is the statement itself. For $n\geq2$, the set $\mathbb{Q}^n=\mathbb{Q}\times\cdots\times\mathbb{Q}$ is a finite product of $n$ countable sets, and by @st71 it is countable.
:::

::: حاشیه-نقل‌قول
One must always generalise.
گوینده: Carl Gustav Jacob Jacobi
سال‌ها: 10 Dec 1804 – 18 Feb 1851
:::

::: تمرین #x7-6-22 [محض]
Prove that the set of all one-to-one correspondences between $\mathbb{Z}$ and $\mathbb{Z}$ is equinumerous with $\mathbb{R}$.
--- راهنمایی 1
The set of one-to-one correspondences of $\mathbb{Z}$ is a subset of $\mathbb{Z}^{\mathbb{Z}}\simeq\mathbb{N}^{\mathbb{N}}$. See the solution of @x7-6-13.
--- راهنمایی 2
For the lower bound, assign to each $S\subseteq\mathbb{N}$ the permutation that, for every $k\in S$, swaps the numbers $2k$ and $2k+1$ and fixes all the others.
--- پاسخ
Let $\mathcal{S}$ be the set of all one-to-one correspondences from $\mathbb{Z}$ onto $\mathbb{Z}$.

The upper bound. $\mathcal{S}\subseteq\mathbb{Z}^{\mathbb{Z}}$. Since $\mathbb{Z}\simeq\mathbb{N}$, by @st84 we have $\mathbb{Z}^{\mathbb{Z}}\simeq\mathbb{N}^{\mathbb{N}}$, and in the solution of @x7-6-13 we saw that $\mathbb{N}^{\mathbb{N}}\preceq{\mathcal{P}}(\mathbb{N})$. So $\mathcal{S}\preceq{\mathcal{P}}(\mathbb{N})$.

The lower bound. For $S\subseteq\mathbb{N}$ we define the function $\sigma_S:\mathbb{Z}\to\mathbb{Z}$ as follows: for $k\in S$ we put $\sigma_S(2k)=2k+1$ and $\sigma_S(2k+1)=2k$, and for all other numbers $\sigma_S(m)=m$. The pairs $\{2k,2k+1\}$ for distinct $k$ are disjoint, so $\sigma_S$ is well defined and $\sigma_S\circ\sigma_S=\iota_{\mathbb{Z}}$. Hence $\sigma_S\in\mathcal{S}$. If $S\neq T$, say $k\in S\setminus T$, then $\sigma_S(2k)=2k+1\neq2k=\sigma_T(2k)$. So $S\mapsto\sigma_S$ is one-to-one and ${\mathcal{P}}(\mathbb{N})\preceq\mathcal{S}$.

By @st77 and @st86 we have $\mathcal{S}\simeq{\mathcal{P}}(\mathbb{N})\simeq\mathbb{R}$.
:::

::: تمرین #x7-6-23 [محض]
Prove that the set of all continuous functions from $[0,1]$ to $\mathbb{R}$ is equinumerous with $\mathbb{R}$.
--- راهنمایی 1
The lower bound comes from the constant functions.
--- راهنمایی 2
A continuous function on $[0,1]$ is completely determined by its values on $\mathbb{Q}\cap[0,1]$. So the cardinal number of the set of continuous functions is at most $\aleph_1^{\aleph_0}$.
--- پاسخ
Let $\mathcal{C}$ be the set of continuous functions from $[0,1]$ to $\mathbb{R}$.

The lower bound. To each $r\in\mathbb{R}$ we assign the constant function $r$, which is continuous. This map is one-to-one, so $\mathbb{R}\preceq\mathcal{C}$.

The upper bound. Put $Q_0=\mathbb{Q}\cap[0,1]$. This set contains $\{\frac1n:n\in\mathbb{N}\}$ and is therefore infinite (@superset), and it is a subset of the countable set $\mathbb{Q}$, so by @x7-6-8 it is countable. The function $R:\mathcal{C}\to\mathbb{R}^{Q_0}$ given by $R(f)=f|_{Q_0}$ is one-to-one. Indeed, suppose $f,g\in\mathcal{C}$ agree on $Q_0$ and let $x\in[0,1]$. The rational numbers $q_n=\frac{\lfloor nx\rfloor}n$ lie in $[0,1]$, and since $|x-q_n|\leq\frac1n$, they tend to $x$. By continuity $f(x)=\lim f(q_n)=\lim g(q_n)=g(x)$. So $f=g$.

Therefore $\mathcal{C}\preceq\mathbb{R}^{Q_0}$, and by @st84 and @x7-6-15
$${\mathrm{Card}(\mathbb{R}^{Q_0})}=\aleph_1^{\aleph_0}=(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0\cdot\aleph_0}=2^{\aleph_0}=\aleph_1,$$
where we used $\aleph_0\cdot\aleph_0=\aleph_0$ and @st86. So $\mathcal{C}\preceq\mathbb{R}$, and by @st77 we have $\mathcal{C}\simeq\mathbb{R}$.
:::

::: تمرین #x7-6-24 [محض]
Prove that the [[axiom of choice]] is equivalent to the statement that for every infinite set $A$ we have ${\mathrm{Card}(A\times A)={\mathrm{Card}(A)}}$.
--- راهنمایی 1
To prove that the axiom of choice implies the statement, apply Zorn's lemma to the pairs $(B,f)$ where $B\subseteq A$ is infinite and $f$ is a one-to-one correspondence between $B\times B$ and $B$. Take a maximal element and show that $A\setminus B$ is smaller than $B$.
--- راهنمایی 2
For the converse, it is enough to prove the well-ordering principle. Take a well-ordered set $W$ such that there is no one-to-one function from $W$ to $A$ (Hartogs' lemma), and apply the hypothesis to $A\cup W$.
--- پاسخ
$i$. The axiom of choice implies the statement. Let $A$ be infinite and let $\mathcal{F}$ be the set of pairs $(B,f)$ where $B\subseteq A$ is infinite and $f$ is a one-to-one correspondence from $B\times B$ onto $B$. We take the order $(B,f)\leq(B',f')$ to mean $B\subseteq B'$ and $f\subseteq f'$. By @infcount there is a countable subset $D\subseteq A$, and by @st71 there is a correspondence $f_D:D\times D\to D$. So $\mathcal{F}$ is non-empty. For a chain $\{(B_\gamma,f_\gamma)\}$ we put $B=\bigcup B_\gamma$ and $f=\bigcup f_\gamma$. If $x,y\in B$ then both lie in a single $B_\gamma$ (since it is a chain), so $f$ is defined on $B\times B$. As in @x7-6-1, one sees that $f$ is a one-to-one function and its range is $\bigcup B_\gamma=B$. So $(B,f)$ is an upper bound of the chain, and by Zorn's lemma (@st62) there is a maximal element $(B,f)$. Put $\kappa={\mathrm{Card}(B)}$. Then $\kappa\cdot\kappa=\kappa$.

First, $\kappa+\kappa=\kappa$ and $\kappa+\kappa+\kappa=\kappa$. Choosing $b_0\neq b_1$ in $B$, the function $(x,i)\mapsto(x,b_i)$ from $B\times\{0,1\}$ to $B\times B$ is one-to-one. So $\kappa\preceq\kappa+\kappa=2\kappa\preceq\kappa\cdot\kappa=\kappa$, and by @st77 we have $\kappa+\kappa=\kappa$, and consequently $\kappa+\kappa+\kappa=\kappa$.

By @x7-6-1, either $\kappa\preceq{\mathrm{Card}(A\setminus B)}$ or ${\mathrm{Card}(A\setminus B)}\preceq\kappa$ (if $A\setminus B=\phi$ the second case is trivial). In the first case there is a subset $C\subseteq A\setminus B$ with ${\mathrm{Card}(C)}=\kappa$. We have
$$(B\cup C)\times(B\cup C)=(B\times B)\cup\big[(B\times C)\cup(C\times B)\cup(C\times C)\big]$$
and the sets inside the brackets are pairwise disjoint and each has cardinal number $\kappa\cdot\kappa=\kappa$. So their union has cardinal number $\kappa+\kappa+\kappa=\kappa$, and there is a one-to-one correspondence $g$ between it and $C$. Then $f\cup g$ is a one-to-one correspondence between $(B\cup C)\times(B\cup C)$ and $B\cup C$, and $(B,f)<(B\cup C,f\cup g)$, which contradicts maximality. So the second case holds and
$${\mathrm{Card}(A)}={\mathrm{Card}(B)}+{\mathrm{Card}(A\setminus B)}\preceq\kappa+\kappa=\kappa={\mathrm{Card}(B)}\preceq{\mathrm{Card}(A)}.$$
By @st77 we have ${\mathrm{Card}(A)}=\kappa$, and hence ${\mathrm{Card}(A\times A)}=\kappa\cdot\kappa=\kappa={\mathrm{Card}(A)}$.

$ii$. The statement implies the axiom of choice. By @st62 it is enough to show that every set $A$ can be well ordered. Finite sets can be well ordered by @nk, so let $A$ be infinite. In this part we use a classical result called Hartogs' lemma, which is proved without the axiom of choice: *for every set $A$ there is a well-ordered set $(W,\leq)$ such that there is no one-to-one function on $W$ into $A$*. (Outline of the proof: take $W$ to be the set of isomorphism classes of well-orderings of subsets of $A$, and order it by “being isomorphic to a proper initial segment”. This set is well ordered, and if it were embedded in $A$ in a one-to-one way, it would be isomorphic to one of its own elements, that is, to a proper initial segment of itself, which is impossible for well-ordered sets.)

Replacing $W$ by $W\times\{*\}$, we assume $A\cap W=\phi$. The set $A\cup W$ is infinite, and by the hypothesis there is a one-to-one correspondence $g:(A\cup W)\times(A\cup W)\to A\cup W$. For a fixed $a\in A$, the function $w\mapsto g(a,w)$ on $W$ is one-to-one. If all its values were in $A$, $W$ would be embedded in $A$ in a one-to-one way, which is impossible. So the set $\{w\in W:g(a,w)\in W\}$ is non-empty, and since $W$ is well ordered, its least element $w_a$ is determined without any choice. The function $F:A\to W$ given by $F(a)=g(a,w_a)$ is one-to-one, because if $a\neq a'$ then $(a,w_a)\neq(a',w_{a'})$ and $g$ is one-to-one.

Now for $a,a'\in A$ we define $a\preceq a'$ whenever $F(a)\leq F(a')$. Since $F$ is one-to-one, this relation is an order that well orders $A$: every non-empty subset $X\subseteq A$ has an element that $F$ maps to the minimum of $F(X)$. So every set can be well ordered, and by @st62 the axiom of choice holds.
:::

::: تمرین #x7-6-25 [محض]
Prove that any two bases of a vector space are equinumerous.
--- راهنمایی 1
If one of the bases is finite, use finite-dimensional linear algebra. Assume both bases $B$ and $C$ are infinite.
--- راهنمایی 2
Each $c\in C$ is a linear combination of finitely many elements of $B$. Show that the union of these finite sets is the whole of $B$, and conclude that ${\mathrm{Card}(B)}\preceq{\mathrm{Card}(C)}\cdot\aleph_0$.
--- پاسخ
Let $B$ and $C$ be two bases of the vector space $V$. For $c\in C$ let $S(c)\subseteq B$ be the finite set of elements of $B$ that appear with a non-zero coefficient in the unique representation of $c$ as a linear combination of elements of $B$.

We claim that $\bigcup_{c\in C}S(c)=B$. If $b\in B$ is in no $S(c)$, then every $c\in C$ is in the subspace spanned by $B\setminus\{b\}$. Since $C$ spans $V$, $b$ is also in the subspace spanned by $B\setminus\{b\}$, which contradicts the linear independence of $B$.

If $C$ is finite, then $B$ is a union of finitely many finite sets and hence finite. In the same way, if $B$ is finite then $C$ is finite. In the case where both are finite, the statement is the well-known theorem of linear algebra that any two bases of a finite-dimensional space have the same number of elements.

Suppose both are infinite. By the axiom of choice, for each $c\in C$ we choose a one-to-one function $e_c:S(c)\to\mathbb{N}$, and for each $b\in B$ an element $c(b)\in C$ with $b\in S(c(b))$. The function $b\mapsto(c(b),e_{c(b)}(b))$ from $B$ to $C\times\mathbb{N}$ is one-to-one: if $b$ and $b'$ have the same image, then $c(b)=c(b')=c$ and $e_c(b)=e_c(b')$, and so $b=b'$. So ${\mathrm{Card}(B)}\preceq{\mathrm{Card}(C)}\cdot\aleph_0$.

Since $C$ is infinite, by @infcount we have $\aleph_0\preceq{\mathrm{Card}(C)}$, and by @x7-6-16 and @x7-6-24
$${\mathrm{Card}(C)}\cdot\aleph_0\preceq{\mathrm{Card}(C)}\cdot{\mathrm{Card}(C)}={\mathrm{Card}(C)}.$$
So ${\mathrm{Card}(B)}\preceq{\mathrm{Card}(C)}$. Symmetrically ${\mathrm{Card}(C)}\preceq{\mathrm{Card}(B)}$, and by @st77 we have $B\simeq C$.
:::

::: تمرین #x7-6-26 [محض]
For a set $A$, let ${\mathcal{P}}_w(A)$ be the set of all finite subsets of $A$. Prove that if $A$ is infinite, then $A$ and ${\mathcal{P}}_w(A)$ are equinumerous. Is there a set for which you can prove this statement without using the axiom of choice?
--- راهنمایی 1
${\mathcal{P}}_w(A)\setminus\{\phi\}$ is the image of an onto function from $\bigcup_{n\in\mathbb{N}}A^n$: $(a_1,\ldots,a_n)\mapsto\{a_1,\ldots,a_n\}$.
--- راهنمایی 2
By @x7-6-24 we have $A^n\simeq A$. For the second part, compare the finite subsets of $\mathbb{N}$ with the binary representation of numbers.
--- پاسخ
Let $A$ be infinite and $\mathfrak{a}={\mathrm{Card}(A)}$.

The lower bound. The function $a\mapsto\{a\}$ from $A$ to ${\mathcal{P}}_w(A)$ is one-to-one, so $A\preceq{\mathcal{P}}_w(A)$.

The upper bound. By @x7-6-24 and induction, $A^n\simeq A$ for every $n\in\mathbb{N}$, because $A^{n+1}\simeq A^n\times A\simeq A\times A\simeq A$. Consider the set $U=\bigcup_{n\in\mathbb{N}}(\{n\}\times A^n)$. By the axiom of choice, for each $n$ we choose a one-to-one correspondence $k_n:A^n\to A$. The function $(n,t)\mapsto(n,k_n(t))$ is a one-to-one correspondence between $U$ and $\mathbb{N}\times A$. Since $\aleph_0\preceq\mathfrak{a}$ (@infcount), by @x7-6-16 and @x7-6-24 we have $\aleph_0\cdot\mathfrak{a}\preceq\mathfrak{a}\cdot\mathfrak{a}=\mathfrak{a}$. So $U\preceq A$.

The function $s:U\to{\mathcal{P}}_w(A)\setminus\{\phi\}$ given by $s(n,(a_1,\ldots,a_n))=\{a_1,\ldots,a_n\}$ is onto, because every non-empty finite subset can be written in the form $\{a_1,\ldots,a_n\}$. By @st75 we have ${\mathcal{P}}_w(A)\setminus\{\phi\}\preceq U\preceq A$. Since $\mathfrak{a}$ is infinite, $\mathfrak{a}+1=\mathfrak{a}$, and so ${\mathcal{P}}_w(A)\preceq A$. By @st77 we have $A\simeq{\mathcal{P}}_w(A)$.

Without the axiom of choice. Yes, for example for $A=\mathbb{N}$ (and hence for every countable set). The function $\varphi:{\mathcal{P}}_w(\mathbb{N})\to\mathbb{N}$ given by
$$\varphi(X)=1+\sum_{k\in X}2^{k-1}$$
is a one-to-one correspondence, because every non-negative integer can be written uniquely as a sum of distinct powers of 2 (its representation in base 2). No arbitrary choice is used in this construction. For an arbitrary countable set $A$, with a fixed correspondence $g:A\to\mathbb{N}$, we use the function $X\mapsto\varphi(g(X))$.
:::

::: حاشیه-آزاد
Do not assume that this question must be hard because it is long. More often than not, shorter questions have longer answers.
:::

::: تمرین #x7-6-27 [محض]
Let $\Gamma$ be a set and let $\{X_\gamma\}_{\gamma\in\Gamma}$ and $\{Y_\gamma\}_{\gamma\in\Gamma}$ be [[family|families]] of sets such that for every $\gamma\in\Gamma$ there is no function from $X_\gamma$ onto $Y_\gamma$. Prove that there is no onto function from $\bigcup_{\gamma\in\Gamma}X_\gamma$ to $\prod_{\gamma\in\Gamma}Y_\gamma$. Deduce that if $\mathfrak{a}$ is a cardinal number and $\{{\mathfrak{c}}_{\mathfrak{b}}\}_{{\mathfrak{b}}\prec{\mathfrak{a}}}$ and $\{{\mathfrak{d}}_{\mathfrak{b}}\}_{{\mathfrak{b}}\prec{\mathfrak{a}}}$ are two families of cardinal numbers such that for every ${\mathfrak{b}}\prec{\mathfrak{a}}$ we have ${\mathfrak{c}}_{\mathfrak{b}}\prec{\mathfrak{d}}_{\mathfrak{b}}$, then
$$\sum_{{\mathfrak{b}}\prec{\mathfrak{a}}}{\mathfrak{c}}_{\mathfrak{b}}\prec\prod_{{\mathfrak{b}}\prec{\mathfrak{a}}}{\mathfrak{d}}_{\mathfrak{b}}.$$
--- راهنمایی 1
Let $F:\bigcup X_\gamma\to\prod Y_\gamma$ be an arbitrary function. For each $\gamma$, the function $x\mapsto F(x)(\gamma)$ from $X_\gamma$ to $Y_\gamma$ is not onto. Choose from each $Y_\gamma$ an element outside its range.
--- راهنمایی 2
For the corollary, take disjoint representatives $C_{\mathfrak{b}}$ and representatives $D_{\mathfrak{b}}$, and show that there is no function from $C_{\mathfrak{b}}$ onto $D_{\mathfrak{b}}$. Then use @x7-6-1 and @st75.
--- پاسخ
Let $F:\bigcup_{\gamma\in\Gamma}X_\gamma\to\prod_{\gamma\in\Gamma}Y_\gamma$ be an arbitrary function. For each $\gamma$, the function $F_\gamma:X_\gamma\to Y_\gamma$ given by $F_\gamma(x)=F(x)(\gamma)$ is not onto by hypothesis, so the set $Y_\gamma\setminus F_\gamma(X_\gamma)$ is non-empty. By the axiom of choice there is an element $y=(y_\gamma)_{\gamma\in\Gamma}$ in $\prod_{\gamma\in\Gamma}(Y_\gamma\setminus F_\gamma(X_\gamma))$, which is an element of $\prod_{\gamma\in\Gamma}Y_\gamma$. If $y=F(x)$ for some $x$ in $X_\delta$, then $y_\delta=F(x)(\delta)=F_\delta(x)\in F_\delta(X_\delta)$, which contradicts the choice of $y_\delta$. So $y$ is not in the range of $F$, and $F$ is not onto.

The corollary. We define the sum and the product of a family of cardinal numbers to be the cardinal number of the union of pairwise disjoint representatives and the cardinal number of the product of representatives, respectively. For each $\mathfrak{b}\prec\mathfrak{a}$ we choose a representative $C_{\mathfrak{b}}$ of $\mathfrak{c}_{\mathfrak{b}}$ and $D_{\mathfrak{b}}$ of $\mathfrak{d}_{\mathfrak{b}}$, and by replacing $C_{\mathfrak{b}}$ with $C_{\mathfrak{b}}\times\{\mathfrak{b}\}$ we assume that the sets $C_{\mathfrak{b}}$ are pairwise disjoint. Put $X=\bigcup C_{\mathfrak{b}}$ and $Y=\prod D_{\mathfrak{b}}$. Then $\sum\mathfrak{c}_{\mathfrak{b}}={\mathrm{Card}(X)}$ and $\prod\mathfrak{d}_{\mathfrak{b}}={\mathrm{Card}(Y)}$.

There is no function from $C_{\mathfrak{b}}$ onto $D_{\mathfrak{b}}$. For if there were, by @st75 we would have $D_{\mathfrak{b}}\preceq C_{\mathfrak{b}}$, and together with $C_{\mathfrak{b}}\preceq D_{\mathfrak{b}}$ and @st77 we would conclude $\mathfrak{c}_{\mathfrak{b}}=\mathfrak{d}_{\mathfrak{b}}$, which contradicts $\mathfrak{c}_{\mathfrak{b}}\prec\mathfrak{d}_{\mathfrak{b}}$. So by the first part, there is no function from $X$ onto $Y$.

Each $D_{\mathfrak{b}}$ is non-empty, because $\mathfrak{d}_{\mathfrak{b}}\succ\mathfrak{c}_{\mathfrak{b}}$ and so $\mathfrak{d}_{\mathfrak{b}}\neq0$. So by the axiom of choice $Y\neq\phi$. If $X=\phi$ then $\sum\mathfrak{c}_{\mathfrak{b}}=0\preceq\prod\mathfrak{d}_{\mathfrak{b}}$. Otherwise, by @x7-6-1 we have $X\preceq Y$ or $Y\preceq X$. If $Y\preceq X$, then by @st75 there would be a function from $X$ onto $Y$, which is impossible. So in either case $X\preceq Y$. Moreover, $X\simeq Y$ does not hold, because a one-to-one correspondence is an onto function. Therefore
$$\sum_{\mathfrak{b}\prec\mathfrak{a}}\mathfrak{c}_{\mathfrak{b}}\prec\prod_{\mathfrak{b}\prec\mathfrak{a}}\mathfrak{d}_{\mathfrak{b}}.$$
:::

# References

## References



⟦bib-1⟧[1]⟦/⟧ Gholamhossein Mosaheb, *Mathematical Analysis, Vol. 1: Theory of Real Numbers* (in Persian), Amirkabir Publications, 10th printing, 1381 SH (2002).

⟦bib-2⟧[2]⟦/⟧ Gholamhossein Mosaheb, *Elementary Theory of Numbers, Vol. 1* (in Persian), 1st printing, Dehkhoda Publications, 1353 SH (1974).

⟦bib-3⟧[3]⟦/⟧ S. Y. T. Lin, Y. F. Lin, *Set Theory with Applications*, Mariner Publishing Company, 1981.

⟦bib-4⟧[4]⟦/⟧ S. Lipschutz, *Schaum's Outline of Theory and Problems of Set Theory and Related Topics*, Second Edition, New York, McGraw Hill, 1998.

⟦bib-5⟧[5]⟦/⟧ L. E. Sigler, *Exercises in Set Theory*, Springer-Verlag, 1976.

⟦bib-6⟧[6]⟦/⟧ A. P. Youschkevitch, *The concept of function up to the middle of the 19th century*, Arch. History Exact Sci. **16** (1) (1976/77), 37-85.

⟦bib-7⟧[7]⟦/⟧ `http://en.wikipedia.org/wiki/Axiom_of_separation`

⟦bib-8⟧[8]⟦/⟧ `http://en.wikipedia.org/wiki/Banach%E2%80%93Tarski_paradox`

⟦bib-9⟧[9]⟦/⟧ `http://en.wikipedia.org/wiki/Barber_paradox`

⟦bib-10⟧[10]⟦/⟧ `http://en.wikipedia.org/wiki/Beppo_Levi`

⟦bib-11⟧[11]⟦/⟧ `http://en.wikipedia.org/wiki/Berry_paradox`

⟦bib-12⟧[12]⟦/⟧ `http://en.wikipedia.org/wiki/Bronis%C5%82aw_Knaster`

⟦bib-13⟧[13]⟦/⟧ `http://en.wikipedia.org/wiki/Bulls_and_cows`

⟦bib-14⟧[14]⟦/⟧ `http://en.wikipedia.org/wiki/Cantor%E2%80%93Bernstein%E2%80%93Schroeder_theorem`

⟦bib-15⟧[15]⟦/⟧ `http://en.wikipedia.org/wiki/Exception_paradox`

⟦bib-16⟧[16]⟦/⟧ `http://en.wikipedia.org/wiki/Fallacy_of_composition`

⟦bib-17⟧[17]⟦/⟧ `http://en.wikipedia.org/wiki/Grelling-Nelson_paradox`

⟦bib-18⟧[18]⟦/⟧ `http://en.wikipedia.org/wiki/Hilbert's_paradox_of_the_Grand_Hotel`

⟦bib-19⟧[19]⟦/⟧ `http://en.wikipedia.org/wiki/List_of_paradoxes`

⟦bib-20⟧[20]⟦/⟧ `http://en.wikipedia.org/wiki/Mathematical_joke`

⟦bib-21⟧[21]⟦/⟧ `http://en.wikipedia.org/wiki/Pi`

⟦bib-22⟧[22]⟦/⟧ `http://en.wikipedia.org/wiki/Prisoners_and_hats_puzzle`

⟦bib-23⟧[23]⟦/⟧ `http://en.wikipedia.org/wiki/Quine%27s_paradox`

⟦bib-24⟧[24]⟦/⟧ `http://en.wikipedia.org/wiki/Raven_paradox`

⟦bib-25⟧[25]⟦/⟧ `http://en.wikipedia.org/wiki/Russell%27s_paradox`

⟦bib-26⟧[26]⟦/⟧ `http://en.wikipedia.org/wiki/The_hardest_logic_puzzle_ever`

⟦bib-27⟧[27]⟦/⟧ `http://en.wikipedia.org/wiki/Wason_selection_task`

⟦bib-28⟧[28]⟦/⟧ `http://nobelprize.org/nobel_prizes/physics/laureates/1957/yang-bio.html`

⟦bib-29⟧[29]⟦/⟧ `http://thinkexist.com/quotations/logic`

⟦bib-30⟧[30]⟦/⟧ `http://www.brainyquote.com/quotes/quotes/a/alberteins121643.html`

⟦bib-31⟧[31]⟦/⟧ `http://www.brainyquote.com/quotes/quotes/g/ghhardy172220.html`

⟦bib-32⟧[32]⟦/⟧ `http://www.expandyourmind.com/logicproblems/logic_problems.shtml`

⟦bib-33⟧[33]⟦/⟧ `http://www.folj.com/puzzles`

⟦bib-34⟧[34]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Aristotle/`

⟦bib-35⟧[35]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Banach/`

⟦bib-36⟧[36]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Bernstein_Felix/`

⟦bib-37⟧[37]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Bombelli/`

⟦bib-38⟧[38]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/`

⟦bib-39⟧[39]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/`

⟦bib-40⟧[40]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/DAlembert/`

⟦bib-41⟧[41]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/`

⟦bib-42⟧[42]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/`

⟦bib-43⟧[43]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Descartes/`

⟦bib-44⟧[44]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Dirac/`

⟦bib-45⟧[45]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Dirichlet/`

⟦bib-46⟧[46]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Einstein/`

⟦bib-47⟧[47]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Euler/`

⟦bib-48⟧[48]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/`

⟦bib-49⟧[49]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Hardy/`

⟦bib-50⟧[50]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Hausdorff/`

⟦bib-51⟧[51]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Hilbert/`

⟦bib-52⟧[52]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Jacobi/`

⟦bib-53⟧[53]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Kronecker/`

⟦bib-54⟧[54]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Lambert/`

⟦bib-55⟧[55]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Landau/`

⟦bib-56⟧[56]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Lehmer_Derrick/`

⟦bib-57⟧[57]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/`

⟦bib-58⟧[58]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/`

⟦bib-59⟧[59]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Peano/`

⟦bib-60⟧[60]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Pythagoras/`

⟦bib-61⟧[61]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Rota/`

⟦bib-62⟧[62]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Schroder/`

⟦bib-63⟧[63]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Smith/`

⟦bib-64⟧[64]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Tarski/`

⟦bib-65⟧[65]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Thom/`

⟦bib-66⟧[66]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Turan/`

⟦bib-67⟧[67]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Viete/`

⟦bib-68⟧[68]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Wittgenstein/`

⟦bib-69⟧[69]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Zermelo/`

⟦bib-70⟧[70]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Zorn/`

⟦bib-71⟧[71]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Chronology/22/`

⟦bib-72⟧[72]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Chronology/`

⟦bib-73⟧[73]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/`

⟦bib-74⟧[74]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/HistTopics/Real_numbers_1/`

⟦bib-75⟧[75]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Aristotle/quotations/`

⟦bib-76⟧[76]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Banach/quotations/`

⟦bib-77⟧[77]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/DAlembert/quotations/`

⟦bib-78⟧[78]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/quotations/`

⟦bib-79⟧[79]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Descartes/quotations/`

⟦bib-80⟧[80]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Dirac/quotations/`

⟦bib-81⟧[81]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Euler/quotations/`

⟦bib-82⟧[82]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/quotations/`

⟦bib-83⟧[83]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Halmos/quotations/`

⟦bib-84⟧[84]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Hilbert/quotations/`

⟦bib-85⟧[85]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Jacobi/quotations/`

⟦bib-86⟧[86]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Kronecker/quotations/`

⟦bib-87⟧[87]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Landau/quotations/`

⟦bib-88⟧[88]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Lehmer_Derrick/quotations/`

⟦bib-89⟧[89]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/quotations/`

⟦bib-90⟧[90]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/quotations/`

⟦bib-91⟧[91]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Peano/quotations/`

⟦bib-92⟧[92]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Pythagoras/quotations/`

⟦bib-93⟧[93]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Rota/quotations/`

⟦bib-94⟧[94]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Smith/quotations/`

⟦bib-95⟧[95]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Thom/quotations/`

⟦bib-96⟧[96]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Wittgenstein/quotations/`

⟦bib-97⟧[97]⟦/⟧ `https://mathshistory.st-andrews.ac.uk/Biographies/Zermelo/quotations/`

⟦bib-98⟧[98]⟦/⟧ `http://www.johnpratt.com/items/puzzles/logic_puzzles.html`

⟦bib-99⟧[99]⟦/⟧ `http://www.juliantrubin.com/mathjokes.html`

⟦bib-100⟧[100]⟦/⟧ `http://www.math.bilgi.edu.tr/courses/math111/Set%20Theory%20Questions/set_theory_questions.html`

⟦bib-101⟧[101]⟦/⟧ `http://www.ucl.ac.uk/~ucahcjm/ast.html`

⟦bib-102⟧[102]⟦/⟧ `http://www.xs4all.nl/~jcdverha/scijokes/1_5.html`

⟦bib-103⟧[103]⟦/⟧ `http://people.cs.uchicago.edu/~laci/reu03/n2.7.pdf`

# List of Symbols

## List of Symbols

Each symbol of the book is listed with the section where it is first introduced. Click the section number to go to that place in the text.

| Symbol | Section |
|---|---|
| $\clubsuit,\spadesuit,\blacksquare,\square$ | [Preface](#sym-1) |
| $p,q,r$ | [1.2](#sym-2) |
| $v(p)$ | [1.2](#sym-3) |
| $P,Q,R$ | [1.2](#sym-4) |
| $p(x),p(x,y)$ | [1.2](#sym-5) |
| $F,G$ | [1.2](#sym-6) |
| $\forall,\exists$ | [1.2](#sym-7) |
| $\sim,\neg$ | [1.3](#sym-8) |
| $\wedge,\&$ | [1.3](#sym-9) |
| $\vee$ | [1.3](#sym-10) |
| $\underline{\vee}$ | [1.3](#sym-11) |
| $\Rightarrow$ | [1.3](#sym-12) |
| $\Leftrightarrow$ | [1.3](#sym-13) |
| $\equiv,\not\equiv$ | [1.4](#sym-14) |
| $\vdash$ | [1.4](#sym-15) |
| $\therefore$ | [1.4](#sym-16) |
| $\in,\notin$ | [2.2](#sym-17) |
| $\{\,\}$ | [2.2](#sym-18) |
| $\mathcal{A}$ | [2.2](#sym-19) |
| $\mathcal{V}$ | [2.2](#sym-20) |
| $\phi$ | [2.2](#sym-21) |
| $\subseteq,\supseteq$ | [2.2](#sym-22) |
| $\subset$ | [2.2](#sym-23) |
| $\underset{\neq}{\subset}$ | [2.2](#sym-24) |
| $\mathcal{P}(A),2^A$ | [2.2](#sym-25) |
| $\cup$ | [2.3](#sym-26) |
| $\cap$ | [2.3](#sym-27) |
| $\setminus$ | [2.3](#sym-28) |
| $A^c$ | [2.3](#sym-29) |
| $\Delta$ | [2.4](#sym-30) |
| $0$ | [3.2](#sym-31) |
| $n^+$ | [3.2](#sym-32) |
| $\mathbb{W}$ | [3.2](#sym-33) |
| $\mathbb{N}$ | [3.2](#sym-34) |
| $(a,b)$ | [4.2](#sym-35) |
| $A\times B$ | [4.2](#sym-36) |
| $aRb,\ a\not R b$ | [4.2](#sym-37) |
| $\mathcal{D}(R),\mathcal{R}(R)$ | [4.2](#sym-38) |
| $\to,\twoheadrightarrow,\rightarrowtail,\twoheadrightarrow\mathrel{\mkern-18mu}\rightarrowtail$ | [4.2](#sym-39) |
| $id_A,\iota_A$ | [4.2](#sym-40) |
| $\equiv,\simeq$ | [4.2](#sym-41) |
| $\preceq,\prec$ | [4.2](#sym-42) |
| $R\vert_C$ | [4.2](#sym-43) |
| $R^\nu$ | [4.2](#sym-44) |
| $S\circ R$ | [4.2](#sym-45) |
| $y=f(x)$ | [4.3](#sym-46) |
| $f^{-1}$ | [4.3](#sym-47) |
| $f(Z)$ | [4.3](#sym-48) |
| $f^{-1}(W)$ | [4.3](#sym-49) |
| $\{f_\gamma\}_{\gamma\in\Gamma}$ | [4.4](#sym-50) |
| $\bigcup_{\gamma\in\Gamma}A_\gamma,\bigcap_{\gamma\in\Gamma}A_\gamma$ | [4.4](#sym-51) |
| $[a]_\simeq$ | [4.5](#sym-52) |
| $A/\simeq,\ {A\over\simeq}$ | [4.5](#sym-53) |
| $\mathcal{M}$ | [4.5](#sym-54) |
| $\dagger,\ddagger$ | [4.5](#sym-55) |
| $\mathfrak{R},\mathfrak{M}$ | [4.5](#sym-56) |
| $[a_{ij}]_{n\times m}$ | [4.5](#sym-57) |
| $\oplus,\odot$ | [4.5](#sym-58) |
| $\min,\max$ | [4.6](#sym-59) |
| $\inf,\sup$ | [4.6](#sym-60) |
| $\mathrm{glb},\mathrm{lub}$ | [4.6](#sym-61) |
| $\{x_\gamma\}_{\gamma\in\Gamma}$ | [4.6](#sym-62) |
| $\mathbb{Z}$ | [5.2](#sym-63) |
| $\hookrightarrow$ | [5.2](#sym-64) |
| $\mathbb{Q}$ | [5.3](#sym-65) |
| $\mathbb{R}$ | [5.4](#sym-66) |
| $\mathbb{C}$ | [5.5](#sym-67) |
| $\mathrm{i}$ | [5.5](#sym-68) |
| $\prod_{\gamma\in\Gamma}X_\gamma$ | [6.2](#sym-69) |
| $\simeq$ | [7.2](#sym-70) |
| $\mathrm{Card}(A)$ | [7.2](#sym-71) |
| $\mathfrak{a},\mathfrak{b},\mathfrak{c}$ | [7.2](#sym-72) |
| $\mathfrak{A},\mathfrak{B},\mathfrak{C}$ | [7.2](#sym-73) |
| $\mathbb{N}_n$ | [7.2](#sym-74) |
| $\aleph_0$ | [7.3](#sym-75) |
| $]a,b[$ | [7.3](#sym-76) |
| $[a,b]$ | [7.3](#sym-77) |
| $\zeta$ | [7.3](#sym-78) |
| $c,\aleph_1$ | [7.3](#sym-79) |
| $\mathcal{U}$ | [7.4](#sym-80) |
| $\aleph_n$ | [7.4](#sym-81) |
| $A^B$ | [7.5](#sym-82) |
| $\mathfrak{a}^\mathfrak{b}$ | [7.5](#sym-83) |

# Index

## Index

Each entry links to the place in the text where the term is introduced or used. The numbers are section numbers.


### A

- **addition**: [3.2](#ix-112)
- **addition** · of arithmetic numbers: [3.2](#ix-113)
- **addition** · of cardinal numbers: [7.5](#ix-320)
- **addition** · of complex numbers: [5.5](#ix-284)
- **addition** · of integers: [5.2](#ix-257)
- **addition** · of rational numbers: [5.3](#ix-266)
- **addition** · of real numbers: [5.4](#ix-279)
- **antecedent**: [1.3](#ix-37)
- **antisymmetric**: [4.2](#ix-157)
- **argument**: [1.4](#ix-48)
- **asymmetric**: [4.2](#ix-155)
- **axiom**: [2.2](#ix-86)
- **axiom** · of choice: [6.1](#ix-290)
- **axiom** · of completeness: [5.4](#ix-327)
- **axiom** · of extension: [2.2](#ix-88)
- **axiom** · of infinity: [3.2](#ix-107)
- **axiom** · of pairing: [2.3](#ix-96)
- **axiom** · of power sets: [2.2](#ix-93)
- **axiom** · of separation: [2.2](#ix-95)
- **axiom** · of specification: [2.2](#ix-94)
- **axiom** · of union: [2.3](#ix-97)

### B

- **Banach–Knaster–Tarski theorem**: [4.6](#ix-253)
- **Banach–Knaster–Tarski theorem** · generalisation: [4.6](#ix-254)
- **biconditional**: [1.3](#ix-43)
- **bound** · greatest lower: [4.6](#ix-232)
- **bound** · least upper: [4.6](#ix-234)
- **bound** · lower: [4.6](#ix-222)
- **bound** · upper: [4.6](#ix-224)
- **bounded** · above: [4.6](#ix-225)
- **bounded** · below: [4.6](#ix-223)
- **box principle**: [7.2](#ix-307)
- **Bulls and Cows**: [1.7](#ix-81)

### C

- **Cantor**: [2.1](#ix-82)
- **Cantor's theorem**: [7.4](#ix-317)
- **Cantor–Schröder–Bernstein theorem**: [7.4](#ix-316)
- **cardinal number**: [7.2](#ix-306)
- **Cartesian product**: [4.2](#ix-128)
- **Cartesian product** · of a family: [6.2](#ix-293)
- **category theory**: [4.6](#ix-245)
- **chain**: [4.2](#ix-161)
- **characterisation**: [4.3](#ix-195)
- **choice function**: [6.2](#ix-292)
- **collection**: [4.4](#ix-199)
- **comparable**: [3.2](#ix-117)
- **complement**: [2.3](#ix-102)
- **complete ordered set**: [4.6](#ix-237)
- **composition**: [4.2](#ix-185)
- **condition** · necessary: [1.3](#ix-41)
- **condition** · necessary and sufficient: [1.3](#ix-45)
- **condition** · sufficient: [1.3](#ix-38)
- **conditional**: [1.3](#ix-35)
- **conjunction**: [1.3](#ix-28)
- **connected**: [4.2](#ix-159)
- **connective**: [1.3](#ix-24)
- **connective** · biconditional: [1.3](#ix-44)
- **connective** · conditional: [1.3](#ix-36)
- **connective** · conjunction: [1.3](#ix-29)
- **connective** · disjunction: [1.3](#ix-32)
- **connective** · exclusive disjunction: [1.3](#ix-34)
- **connective** · negation: [1.3](#ix-26)
- **consequent**: [1.3](#ix-40)
- **continuum hypothesis**: [7.4](#ix-318)
- **continuum hypothesis** · generalised: [7.4](#ix-319)
- **contrapositive**: [1.3](#ix-47)
- **convergence**: [4.6](#ix-243)
- **converse**: [1.3](#ix-46), [4.2](#ix-183)
- **coordinate** · first: [4.2](#ix-126)
- **coordinate** · second: [4.2](#ix-127)
- **corollary**: [1.4](#ix-55)
- **countable**: [7.3](#ix-309)
- **counter-example**: [1.2](#ix-11)
- **cut**: [5.4](#ix-273)
- **cut** · lower set: [5.4](#ix-274)
- **cut** · upper set: [5.4](#ix-275)

### D

- **difference**: [2.3](#ix-101)
- **difference** · symmetric: [2.4](#ix-103)
- **direct limit**: [4.6](#ix-244)
- **directed**: [4.6](#ix-241)
- **directed** · downward: [4.6](#ix-239)
- **directed** · upward: [4.6](#ix-240)
- **disjoint sets**: [4.5](#ix-326)
- **disjunction** · exclusive: [1.3](#ix-33)
- **disjunction** · inclusive: [1.3](#ix-31)
- **disjunction** · logical: [1.3](#ix-30)
- **divisibility**: [4.6](#ix-226)
- **domain**: [4.2](#ix-131)

### E

- **element**: [2.2](#ix-85)
- **embedding**: [5.2](#ix-260)
- **empty set**: [2.2](#ix-87)
- **entry**: [4.5](#ix-211)
- **equinumerous**: [7.2](#ix-302)
- **equipotent**: [7.2](#ix-303)
- **equivalence**: [4.2](#ix-166)
- **equivalence class**: [4.5](#ix-203)
- **equivalence class** · representative: [4.5](#ix-206)
- **equivalent**: [1.4](#ix-52)
- **Euclidean plane**: [5.5](#ix-282)
- **exponentiation** · of cardinal numbers: [7.5](#ix-322)
- **extension**: [4.2](#ix-181)

### F

- **false**: [1.2](#ix-4)
- **family**: [4.4](#ix-198)
- **father of an element**: [6.4](#ix-300)
- **field**: [5.3](#ix-269)
- **field** · ordered: [5.3](#ix-271)
- **finite**: [7.2](#ix-305)
- **fixed point**: [4.6](#ix-252)
- **formula**: [1.4](#ix-49)
- **formula** · well-structured: [1.4](#ix-50)
- **fraction** · denominator: [5.3](#ix-265)
- **fraction** · numerator: [5.3](#ix-264)
- **function**: [4.3](#ix-187)
- **function** · characteristic: [7.5](#ix-323)
- **function** · choice: [6.2](#ix-291)
- **function** · embedding: [5.2](#ix-261)

### G

- **game** · Bulls and Cows: [1.7](#ix-80)
- **greater than**: [3.2](#ix-120)
- **greater than or equal to**: [3.2](#ix-121)
- **greatest common divisor**: [4.6](#ix-235)
- **greatest element**: [4.6](#ix-229)

### H

- **Hausdorff maximal principle**: [6.3](#ix-296)
- **hereditary set**: [3.2](#ix-108)
- **Hilbert**: [2.1](#ix-324)
- **hypothesis**: [1.3](#ix-39)

### I

- **identity relation**: [4.2](#ix-137)
- **image**: [4.3](#ix-196)
- **imaginary unit**: [5.5](#ix-287)
- **increasing**: [4.6](#ix-250)
- **index**: [4.4](#ix-200)
- **induced**: [4.2](#ix-178)
- **inference**: [1.4](#ix-76)
- **infimum**: [4.6](#ix-231)
- **infinite**: [7.2](#ix-304)
- **initial set**: [4.2](#ix-133)
- **instance**: [1.2](#ix-17)
- **integers**: [5.2](#ix-256)
- **integral domain**: [5.2](#ix-262)
- **intersection**: [2.3](#ix-99), [2.3](#ix-100)
- **interval** · closed: [7.3](#ix-329)
- **interval** · open: [7.3](#ix-328)
- **into**: [4.2](#ix-135)
- **inverse**: [4.3](#ix-191)
- **inverse** · multiplicative: [5.3](#ix-270)
- **inverse image**: [4.3](#ix-197)
- **invertible**: [4.3](#ix-189), [4.3](#ix-190)
- **invertible** · left: [4.3](#ix-194)
- **invertible** · right: [4.3](#ix-193)
- **irreflexive**: [4.2](#ix-145), [4.2](#ix-147), [4.2](#ix-149)

### J

- **judgment**: [1.3](#ix-42)

### L

- **lattice**: [4.6](#ix-238)
- **law of the excluded middle**: [1.4](#ix-77)
- **least common multiple**: [4.6](#ix-236)
- **least element**: [3.2](#ix-122), [4.6](#ix-227)
- **lemma**: [1.4](#ix-54)
- **less than**: [3.2](#ix-118)
- **less than** · for cardinal numbers: [7.4](#ix-315)
- **less than** · for integers: [5.2](#ix-259)
- **less than** · for rational numbers: [5.3](#ix-268)
- **less than or equal to**: [3.2](#ix-119)
- **logical product**: [4.5](#ix-218)
- **logical sum**: [4.5](#ix-217)

### M

- **matrix**: [4.5](#ix-209)
- **matrix** · binary: [4.5](#ix-213)
- **matrix** · entry: [4.5](#ix-210)
- **matrix** · less than or equal to: [4.5](#ix-221)
- **matrix** · product: [4.5](#ix-216)
- **matrix** · product · logical: [4.5](#ix-220)
- **matrix** · sum: [4.5](#ix-215)
- **matrix** · sum · logical: [4.5](#ix-219)
- **matrix** · zero-one: [4.5](#ix-212)
- **maximal**: [4.6](#ix-248), [4.6](#ix-249)
- **maximum**: [4.6](#ix-230)
- **member**: [2.2](#ix-84)
- **minimal**: [4.6](#ix-246), [4.6](#ix-247)
- **minimum**: [3.2](#ix-123), [4.6](#ix-228)
- **multiplication**: [3.2](#ix-115)
- **multiplication** · of cardinal numbers: [7.5](#ix-321)
- **multiplication** · of complex numbers: [5.5](#ix-285)
- **multiplication** · of integers: [5.2](#ix-258)
- **multiplication** · of rational numbers: [5.3](#ix-267)
- **multiplication** · of real numbers: [5.4](#ix-280), [5.4](#ix-281)

### N

- **negation**: [1.3](#ix-25)
- **net**: [4.6](#ix-242)
- **non-theorem**: [4.2](#ix-176)
- **numbers** · arithmetic: [3.2](#ix-109)
- **numbers** · complex: [5.5](#ix-286)
- **numbers** · complex · imaginary part: [5.5](#ix-289)
- **numbers** · complex · real part: [5.5](#ix-288)
- **numbers** · irrational: [7.3](#ix-311)
- **numbers** · natural: [3.2](#ix-110)
- **numbers** · negative: [5.4](#ix-278)
- **numbers** · positive: [5.4](#ix-277)
- **numbers** · rational: [5.3](#ix-263)
- **numbers** · real: [5.4](#ix-276)

### O

- **one-to-one**: [4.3](#ix-188)
- **one-to-one correspondence**: [4.3](#ix-192)
- **onto**: [4.2](#ix-136)
- **order-preserving**: [4.6](#ix-251)
- **ordered field**: [5.3](#ix-272)
- **ordered pair**: [4.2](#ix-125)

### P

- **partial order**: [4.2](#ix-168)
- **particular noun**: [1.2](#ix-14)
- **partition**: [4.5](#ix-208)
- **pigeonhole principle**: [7.2](#ix-308)
- **point**: [5.5](#ix-283)
- **power of the continuum**: [7.3](#ix-312)
- **predecessor**: [3.2](#ix-106)
- **principle of mathematical induction**: [3.2](#ix-111)
- **product**: [3.2](#ix-116)
- **proof**: [1.4](#ix-57)
- **property**: [1.2](#ix-19)
- **proposition**: [1.2](#ix-1)
- **proposition** · compound: [1.2](#ix-6)
- **proposition** · particular: [1.2](#ix-8)
- **proposition** · simple: [1.2](#ix-5)
- **proposition** · universal: [1.2](#ix-7)
- **propositional predicate**: [1.2](#ix-15), [1.2](#ix-16)
- **pseudo-noun**: [1.2](#ix-18)

### Q

- **quantification rules**: [1.5](#ix-78)
- **quantifier** · existential: [1.2](#ix-10), [1.2](#ix-23)
- **quantifier** · universal: [1.2](#ix-9), [1.2](#ix-22)

### R

- **range**: [4.2](#ix-132)
- **reflexive**: [4.2](#ix-139), [4.2](#ix-141), [4.2](#ix-143)
- **relation**: [4.2](#ix-129), [4.2](#ix-130)
- **relation** · antisymmetric: [4.2](#ix-158)
- **relation** · asymmetric: [4.2](#ix-156)
- **relation** · composition: [4.2](#ix-186)
- **relation** · connected: [4.2](#ix-160)
- **relation** · converse: [4.2](#ix-184)
- **relation** · equivalence: [4.2](#ix-167)
- **relation** · equivalence · class: [4.5](#ix-204)
- **relation** · equivalence · generated by a relation: [4.7](#ix-255)
- **relation** · extension: [4.2](#ix-182)
- **relation** · identity: [4.2](#ix-138)
- **relation** · induced: [4.2](#ix-177)
- **relation** · irreflexive: [4.2](#ix-146), [4.2](#ix-148), [4.2](#ix-150)
- **relation** · order: [4.2](#ix-174)
- **relation** · partial order: [4.2](#ix-169)
- **relation** · reflexive: [4.2](#ix-140), [4.2](#ix-142), [4.2](#ix-144)
- **relation** · restriction: [4.2](#ix-180)
- **relation** · satisfying strong trichotomy: [4.2](#ix-165)
- **relation** · satisfying weak trichotomy: [4.2](#ix-163)
- **relation** · strict order: [4.2](#ix-171)
- **relation** · symmetric: [4.2](#ix-154)
- **relation** · total order: [4.2](#ix-173)
- **relation** · transitive: [4.2](#ix-152)
- **representative**: [4.5](#ix-205)
- **restriction**: [4.2](#ix-179)
- **rule** · absorption: [1.4](#ix-74)
- **rule** · addition: [1.4](#ix-63)
- **rule** · associativity: [1.4](#ix-66)
- **rule** · commutativity: [1.4](#ix-59)
- **rule** · constructive dilemma: [1.4](#ix-69)
- **rule** · contraposition: [1.4](#ix-61)
- **rule** · De Morgan's laws: [1.4](#ix-65)
- **rule** · destructive dilemma: [1.4](#ix-70)
- **rule** · disjunctive syllogism: [1.4](#ix-64)
- **rule** · distributivity: [1.4](#ix-67)
- **rule** · double negation: [1.4](#ix-58)
- **rule** · ex falso quodlibet: [1.4](#ix-75)
- **rule** · idempotency: [1.4](#ix-60)
- **rule** · logical implication: [1.4](#ix-68)
- **rule** · modus ponens: [1.4](#ix-71)
- **rule** · modus tollens: [1.4](#ix-72)
- **rule** · of inference: [1.4](#ix-56)
- **rule** · quantification: [1.5](#ix-79)
- **rule** · reductio ad absurdum: [1.4](#ix-73)
- **rule** · simplification: [1.4](#ix-62)

### S

- **sequence**: [4.4](#ix-202)
- **set**: [2.2](#ix-83)
- **set** · distinct: [4.5](#ix-325)
- **set** · index: [4.4](#ix-201)
- **set** · ordered: [4.2](#ix-175)
- **set** · power: [2.2](#ix-92)
- **set** · quotient: [4.5](#ix-207)
- **son of an element**: [6.4](#ix-301)
- **square matrix**: [4.5](#ix-214)
- **strict order**: [4.2](#ix-170)
- **stronger**: [7.4](#ix-314)
- **subset**: [2.2](#ix-89)
- **subset** · proper: [2.2](#ix-91)
- **successor**: [3.2](#ix-105)
- **sum**: [3.2](#ix-114)
- **superset**: [2.2](#ix-90)
- **supremum**: [4.6](#ix-233)
- **symmetric**: [4.2](#ix-153)

### T

- **tautology**: [1.4](#ix-51)
- **terminal set**: [4.2](#ix-134)
- **theorem**: [1.4](#ix-53)
- **total order**: [4.2](#ix-172)
- **transitive**: [4.2](#ix-151)
- **trichotomy** · strong: [4.2](#ix-164)
- **trichotomy** · weak: [4.2](#ix-162)
- **true**: [1.2](#ix-3)
- **truth table**: [1.3](#ix-27)
- **truth value**: [1.2](#ix-2)

### U

- **uncountable**: [7.3](#ix-310)
- **union**: [2.3](#ix-98)
- **universe of discourse**: [1.2](#ix-12)

### V

- **variable**: [1.2](#ix-13)
- **variable** · bound: [1.2](#ix-21)
- **variable** · free: [1.2](#ix-20)

### W

- **weaker**: [7.4](#ix-313)
- **well-ordered**: [6.3](#ix-297)
- **well-ordering principle**: [3.2](#ix-124), [6.3](#ix-298)

### Z

- **Zermelo's postulate**: [6.3](#ix-294), [6.3](#ix-295)
- **zero**: [3.2](#ix-104)
- **Zorn's lemma**: [6.3](#ix-299)

# واژه‌نامه

- **proposition**: A proposition is a declarative sentence that is either true or false, but not both, even if we do not know which. — https://en.wikipedia.org/wiki/Proposition
- **truth value**: Whether a proposition is true or false is called its truth value. We write 1 for the truth value of a true proposition and 0 for that of a false one. — https://en.wikipedia.org/wiki/Truth_value
- **universal quantifier**: The phrase "for every" is called the universal quantifier and is denoted by the symbol ∀. — https://en.wikipedia.org/wiki/Universal_quantification
- **existential quantifier**: The phrase "there exists" is called the existential quantifier and is denoted by the symbol ∃. — https://en.wikipedia.org/wiki/Existential_quantification
- **connective**: A connective is a word or words that turn one or two simple or compound propositions into a new proposition. "Not", "and", "or" and "if ... then" are examples. — https://en.wikipedia.org/wiki/Logical_connective
- **negation**: The negation of a proposition p is the proposition that is true exactly when p is false. Its truth value is 1 minus the truth value of p. — https://en.wikipedia.org/wiki/Negation
- **truth table**: The truth table of finitely many propositions is a table that shows all possible combinations of their truth values. — https://en.wikipedia.org/wiki/Truth_table
- **conjunction**: The conjunction of two propositions p and q is the proposition "p and q". It is true only when both propositions are true. — https://en.wikipedia.org/wiki/Logical_conjunction
- **logical disjunction**: The logical (inclusive) disjunction of two propositions p and q is the proposition "p or q". It is true when at least one of the two propositions is true. — https://en.wikipedia.org/wiki/Logical_disjunction
- **conditional**: The conditional of two propositions p and q is the proposition "if p then q". It is false only when p is true and q is false. — https://en.wikipedia.org/wiki/Material_conditional
- **contrapositive**: The contrapositive of the conditional "if p then q" is the conditional "if not q then not p". The two are equivalent. — https://en.wikipedia.org/wiki/Contraposition
- **tautology**: A formula is called a tautology if its truth value is 1 for every possible assignment of values to its variables. In other words, a tautology is always true. — https://en.wikipedia.org/wiki/Tautology_(logic)
- **rules of inference**: The rules of inference are well-known tautologies that are used in arguments for theorems. They let us pass from the propositions we already have to new ones. — https://en.wikipedia.org/wiki/Rule_of_inference
- **reductio ad absurdum**: In a reductio ad absurdum, to prove "if P then Q" we assume P and the negation of Q and arrive at a contradiction. The rule rests on the equivalence of these two conditionals. — https://en.wikipedia.org/wiki/Reductio_ad_absurdum
- **set**: Any well-defined collection of distinct objects is called a set. Each of these objects is called a member or element of the set. — https://en.wikipedia.org/wiki/Set_(mathematics)
- **empty set**: The empty set is the set that has no members. It is denoted by φ and, by the axiom of extension, it is unique. — https://en.wikipedia.org/wiki/Empty_set
- **axiom of extension**: By the axiom of extension, two sets A and B are equal if and only if every member of A is a member of B and every member of B is a member of A. — https://en.wikipedia.org/wiki/Axiom_of_extensionality
- **subset**: A set A is a subset of a set B if every member of A is also a member of B. B is then called a superset of A. — https://en.wikipedia.org/wiki/Subset
- **power set**: The power set of a set is the set of all its subsets. — https://en.wikipedia.org/wiki/Power_set
- **axiom of specification**: By the axiom of specification, for every set A and every property F there is a set whose members are exactly those elements of A that have the property F. — https://en.wikipedia.org/wiki/Axiom_schema_of_specification
- **union**: The union of a set of sets is the set of all objects that belong to at least one of those sets. — https://en.wikipedia.org/wiki/Union_(set_theory)
- **intersection**: The intersection of a set of sets is the set of all objects that belong to every one of those sets. — https://en.wikipedia.org/wiki/Intersection_(set_theory)
- **complement**: The complement of a set B is the set of all objects of the universe under discussion that are not members of B. — https://en.wikipedia.org/wiki/Complement_(set_theory)
- **immediate successor**: The (immediate) successor of a number n is the set obtained by adding n itself to the members of n, that is, the union of n and the singleton {n}. n is then called the immediate predecessor of its successor. — https://en.wikipedia.org/wiki/Successor_function
- **axiom of infinity**: By the axiom of infinity, there is a set that contains 0 and contains the successor of each of its members. — https://en.wikipedia.org/wiki/Axiom_of_infinity
- **Peano axioms**: The Peano axioms are these statements about the whole numbers: 0 is a whole number, the successor of a whole number is a whole number, every hereditary set of whole numbers contains them all, 0 is the successor of no number, and two numbers with the same successor are equal. In this book they are proved from the axiom of infinity. — https://en.wikipedia.org/wiki/Peano_axioms
- **principle of mathematical induction**: By the principle of mathematical induction, if a set of whole numbers contains 0 and, together with each number, also contains its successor, then it contains all whole numbers. — https://en.wikipedia.org/wiki/Mathematical_induction
- **natural numbers**: The whole numbers form the intersection of all hereditary sets, and removing 0 from them gives the set of natural numbers. So in this book the natural numbers start at 1. — https://en.wikipedia.org/wiki/Natural_number
- **ordered pair**: The ordered pair of a and b, written (a,b), is the set {{a},{a,b}}. a is called its first coordinate and b its second coordinate. — https://en.wikipedia.org/wiki/Ordered_pair
- **Cartesian product**: The Cartesian product of two sets A and B is the set of all ordered pairs (a,b) with a in A and b in B. — https://en.wikipedia.org/wiki/Cartesian_product
- **equivalence relation**: A relation on a set is called an equivalence relation if it is reflexive, symmetric and transitive. — https://en.wikipedia.org/wiki/Equivalence_relation
- **reflexive**: A relation R on a set A is called reflexive if every member of A is related to itself by R. — https://en.wikipedia.org/wiki/Reflexive_relation
- **symmetric**: A relation R on a set A is called symmetric if aRb implies bRa. — https://en.wikipedia.org/wiki/Symmetric_relation
- **transitive**: A relation R on a set A is called transitive if aRb and bRc imply aRc. — https://en.wikipedia.org/wiki/Transitive_relation
- **anti-symmetric**: A relation R on a set A is called anti-symmetric if aRb and bRa imply a=b. — https://en.wikipedia.org/wiki/Antisymmetric_relation
- **partial order**: A relation on a set is called a partial order if it is reflexive, anti-symmetric and transitive. — https://en.wikipedia.org/wiki/Partially_ordered_set
- **total order**: A total order is a partial order that is connected, that is, any two members of the set are comparable under it. — https://en.wikipedia.org/wiki/Total_order
- **ordered set**: A set together with an order relation, which may be a partial or a total order, is called an ordered set. — https://en.wikipedia.org/wiki/Partially_ordered_set
- **chain**: A set together with a connected relation is called a chain. In a chain any two members are comparable. — https://en.wikipedia.org/wiki/Total_order#Chains
- **function**: A relation R from A to B is called a function if each member of A is related by R to at most one member of B. — https://en.wikipedia.org/wiki/Function_(mathematics)
- **one-to-one**: A function f is called one-to-one if its converse is also a function. In other words, a one-to-one function never sends two distinct members to the same member. — https://en.wikipedia.org/wiki/Injective_function
- **one-to-one correspondence**: A one-to-one function defined on all of X whose range is the whole of Y is called a one-to-one correspondence between X and Y. — https://en.wikipedia.org/wiki/Bijection
- **inverse image**: The inverse image of a set W under a function f is the set of all elements of the domain that f sends into W. — https://en.wikipedia.org/wiki/Image_(mathematics)#Inverse_image
- **family**: If f is a function on a set Γ, the set of values of f is called a family indexed by Γ. When Γ is the set of natural numbers, the family is called a sequence. — https://en.wikipedia.org/wiki/Indexed_family
- **equivalence class**: The equivalence class of an element a under an equivalence relation is the set of all elements equivalent to a. Each member of the class is called a representative of it. — https://en.wikipedia.org/wiki/Equivalence_class
- **partition**: A partition of a set is a family of non-empty, pairwise disjoint subsets of it whose union is the whole set. — https://en.wikipedia.org/wiki/Partition_of_a_set
- **upper bound**: In an ordered set, an element a is an upper bound of a subset B if every member of B is less than or equal to a. A set that has an upper bound is called bounded above. — https://en.wikipedia.org/wiki/Upper_and_lower_bounds
- **least element**: The least element (minimum) of a set B is a lower bound of B that itself belongs to B. — https://en.wikipedia.org/wiki/Greatest_element_and_least_element
- **supremum**: The supremum, or least upper bound, of a set B is, when it exists, the least element of the set of all upper bounds of B. — https://en.wikipedia.org/wiki/Infimum_and_supremum
- **infimum**: The infimum, or greatest lower bound, of a set B is, when it exists, the greatest element of the set of all lower bounds of B. — https://en.wikipedia.org/wiki/Infimum_and_supremum
- **maximal**: An element m of B is called maximal if no element of B lies above it, that is, m≼b implies b=m. A set may have several maximal elements. — https://en.wikipedia.org/wiki/Maximal_and_minimal_elements
- **lattice**: An ordered set in which every two-element subset has a supremum and an infimum is called a lattice. — https://en.wikipedia.org/wiki/Lattice_(order)
- **fixed point**: An element a of the domain of a function f is called a fixed point of f if f(a)=a. — https://en.wikipedia.org/wiki/Fixed_point_(mathematics)
- **integers**: The integers are the equivalence classes of ordered pairs of natural numbers, where (a,b) and (c,d) are equivalent when a+d=b+c. The pair (a,b) can be thought of as the difference a minus b. — https://en.wikipedia.org/wiki/Integer
- **rational numbers**: The rational numbers are the equivalence classes of pairs (x,y) of integers with y non-zero, where (x,y) and (z,w) are equivalent when xw=yz. The pair (x,y) can be thought of as the fraction x over y. — https://en.wikipedia.org/wiki/Rational_number
- **field**: A field is a set with two operations, addition and multiplication, that are associative and commutative, with multiplication distributive over addition, with a zero and a one, a negative for every element and an inverse for every non-zero element. The rational numbers form a field. — https://en.wikipedia.org/wiki/Field_(mathematics)
- **ordered field**: An ordered field is a field with an order in which a≼b implies a+c≼b+c, and if moreover 0≼c then ac≼bc. — https://en.wikipedia.org/wiki/Ordered_field
- **cut**: A cut, or Dedekind cut, is a non-empty set of rational numbers, not equal to all of them, that contains every rational number smaller than any of its members and has no greatest member. — https://en.wikipedia.org/wiki/Dedekind_cut
- **real numbers**: The set of all cuts of the rational numbers is called the set of real numbers. Their order is inclusion of one cut in another. — https://en.wikipedia.org/wiki/Real_number
- **complex numbers**: The complex numbers are the points of the plane, that is, ordered pairs of real numbers, with componentwise addition and the product of (x,y) and (u,v) defined as (xu−yv, xv+yu). The pair (0,1) is called the imaginary unit. — https://en.wikipedia.org/wiki/Complex_number
- **axiom of choice**: By the axiom of choice, from every non-empty family of non-empty sets one can choose a member of each set. In other words, every such family has a choice function. — https://en.wikipedia.org/wiki/Axiom_of_choice
- **well-ordered**: An ordered set X is called well-ordered if every non-empty subset of it has a least element. The whole numbers with their usual order are well-ordered. — https://en.wikipedia.org/wiki/Well-order
- **well-ordering principle**: By the well-ordering principle every set can be well-ordered, that is, every set carries an order relation that makes it well-ordered. It is equivalent to the axiom of choice and to Zorn's lemma. — https://en.wikipedia.org/wiki/Well-ordering_theorem
- **Zorn's lemma**: By Zorn's lemma, if every chain in an ordered set is bounded above, then the set has at least one maximal element. The lemma is equivalent to the axiom of choice. — https://en.wikipedia.org/wiki/Zorn%27s_lemma
- **equinumerous**: A set A is called equinumerous (or equipotent) with a set B if there is a one-to-one correspondence between A and B. — https://en.wikipedia.org/wiki/Equinumerosity
- **infinite**: A set is called infinite if it is equinumerous with a proper subset of itself. A set that is not infinite is called finite. — https://en.wikipedia.org/wiki/Dedekind-infinite_set
- **cardinal number**: The cardinal number of a set A is the equivalence class of A under equinumerosity. So two sets have the same cardinal number exactly when they are equinumerous. — https://en.wikipedia.org/wiki/Cardinal_number
- **countable**: A set is called countable if it is equinumerous with the set of natural numbers, that is, if its cardinal number is aleph-null. — https://en.wikipedia.org/wiki/Countable_set
- **uncountable**: A set that is not equinumerous with the set of natural numbers is called uncountable. The set of real numbers is an example of an uncountable set. — https://en.wikipedia.org/wiki/Uncountable_set
- **continuum hypothesis**: By the continuum hypothesis, there is no cardinal number between aleph-null and aleph-one, that is, between the cardinal numbers of the natural and of the real numbers. It can be neither proved nor disproved. — https://en.wikipedia.org/wiki/Continuum_hypothesis

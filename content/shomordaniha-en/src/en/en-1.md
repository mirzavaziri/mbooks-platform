# Chapter 1 · The First Step

## c1-00 | 1.0 | What You Will Read in This Chapter

::: quote c1-00-000
+++ years
1887–1985
+++ text
The first rule of discovery is to have brains and good luck. The second rule of discovery is to sit tight and wait till you get a bright idea.
+++ author
George Pólya
:::

::: paragraph c1-00-001
+++ text
Mathematics advances by the proving of new results. This can happen in two ways. To answer a question, we may have to prove certain things as intermediate results, until at last we arrive at what we want. Or we may introduce new definitions ourselves, which give rise to new questions; questions whose answers, at first sight at least, may not help to answer the earlier ones.
+++ voice
Two ways of making progress in mathematics
:::

::: paragraph c1-00-002
+++ text
In the first kind it is as if we had joined a game that was already laid out, and our effort to find an answer is really a continuation of the steps taken by those before us. In the second kind, one may say, we are the inventors of a game. We set the rules, and we ourselves decide what the goal is.
:::

::: quote c1-00-003
+++ years
1048–1131
+++ text
For in and out, above, about, below,<br>
'Tis nothing but a Magic Shadow-show,<br>
Play'd in a Box whose Candle is the Sun,<br>
Round which we Phantom Figures come and go.
+++ author
Omar Khayyam
+++ source
translated by Edward FitzGerald
:::

::: paragraph c1-00-004
+++ text
In either case, whether we want to answer old unsolved questions or mean to lay the foundations of new ones, what matters is that we should accept general and uniform methods of reasoning for both. We must know what we mean by answering a question logically, and how we can do it.
:::

::: paragraph c1-00-005
+++ text
A mathematical problem is usually stated in the form *if $P$ then $Q$*, where $P$ is called the *hypothesis* and $Q$ the *result* (or the claim) of the problem. The hypothesis and the result may each consist of one simple sentence or of a combination of sentences. What matters is which method or methods of getting from $P$ to $Q$ are valid, and when we may claim that we have given a logical argument proving $Q$ from $P$.
:::

::: paragraph c1-00-006
+++ text
Among the methods that are considered logical, the one that interests us most, and that we shall have a great deal to do with in this book, is [proof by contradiction]{.gls key=contradiction} (reductio ad absurdum). In a short section of this chapter we introduce this method, and we show by examples how it is used.
:::

::: person c1-00-007 {"image": "local:godel.jpg"}
+++ name
Kurt Gödel
+++ latin
Kurt Gödel
+++ years
1906–1978
+++ bio
An Austrian logician who later worked at the Institute for Advanced Study in Princeton. His incompleteness theorems (1931) showed that in every consistent axiomatic system that contains the arithmetic of the natural numbers there are true statements which cannot be proved in that system.
+++ quote
Either mathematics is too big for the human mind or the human mind is more than a machine.
:::

::: paragraph c1-00-008
+++ text
Many beautiful and difficult problems can be solved by contradiction, but not all of them. Almost all the problems we meet in this book are about some finite number of objects, and so a general method for solving problems of this kind would help with an important part of our work.
:::

::: paragraph c1-00-009
+++ text
In questions of this kind we usually deal with one or more natural variables. (The set $\{1,2,3,\ldots\}$ is called the set of *natural numbers* and is denoted by $\mathbb N$.) For example, we may come across $n$ people at a party, $n$ blue balls and $m$ red balls, the number of $k$-step paths from one corner of an $n\times m$ rectangle to another, and other problems of this sort.
:::

::: paragraph c1-00-010
+++ text
In the later sections of this chapter we introduce a method for solving problems of this kind: [mathematical induction]{.gls key=induction}. Clearly this method cannot solve *all* problems of this type, and we shall need other tricks too.
:::

::: paragraph c1-00-011
+++ text
In this edition, most of the examples of this chapter are accompanied by a short program that counts by computer the very number we find by reasoning, and there are six interactive labs: the triangle of coins, the Tower of Hanoi, the doorkeeper of the room, the Josephus problem, the chocolates and the bowls, and little Tetris.
:::

## c1-01 | 1.1 | Casting the Bait

::: aside c1-01-000
+++ body
When you wrestle with a problem, the aim is to bring it to the ground. But sometimes, to get the better of this opponent, you may have to sacrifice something; something that, like a bait, lures the opponent into a trap. In a proof by contradiction, the bait we cast before our opponent is the whole claim of the problem!
:::

::: paragraph c1-01-001
+++ text
The method of proof by contradiction can be described very simply. If you want to prove $Q$ from the hypothesis $P$, first suppose that $Q$ is not true (this is the *contrary assumption*) and then try to show that this contrary assumption leads to a *contradiction*. The contradiction may be something that is always false, or something that conflicts with our hypothesis. In any case, the contradiction we reach shows that our contrary assumption was not right, and so the claim must hold.
+++ voice
Why "casting the bait"?
:::

::: paragraph c1-01-002
+++ text
Although this method seems very simple, reaching a contradiction takes a special kind of practice, and until you have solved many problems you cannot be sure that you have learnt the method well. Many complicated results in mathematics are proved by contradiction, and it should not be underestimated. As we shall see, there are fine and beautiful points in using this method. Let us look at a few simple examples.
:::

::: example c1-01-003 {"label": "square-even"}
+++ body
Prove that if $n$ is a natural number for which we know that $n^2$ is even, then $n$ itself is even.
+++ sol
Suppose, for contradiction, that $n$ is not even. Then $n$ is odd. But we know that the product of two odd numbers is odd. So $n^2$ must be odd too, which contradicts the hypothesis of the problem.
:::

::: paragraph c1-01-004
+++ text
Do you know another method by which the above result could be proved?
:::

::: aside c1-01-005
+++ body
Don't imagine that the cleverest one saw the reflection of his own hat in the pupils of his friend's eyes and so announced its colour! 😄 There must certainly be a logical reason in the matter!
:::

::: example c1-01-006 {"label": "hats"}
+++ body
We have six hats, five of them black and one white. We bring five people into a room and tell them: "There are six hats here, and there are five of you. We shall blindfold you and throw one of the hats, whichever we please, out of the window. Then we shall put one hat on the head of each of you five. When we have uncovered your eyes, each of you will be able to see the hats of the others, but not to tell the colour of your own. We shall give a prize to the first person who can announce the colour of his own hat with a logical reason." We put the hats on their heads and uncover their eyes. After a short pause, the cleverest of them announces the colour of his hat. What colour do you think this person's hat is? Why?
+++ sol
The hat thrown out of the window is certainly the white one. For if we suppose, for contradiction, that one of the black hats was thrown out, then the white hat must be on the head of one of the five, and so, when their eyes are uncovered, the four others see the white hat and shout out that their own hats are black; for they know that there is at most one white hat among the hats. But why was there a pause? Because the white hat was not there among the hats. This shows that our contrary assumption is wrong. That is, everyone's hat was black, and the clever one understood this from the silence of the others.
:::

::: paragraph c1-01-007
+++ text
Do not move on until you are sure that you have mastered this kind of reasoning.
:::

::: aside c1-01-008
+++ body
For example, suppose that these three people look like this: 🌚 🌚 🌚 So nobody can tell whom the others are laughing at!
:::

::: example c1-01-009 {"label": "tunnel"}
+++ body
Three people called $x$, $y$ and $z$ are sitting in a compartment of a train. The window is open, and the train enters a tunnel. The smoke from the locomotive comes into the compartment, and the faces of all three turn black. When the train leaves the tunnel and it is light again, the three catch sight of one another, and each makes fun of the others' sooty faces. But after a little while the cleverest of them realises that his own face is black too, and stops making fun of the other two. Why?
+++ sol
Let us call the clever one $x$. Obviously, if $x$ thinks that his face must be sooty merely because the faces of the other two are, there is no logic in it at all. In fact $x$ reasons with himself like this: suppose that my face is not sooty. Then it is possible that $y$ is laughing at $z$ and $z$ at $y$. So far there is no contradiction. But if my face is clean and $y$ is laughing at $z$, should he not be surprised by the laughter of $z$? If my face were clean, wouldn't it look strange to $y$ that $z$ is laughing? So my face must certainly be sooty too, and each of $y$ and $z$ thinks that the other is laughing at me.
:::

::: paragraph c1-01-010
+++ text
Using contradiction becomes hard when we do not know which claim we have to prove. In the examples above it was clear what the claim was, and so we could tell what it was whose opposite we had to assume in order to reach a contradiction. The next example is not of this kind. Pay attention.
:::

::: aside c1-01-011
+++ body
Anyone who can say this sentence three times in a row is the winner! 😜
:::

::: example c1-01-012 {"label": "professor"}
+++ body
The father of a professor's son is talking with the son of the same professor's father, but neither of these two people is the professor. How is such a thing possible? (All the relationships are by blood.)
+++ sol
The trouble is that here it is not quite clear what the claim is, so that we could assume it to be false, as in a proof by contradiction. Let us change the wording of the question a little.

*The father of a professor's son is talking with the son of the same professor's father, but neither of these two people is the professor. Prove that the professor is a woman.*

Now we can solve the problem more easily. Suppose that the professor is not a woman. The son of the professor's father may be the professor's brother, but the father of the professor's son is certainly the professor, since the professor is a man. So one of the two people is definitely the professor, which contradicts the hypothesis of the problem. Hence the professor is a woman, and it is her brother and her husband who are talking with each other.
:::

::: paragraph c1-01-013
+++ text
Let us look at one more example together.
:::

::: aside c1-01-014
+++ body
Before you read the next line, think about the question for a while and see whether you can solve it.
:::

::: example c1-01-015 {"label": "matches"}
+++ body
With six identical matchsticks of unit length, make four equilateral triangles such that each side of each triangle has unit length.
+++ sol
This time too the trouble is that we do not know what the claim of the problem is, so that we could consider its opposite. Perhaps it is easier to think about the following question.

*Prove that with six line segments of unit length one cannot draw four equilateral triangles in the plane such that each side of each triangle has unit length.*

Suppose, for contradiction, that this is possible. Since we have $6$ segments, and drawing four triangles calls for $12$ segments, we are $6$ segments short. So every segment must play the part of two sides, belonging to two different triangles. But if each of the three sides of a triangle is shared with some other triangle, then there must be three different triangles around the first one, and in this way we need at least $9$ segments, which contradicts the assumption that there are $6$.

Now we go back to the original question. We have learnt that no answer to this question can be found in two-dimensional space. And it was not without reason that the original problem spoke of making four triangles with six matchsticks, not of drawing four triangles with six line segments. If we want to look for an answer in three-dimensional space, we can think of a pyramid with a triangular base; that is, we put three of the matchsticks on the ground and with the other three we build a solid figure (@fig-matches).
:::

::: figure c1-01-016 {"label": "matches", "image": "local:matches"}
+++ caption
Six matchsticks and four equilateral triangles: a pyramid with a triangular base (a regular tetrahedron).
+++ alt
A regular tetrahedron made of six matchsticks
:::

::: paragraph c1-01-017
+++ text
The lesson we learn from this example is that, to solve a problem, we must not add an extra condition to it! As long as we imagine that we have to solve the problem in two-dimensional space, we shall never reach the answer.
:::

::: paragraph c1-01-018
+++ text
But harder problems, too, can be solved with the help of contradiction. See the following example.
:::

::: aside c1-01-019
+++ body
In the earlier editions of this book the coins were nothing but letters, and we had written: "If you don't like it, draw circles round the letters yourself later on, so that they look like coins." In this edition we have finally drawn the circles ourselves! 🙂
:::

::: example c1-01-020 {"label": "coins"}
+++ body
We have 10 coins of the same shape, which we have put beside one another in the form of a triangle: one at the top, two below it, three in the next row and four in the bottom row (@fig-coins). The two sides of a coin are different. Prove that, however we turn the coins, we can always find among them three coins showing the same side (all three heads or all three tails) which are the vertices of an equilateral triangle.
+++ sol
We denote a coin that shows heads by $X$ and a coin that shows tails by $O$.

Without loss of generality we may assume that the coin $E$ shows heads. So we can put the letter $X$ in place of $E$.

Now suppose, for contradiction, that there is no equilateral triangle with three equal vertices. Then either $B$ and $C$ are both $O$, or one of them is $O$ and the other is $X$.

Suppose that $B$ and $C$ are both $O$. Then $A$ cannot be $O$ (@fig-coins-proof, left). Now one of the two coins $G$ and $J$ must be $O$. Since the present figure is symmetric, it makes no difference which of them we take to be $O$. Suppose, say, that $G$ is $O$. If we look at the triangle $BGI$, we see that $I$ must be $X$, and so $H$ is $O$. Then from the triangle $CHJ$ we conclude that $J$ must be $X$. Finally, the triangle $FIJ$ shows that $F$ is $O$, and so the equilateral triangle $BFH$ has three vertices $O$, which contradicts our assumption (@fig-coins-proof, centre).

The second case is that one of $B$ and $C$ is $O$ and the other is $X$. Without loss of generality we may assume that $B$ is $O$ and the coin $C$ is $X$. From the triangle $CEF$, the coin $F$ must be $O$, and now the triangle $BFH$ shows that $H$ is $X$. So from the triangle $CHJ$ we conclude that $J$ must in turn be $O$ (@fig-coins-proof, right). Now, whether $I$ is $O$ or $X$, we reach a contradiction: if $I=O$ then the triangle $FIJ$, and if $I=X$ then the triangle $EHI$, has three equal vertices.

So in every case the contrary assumption is impossible, and hence the claim is true.
:::

::: figure c1-01-021 {"label": "coins", "image": "local:coins"}
+++ caption
Ten coins in four rows. Among these ten points there are exactly $15$ equilateral triangles; two of them, such as $BFH$, are "tilted".
+++ alt
Ten coins labelled A to J in a triangular arrangement
:::

::: figure c1-01-022 {"label": "coins-proof", "image": "local:coins-proof"}
+++ caption
Three stages of the proof: from left to right, the case $B=C=O$; the continuation of the same case, which leads to the triangle $BFH$ with three vertices $O$; and the case $B=O$, $C=X$.
+++ alt
Three arrangements of the coins at the stages of the proof
:::

::: paragraph c1-01-023
+++ text
The proof above covers all the $2^{10}=1024$ possible arrangements with a few short arguments. A computer can do the same thing by brute force: it can build all $1024$ arrangements one by one and look in each of them for a one-coloured triangle. The following program does just this, and it also shows that if we had only the first three rows (six coins), the claim would not be true.
:::

::: code c1-01-024 {"lang": "python", "runnable": true}
+++ code
from itertools import combinations, product

ROWS = 4                       # change the number of rows
pts = [(r, c) for r in range(ROWS) for c in range(r + 1)]

def xy(p):                     # the real coordinates of a coin in the plane
    r, c = p
    return (c - r / 2, r * 3 ** 0.5 / 2)

def d2(p, q):
    (a, b), (c, d) = xy(p), xy(q)
    return (a - c) ** 2 + (b - d) ** 2

tri = [t for t in combinations(pts, 3)
       if abs(d2(t[0], t[1]) - d2(t[1], t[2])) < 1e-9
       and abs(d2(t[0], t[1]) - d2(t[0], t[2])) < 1e-9]
print("equilateral triangles:", len(tri))

bad = 0
for faces in product("XO", repeat=len(pts)):
    side = dict(zip(pts, faces))
    if not any(side[a] == side[b] == side[c] for a, b, c in tri):
        bad += 1
        example = faces
print("patterns:", 2 ** len(pts), " without a one-coloured triangle:", bad)
if bad:
    print("for example:", "".join(example))
:::

::: lab c1-01-025
+++ title
The Triangle of Coins
+++ body
Tap a coin to turn it over. The equilateral triangles whose three vertices show the same side are coloured. Try to make an arrangement that has no one-coloured triangle!
:::

::: aside c1-01-026
+++ body
*All natural numbers are interesting!* 😜
+++ why_label
Where is the mistake?
+++ why
"Interesting" is not a defined mathematical property; the set of "uninteresting numbers" is not well defined, and so one cannot speak of its least element. And if we define "interesting" by a definite list of properties, then "being the least uninteresting number" is not on that list.
+++ more_label
Proof
+++ more
Suppose, for contradiction, that there is a natural number which is not interesting. Among all the uninteresting natural numbers, take the least one. Then this number is bound to be an interesting number, because being the least uninteresting number is an interesting property! This contradiction refutes the contrary assumption, and so every natural number is interesting.
:::

::: paragraph c1-01-027
+++ text
For the moment we shall content ourselves with these few simple examples.
:::

## c1-02 | 1.2 | Mathematical Induction

::: paragraph c1-02-000
+++ text
Suppose that a teacher wants to give his pupils an exam. The number of pupils is $N$. He tells them to stand in a queue, and he numbers them from $1$ to $N$. When he talks to each of them about the *problem* of taking the exam, he hears this answer: "If the person before me takes the exam, I shall take it too." So the $(n+1)$th person will take the exam provided that the $n$th person agrees to take it. What should we do so that everyone is obliged to take the exam?
+++ voice
The exam queue and induction
:::

::: paragraph c1-02-001
+++ text
Clearly, if we can somehow persuade the first person to take the exam, then the second person, according to the promise he has given, *must* take it. And when the second person takes the exam, the third person must keep his promise too and take it. In this way all the $N$ people in the queue are obliged to take the exam, and so our *problem* is *solved*.
:::

::: aside c1-02-002
+++ body
If each of the people standing in a queue promises that, if he gets a smack on the head, he will pass it on to the next person, then it is enough to give the first person a smack on the head to start an uproar. In this case nobody will be left without his share!
:::

::: paragraph c1-02-003
+++ text
This simple process is the basis of a method of proof which rests on a principle called [mathematical induction]{.gls key=induction}. Before we state this principle precisely, let us examine a simple example.
:::

::: example c1-02-004 {"label": "sum1"}
+++ body
Prove that for every natural number $n$ we have
$$1+2+\cdots+n=\frac{n(n+1)}2.\qquad P(n)$$
+++ sol
The expression $P(n)$ that we have written beside the formula means that we have numbered our problems (like the pupils who were supposed to take the exam). So the above problem is really not one question but infinitely many questions, which have formed a queue one behind another as follows:
$$\begin{aligned}
1&=\frac{1(1+1)}2 &&P(1)\\
1+2&=\frac{2(2+1)}2 &&P(2)\\
1+2+3&=\frac{3(3+1)}2 &&P(3)\\
&\;\;\vdots\\
1+2+\cdots+n&=\frac{n(n+1)}2 &&P(n)\\
1+2+\cdots+n+(n+1)&=\frac{(n+1)((n+1)+1)}2 &&P(n+1)\\
&\;\;\vdots
\end{aligned}$$
This sequence $P(1)$, $P(2)$, $P(3)$, $\ldots$, $P(n)$, $P(n+1)$, $\ldots$ of problems is like our pupils whom we want to examine. There is just one difference, and it is not such a small one! Our pupils were finite in number (there were $N$ of them), but our problems are infinite. We are in fact now faced with infinitely many problems drawn up in battle array before us. But this does not matter much. We may suppose that we have $N$ problems before us and that we mean to solve them. But we note that $N$ can be *any* natural number whatever.

If we can make our problems promise that whenever a problem, say the $n$th, is solved (a pupil takes the exam), then the $(n+1)$th problem will be solved too (the next pupil takes the exam as well), then one little job remains, and when that is done all our problems are solved. What is that job?

Yes! We must somehow solve the first problem (make the first pupil take the exam). Then without doubt the second problem will be solved too (because the second problem had already promised us to be solved if the first one was). And since the second is solved, the third will be solved too; and so it goes on.

So, to solve all our problems, we have two difficulties before us: getting promises from the problems, and solving the first problem.

Solving the first problem is nothing to worry about. In fact $P(1)$ holds trivially. So let us turn to the other difficulty. That is, we must somehow be able to prove that if $P(n)$ is solved then $P(n+1)$ will be solved too. In other words, assuming $P(n)$ we must be able to prove $P(n+1)$. From the assumption $P(n)$ we have
$$1+2+\cdots+n+(n+1)=\frac{n(n+1)}2+(n+1)=\frac{(n+1)(n+2)}2$$
and so $P(n+1)$ holds. Thus, by mathematical induction, our problem is solved.

(The reason for this long discussion of the example was that this may be your first meeting with mathematical induction. So we thought it better to perform this ceremony of introduction in full detail. Do not pass over it lightly, then. You may have to read it again and again, until your first acquaintance with this beautiful trick for solving problems is engraved in your memory!)
:::

::: person c1-02-005
+++ name
Abū Bakr al-Karajī
+++ latin
Abū Bakr al-Karajī
+++ years
953–c. 1029
+++ bio
An Iranian mathematician who worked in Baghdad and wrote the books *al-Fakhrī* and *al-Badīʿ* on algebra. A form of induction appears in his arguments, although he gave no explicit description of the principle. He proved the result for $n=1$, then proved the case $n=2$ on the basis of the proof of the case $n=1$, and carried on in this way. Although this is not really induction, it is an important step towards the understanding of inductive proofs.
:::

::: paragraph c1-02-006
+++ text
Don't you think there is some trickery here? In order to *solve* the problem $P(n)$, we *assumed* it! This may make you think that the foundations of mathematical induction are weak and shaky. But it is not so at all. There is no trick involved. Although we assumed $P(n)$, we still had the new problem $P(n+1)$ before us.
:::

::: aside c1-02-007
+++ body
Of course, the wrong use of induction sometimes gives false results. This is not the fault of the principle of mathematical induction. There is usually some fine point that we have not noticed. We shall give some examples of false inductive proofs in the margin of the book.
:::

::: paragraph c1-02-008
+++ text
Now let us state mathematical induction in a more precise form.
:::

::: principle c1-02-009 {"label": "induction"}
+++ title
The principle of mathematical induction
+++ body
Let $P(n)$ be a statement about the natural number $n$. If we can prove that the truth of $P(n)$ implies the truth of $P(n+1)$, and if moreover we can prove that $P(1)$ is true, then the statement $P(n)$ is true for every natural number $n$.
:::

::: paragraph c1-02-010
+++ text
Induction may appear in this book in three forms. In the first form we use it to *prove* a statement, of which you saw a sample in the example above. In the second form we use induction to define something *inductively*. The definition of a power is something of this kind. For example, to define $2^n$ one may say that $2^1=2$ and that, if we know the definition of $2^n$, then we can define $2^{n+1}$ to be $2\cdot2^n$. The third form in which induction appears is in doing a job by induction, which is usually called an [algorithm]{.gls key=algorithm}.
:::

::: aside c1-02-011
+++ body
*All natural numbers are equal!* 😜<br>

(From now on let us agree to use such faces whenever there is an improper statement or a remark that is not serious. So you will have realised that the above statement is an example of a false statement which is proved by a faulty argument, apparently by the method of induction.)
+++ why_label
Where is the mistake?
+++ why
The statement $P(n)$ is about *natural* numbers $a$ and $b$. But if $a=1$ or $b=1$, then $a-1$ or $b-1$ is equal to $0$ and is no longer a natural number; so the induction hypothesis cannot be applied. For example, the passage from $P(1)$ to $P(2)$ fails for $a=1$ and $b=2$.
+++ more_label
Proof
+++ more
Let $P(n)$ be the statement that if $\max(a,b)=n$ then $a=b$. Assuming that $P(n)$ is true, suppose that $\max(a,b)$ is equal to $n+1$. Then the maximum of $a-1$ and $b-1$ is $n$, and so by the induction hypothesis we have $a-1=b-1$. Hence $a=b$. It is also obvious that $P(1)$ holds.
:::

::: paragraph c1-02-012
+++ text
The examples that follow make these three uses of induction clear.
:::

::: example c1-02-013 {"label": "hanoi"}
+++ title
The Tower of Hanoi
+++ body
We have three pegs called $A$, $B$ and $C$, and $n$ rings of sizes $1$, $2$, $\ldots$, $n$, placed on peg $A$. The largest ring is at the bottom, and the rings get smaller in order up to the top ring, which has size $1$ (@fig-hanoi). To give you an idea of the positions of the pegs and the rings, we represent them as
$$A=(1,2,\ldots,n-1,n)\quad B=()\quad C=()$$
where, in this notation, a ring to the left lies above a ring to the right. At the beginning the pegs $B$ and $C$ are empty (we have denoted an empty peg by $()$). We want to play a game with these rings. The rule of the game is that one may always take the top ring of a peg and transfer it to another peg, provided that a larger ring is never placed on a smaller one. Give an algorithm by which the rings can be transferred from peg $A$ to peg $C$ in the same order.
+++ sol
The cases $n=1$ and $n=2$ are very simple. Let us examine the case $n=3$. We can proceed in the following order:
$$\begin{aligned}
&A=(1,2,3)\quad B=()\quad C=()\\
&A=(2,3)\quad B=()\quad C=(1)\\
&A=(3)\quad B=(2)\quad C=(1)\\
&A=(3)\quad B=(1,2)\quad C=()\\
&A=()\quad B=(1,2)\quad C=(3)\\
&A=(1)\quad B=(2)\quad C=(3)\\
&A=(1)\quad B=()\quad C=(2,3)\\
&A=()\quad B=()\quad C=(1,2,3)
\end{aligned}$$
As you see, for $n=3$ rings the transfer from peg $A$ to peg $C$ can be done in $7$ steps.

Now we want to find, by induction, an algorithm for transferring the rings in the general case. Suppose that we can do this for $n$ rings (we call this assumption $P(n)$; it is usually called the *induction hypothesis*, and mathematical induction allows us to accept such an assumption). Now we must prove that the job can be done for $n+1$ rings too (we denote this claim by $P(n+1)$, and it is usually called the *induction claim*. In fact we must deduce the truth of $P(n+1)$ from the truth of $P(n)$).

For $n+1$ rings we can now proceed in the following order:
$$\begin{aligned}
&A=(1,2,\ldots,n,n+1) \quad B=() \quad C=()\\
&\ldots\\
&A=(n+1) \quad B=(1,2,\ldots,n) \quad C=()\\
&A=() \quad B=(1,2,\ldots,n) \quad C=(n+1)\\
&\ldots\\
&A=() \quad B=() \quad C=(1,2,\ldots,n,n+1)
\end{aligned}$$
The sign $\ldots$ between the first line and the second shows that several steps have to be carried out in between. It is not clear how many these steps are, nor is it clear how they are to be carried out, because by the induction hypothesis we have in fact *accepted* that this can be done in some number of steps. So, by some unknown operations (which are possible by the induction hypothesis), we transfer the $n$ rings $1$ to $n$ to peg $B$. After that we take the $(n+1)$th ring to peg $C$ (this is all that we ourselves have to do to bring about the passage from the $n$th stage to the $(n+1)$th). Then, by steps of which again it is not clear how they are done, we transfer the rings $1$ to $n$ from peg $B$ to peg $C$.

In this way we have proved that *if the transfer of $n$ rings is possible, then the transfer of $n+1$ rings is possible too*. So far nothing important has happened, because we know the solution of the next problem only on the assumption that the previous one has been solved. But if now we know the solution of the first problem (and trivially we do), then we find the solution of the second problem too, because by our method, once the operations of the previous stage are known, we can find the operations needed for the next one. In this way the problem can be solved for any number of rings.
+++ voice
The Tower of Hanoi: an algorithm that calls itself
:::

::: figure c1-02-014 {"label": "hanoi", "image": "local:hanoi"}
+++ caption
The Tower of Hanoi with four rings, in its starting position.
+++ alt
Three pegs, with four rings on peg A
:::

::: person c1-02-015 {"image": "local:lucas.jpg"}
+++ name
Édouard Lucas
+++ latin
Édouard Lucas
+++ years
1842–1891
+++ bio
A French mathematician known for his work on sequences (the Lucas numbers) and on testing Mersenne numbers for primality. He published the puzzle of the Tower of Hanoi in 1883 under the pseudonym "Professor N. Claus of Siam". There is a legend about it which says that in a temple in India there is a room in which $64$ golden rings have been placed, and that a Brahmin priest has the duty of transferring the rings according to the rule of the game. According to this legend, when the rings have been transferred, the world will come to an end.
:::

::: paragraph c1-02-016
+++ text
As we see, proofs by induction consist of two parts: first, proving that $P(n+1)$ is true on the assumption that $P(n)$ is true, and second, proving $P(1)$. In mathematical language one may say that
$$P(n)\Longrightarrow P(n+1),\qquad P(1)$$
implies the truth of $P(n)$ for every $n$.
:::

::: paragraph c1-02-017
+++ text
In the above expression we call the assumption $P(n)$ the *induction hypothesis*, the implication $\Longrightarrow$ the *induction step*, the statement $P(n+1)$ the *induction claim*, and $P(1)$ the *base case*. Clearly the hard part of an inductive proof is the induction step. The more examples you see, the more skilful you will become in this part. Of course you must not expect to learn all the tricks of proof by induction so soon.
:::

::: person c1-02-018 {"image": "local:demorgan.jpg"}
+++ name
Augustus De Morgan
+++ latin
Augustus De Morgan
+++ years
1806–1871
+++ bio
An English mathematician and logician, and the first professor of mathematics at University College London. The term *mathematical induction* was introduced and defined by De Morgan in 1838, without its firm foundations being made clear. De Morgan's laws in logic and set theory are named after him.
:::

::: paragraph c1-02-019
+++ text
A question that arises about the example of the **Tower of Hanoi** is whether the algorithm we found uses the least number of steps. And if it does, what is this number?
:::

::: theorem c1-02-020 {"label": "hanoi"}
+++ body
The least number of steps needed to transfer $n$ rings in the Tower of Hanoi is $2^n-1$, and this can be achieved by the algorithm given above.
:::

::: proof c1-02-021 {"of": "thm-hanoi"}
+++ body
We call the statement of the theorem $P(n)$ and assume that $P(n)$ is true (induction hypothesis). Now suppose that $n+1$ rings have been placed on peg $A$. We can play with the ring $n+1$ only when there is no ring above it, and we can transfer this ring to another peg only if we have an empty peg, since the ring $n+1$ cannot be placed on any other ring. But by the induction hypothesis, to transfer the rings $1$ to $n$ to another peg so that one peg is left empty, at least $2^n-1$ moves are needed. So, by the induction hypothesis, we transfer the rings $1$ to $n$ to peg $B$ with $2^n-1$ moves. With one more move we transfer the ring $n+1$ to peg $C$. Now the rings $1$ to $n$ must be transferred to peg $C$, and again this can be done with $2^n-1$ moves (and with no fewer, for this time too all the $n$ rings have to go from one peg to another).

So the number of moves needed to transfer $n+1$ rings is $$(2^n-1)+1+(2^n-1)$$ and this last number is equal to $2^{n+1}-1$. Thus $n+1$ rings can be transferred with $2^{n+1}-1$ moves and no fewer (induction claim). This completes the induction step. It now remains to prove the claim for $n=1$ (base case). But when we have $1$ ring, it is obvious that we can do the job with $1=2^1-1$ move.
:::

::: aside c1-02-022
+++ body
There are other methods of solving the puzzle of the Tower of Hanoi which do not look inductive. For example, one can follow these two instructions alternately:<br>

1. Take the smallest ring to the peg on which it was not the last time.<br>
2. Do what the rule of the game allows (in this situation nothing else is possible).<br>

The lab below carries out both methods.
:::

::: paragraph c1-02-023
+++ text
The above theorem in fact shows all three different ways in which induction appears, and is therefore of special importance. The proof given for it is an *inductive proof*, the method introduced for transferring the rings is an *inductive algorithm*, and the number of steps needed is an example of an *inductive definition*. If we denote the number of steps needed to transfer $n$ rings by $a_n$, then, by what has been proved, $a_{n+1}=2a_n+1$.
:::

::: paragraph c1-02-024
+++ text
The inductive algorithm can be translated almost word for word into a computer program. To move $n$ rings, the function `hanoi` in the program below calls *itself* for $n-1$ rings; this is precisely the induction hypothesis. The program prints the moves for $n=3$ and then shows that the number of moves for $n=1,2,\ldots,10$ is indeed $2^n-1$. To make sure that fewer moves are not possible, the program also searches all the positions of the game by breadth-first search (BFS).
:::

::: code c1-02-025 {"lang": "python", "runnable": true}
+++ code
from collections import deque

def hanoi(n, a="A", b="B", c="C", moves=None):
    # transfer the rings with the help of the middle peg
    if moves is None:
        moves = []
    if n > 0:
        hanoi(n - 1, a, c, b, moves)      # induction hypothesis
        moves.append((n, a, c))            # move the largest ring
        hanoi(n - 1, b, a, c, moves)      # induction hypothesis again
    return moves

n = 3
for disk, x, y in hanoi(n):
    print("ring", disk, ":", x, "->", y)

def fewest(n):                 # fewest moves, by searching all the positions
    start, goal = (0,) * n, (2,) * n     # the peg of each ring
    dist, q = {start: 0}, deque([start])
    while q:
        s = q.popleft()
        if s == goal:
            return dist[s]
        top = {}
        for ring in range(n):
            top.setdefault(s[ring], ring)
        for p, ring in top.items():
            for r in range(3):
                if r != p and (r not in top or top[r] > ring):
                    t = s[:ring] + (r,) + s[ring + 1:]
                    if t not in dist:
                        dist[t] = dist[s] + 1
                        q.append(t)

for n in range(1, 11):
    print(n, len(hanoi(n)), 2 ** n - 1, fewest(n) if n <= 8 else "")
:::

::: lab c1-02-026
+++ title
The Tower of Hanoi
+++ body
Choose the number of rings and watch the moves step by step or automatically. You can switch between the inductive algorithm and the "smallest ring" rule (in the margin) and see that both make exactly the same $2^n-1$ moves.
:::

::: paragraph c1-02-027
+++ text
Another interpretation of inductive reasoning is the following.
:::

::: paragraph c1-02-028
+++ text
Suppose that we have set up $N$ *dominoes* one behind another in such a way that each domino can knock the one after it (induction step). (Dominoes are pieces in the shape of a $1\times2$ rectangle, made up of two $1\times1$ squares, with which various games can be played.) Then, if we knock the first domino, the knock is passed on to the dominoes after it, and they all fall down (@fig-dominoes). If we think of each domino as one of the $P(n)$, then by setting them up one behind another we are in fact taking the induction steps, and by knocking the first domino (base case) all the dominoes fall, that is, all our problems $P(n)$ are solved. The important point is that we must set up these pieces one after another so artfully that we arrive beautifully at what we want. Don't worry. You will soon acquire this skill. Be sure of it!
:::

::: figure c1-02-029 {"label": "dominoes", "image": "local:dominoes"}
+++ caption
Dominoes: each piece knocks over the next one (induction step), and it is enough to knock over the first (base case).
+++ alt
A row of dominoes falling one after another
:::

::: aside c1-02-030
+++ body
If each of the moves in the Tower of Hanoi took just one second, how many seconds would be needed to transfer the $64$ golden rings of the Brahmin legend? In other words, how many years are left until the end of the world? 😱
:::

::: example c1-02-031 {"label": "room"}
+++ title
The doorkeeper of the room
+++ body
$n$ people are standing outside a room. At first the room is empty. A doorkeeper stands at the door, and each time he opens it, either one person may enter the room or one person (if there is any) may leave it (but he cannot let one person in and another out at the same time). Prove that the doorkeeper can act in such a way that every possible state of the presence of the people in the room occurs exactly once.
+++ sol
Let us first examine the problem for $n=3$. We denote the three people standing outside the room by $1$, $2$ and $3$. At first the room is empty, which we denote by the sign $\varnothing$. We have
$$\varnothing\to1\to12\to2\to23\to123\to13\to3.$$
Now we can think about the case $n=4$ in two ways. The first way is to solve the problem for $4$ people from the very beginning, taking no notice of the result we obtained for $3$. Although this would solve the problem, it cannot help us to create an induction step. The second way is to use the problem already solved for $n=3$ in order to examine the problem for $n=4$. We choose the second way, so that our dominoes may line up one behind another.

If $4$ people are standing outside the room, we can first consider $3$ of them and leave person number $4$ alone. Then we decide about the fourth person. In this way the following answer can be found.
$$\begin{aligned}
&\varnothing\to1\to12\to2\to23\to123\to13\to3\\
&\to34\to134\to1234\to234\to24\to124\to14\to4.
\end{aligned}$$
This answer suggests a way of proving the induction step. If we have written down the list of all the possible states at the $n$th stage, and the $(n+1)$th person joins the company, we can write the same list backwards and add the $(n+1)$th person to the room. Note that the states written in the second line of the above expression are the same as those of the first line, written in the opposite direction, with the number $4$ added to them.

So we can give an inductive proof as follows. Suppose that the list of stages for $n$ people is
$$\varnothing\to S_1\to S_2\to\cdots\to S_{2^n-2}\to S_{2^n-1}$$
(induction hypothesis). We claim that then the list of stages for $n+1$ people is
$$\begin{aligned}
&\varnothing\to S_1\to S_2\to\cdots\to S_{2^n-2}\to S_{2^n-1}\to\\
&S_{2^n-1},n+1\to S_{2^n-2},n+1\to\cdots\to S_1,n+1\to n+1
\end{aligned}$$
(induction claim). To prove this claim we call on the induction hypothesis. By the induction hypothesis the doorkeeper has done his duty in the first line, and since the second line is the same as the first (in the opposite direction, with an extra $n+1$), the doorkeeper has done his duty in the second line too. We also note that from the last stage of the first line (that is, $S_{2^n-1}$) to the first stage of the second line (that is, $S_{2^n-1},n+1$) the doorkeeper's rule has been properly observed. Another point to be noted is that in the two lines above *all* the possible states have occurred exactly once, because by the induction hypothesis every state for $n$ people has occurred exactly once in the first line, and since the states of the presence of people in the room are of two kinds (without $n+1$ and with $n+1$), all the states with $n+1$ occur exactly once in the second line.

Now that the induction step has been taken, it is enough to deal with the base case. Clearly, for $n=1$ we have the answer $\varnothing\to1$.

And one more thing has been proved along the way! Namely, that the number of all states for $n$ people is $2^n$. This is just the number of subsets of the set of people, that is, of $\{1,2,\ldots,n\}$, and so our method is in fact a proof that the number of subsets of a set with $n$ elements is $2^n$. This too has an inductive proof: for $n=1$ the number of states is $2=2^1$, and in our method the number of stages doubles each time.
:::

::: aside c1-02-032
+++ body
In inductive proofs the important point is always to look for the pattern among the first few steps. If you can see this pattern, you have found everything you need for taking the induction step.
:::

::: aside c1-02-033
+++ body
Suppose that the number of subsets of every set with $n$ elements is $2^n$, and that an $(n+1)$-element set $X$ is given. We fix an element $a$ of $X$. The subsets of $X$ are of two kinds: either they contain $a$ or they do not. By the induction hypothesis there are $2^n$ of each kind, and so the number of all subsets is $2^{n+1}$. Moreover, it is obvious that every set with one element has two subsets.
:::

::: person c1-02-034 {"image": "local:brouwer.jpg"}
+++ name
L. E. J. Brouwer
+++ latin
L. E. J. Brouwer
+++ years
1881–1966
+++ bio
A Dutch mathematician, the founder of intuitionism in the philosophy of mathematics, and the author of the Brouwer fixed-point theorem in topology.
+++ quote
Beyond the natural numbers, addition, multiplication, and mathematical induction are intuitively clear.
:::

::: paragraph c1-02-035
+++ text
The above example is again a sample of an *inductive proof*, an *inductive algorithm* and an *inductive definition*. The following interesting result is a consequence of this example.
:::

::: theorem c1-02-036 {"label": "gray"}
+++ body
Let $V$ be the set of all $n$-digit codes with the digits $0$ and $1$. The elements of $V$ can always be arranged in a list in such a way that any two consecutive codes in the list differ in exactly one place.
:::

::: proof c1-02-037 {"of": "thm-gray"}
+++ body
Let $a_1a_2\ldots a_n$ be an arbitrary code. We consider the places $i$ at which the value of $a_i$ is $1$. Let these places be $i_1$, $i_2$, $\ldots$, $i_k$. Then we let the code $a_1a_2\ldots a_n$ correspond to the state in which the people $i_1$, $i_2$, $\ldots$, $i_k$ are present in the room. (For example, if $n=7$ and our code is $0010111$, then the places $3$, $5$, $6$ and $7$ are $1$. So we let the code $0010111$ correspond to the state in which the people $3$, $5$, $6$ and $7$ are present in the room.) Thus, if we write down the list of the stages of the presence of people in the room by the method of the above example, and list the corresponding codes, then any two consecutive codes differ in exactly one place, because either one person leaves the room (a place that is $1$ turns into $0$) or one person enters (a place that is $0$ turns into $1$).
:::

::: paragraph c1-02-038
+++ text
For example, if we take the list for three people,
$$\varnothing\to1\to12\to2\to23\to123\to13\to3$$
and write down the corresponding codes, we have
$$000\to100\to110\to010\to011\to111\to101\to001.$$
Note that in our method the last state of the room is always the one in which only person $n$ is present. So the first code is $00\cdots 00$ and the last code is $00\cdots 01$. Hence the last code can be joined to the first one, and we can in fact write the elements of $V$ round a circle and put a sign $\to$ between any two consecutive elements.
:::

::: aside c1-02-039
+++ body
Those who are familiar with graph theory know that the set $V$ is in fact the set of vertices of the [hypercube]{.gls key=hypercube} graph $Q_n$, and what we have seen here proves that it is [Hamiltonian]{.gls key=hamiltonian} (@fig-cube).
:::

::: figure c1-02-040 {"label": "cube", "image": "local:cube"}
+++ caption
The cube $Q_3$: eight three-digit codes, and the cycle that the doorkeeper's list (the thick arrows) makes on it.
+++ alt
A cube with vertices 000 to 111 and a Hamiltonian cycle
:::

::: paragraph c1-02-041
+++ text
The list that we built in this theorem is known today as a [Gray code]{.gls key=gray-code}, after Frank Gray, an engineer at Bell Laboratories, who used it in 1947 to reduce errors in the conversion of analogue signals to digital ones. Today the Gray code is used in rotary encoders, in error correction, and in algorithms that run through all the subsets of a set with the least change.
:::

::: code c1-02-042 {"lang": "python", "runnable": true}
+++ code
def room(n):
    # the list of states of the room, exactly as in the induction step
    if n == 0:
        return [[]]
    L = room(n - 1)
    return L + [S + [n] for S in reversed(L)]

n = 4
states = room(n)
print(" -> ".join("".join(map(str, S)) or "{}" for S in states))
codes = ["".join("1" if i in S else "0" for i in range(1, n + 1)) for S in states]
print(" -> ".join(codes))

# check: every state once, and only one change each time
ok = len(set(codes)) == 2 ** n and all(
    sum(a != b for a, b in zip(codes[i], codes[(i + 1) % len(codes)])) == 1
    for i in range(len(codes)))
print("all", 2 ** n, "states, one change at a time:", ok)
:::

::: lab c1-02-043
+++ title
The Doorkeeper of the Room
+++ body
Choose the number of people. The lab builds the doorkeeper's list and lets the people in or out one by one; the code of zeros and ones for each state is written beside it.
:::

::: paragraph c1-02-044
+++ text
It still does no harm to try out some more examples.
:::

::: aside c1-02-045
+++ body
*Every odd number greater than $1$ is prime!* 😜 For $3$ is prime, $5$ is prime, $7$ is prime, $\ldots$
+++ why_label
Where is the mistake?
+++ why
This is not induction; only the first few cases have been checked, and there is no induction step. The first "domino" that does not fall is $9=3\times3$.
:::

::: example c1-02-046 {"label": "squares"}
+++ body
We have an $n\times n$ square made up of $n^2$ squares of size $1\times1$. How many squares made up of $1\times1$ squares can be found in this square?
+++ sol
Let us first see what happens for $n=3$. In a $3\times3$ square the number of $1\times1$ squares is $9$, the number of $2\times2$ squares is $4$, and the number of $3\times3$ squares is $1$. So the total number of squares is $14$.

Now if we take a $4\times4$ square, how many *new* squares are added? The number of new $1\times1$ squares is $7$. In fact we have one extra column and one extra row, each of which has $4$ new squares, and since one square is common to this row and this column, we have $7$ new squares.

But how can we count the total number of new squares? If for each new small square we count the squares in which it has been used, and add these up (taking care, of course, that no square is counted twice), then we can find the total number of new squares. Let us do this in the general case.

So suppose that we know the number of squares in an $n\times n$ square, and that we want to find the total number of squares in an $(n+1)\times(n+1)$ square. We denote the number of squares at the $n$th stage by $a_n$ and at the $(n+1)$th stage by $a_{n+1}$.

When we turn an $n\times n$ square into an $(n+1)\times(n+1)$ square, one column is added on the right and one row at the bottom. We denote the small squares of the right-hand column, from top to bottom, by $1$, $2$, $\ldots$, $n+1$, and the small squares of the bottom row, from left to right, by $1'$, $2'$, $\ldots$, $(n+1)'$ (@fig-squares). We note that the square $n+1$ is the same as the square $(n+1)'$.

To count the new squares, we observe in how many new squares each of the numbered small squares appears. But to be sure that we do not count any new square twice, for each small square $i$ or $i'$ that we consider, we count only those squares in which it appears in the bottom right-hand corner.

So the square $1$ produces only $1$ new square, the square $2$ gives rise to $2$ new squares, and in the same way the square $n+1$ produces $n+1$ new squares. Likewise, the square $1'$ produces only $1$ new square, the square $2'$ gives rise to $2$ new squares, and the square $n'$ yields $n$ new squares. We note that $(n+1)'$ is the same as $n+1$, whose new squares have already been counted.

Therefore the total number of new squares is
$$(1+2+\cdots+n+(n+1))+(1+2+\cdots+n).$$
But by @exm-sum1 this is equal to
$$2(1+2+\cdots+n)+(n+1)=n(n+1)+(n+1)=(n+1)^2.$$
Hence $a_{n+1}=a_n+(n+1)^2$. This relation defines the value of $a_n$ inductively, and since we know that $a_1=1$, we can find the later values of $a_n$. In fact we have
$$a_n=1^2+2^2+\cdots+n^2.$$
This can be proved by induction. If the above expression for $a_n$ is right, then
$$a_{n+1}=a_n+(n+1)^2=1^2+2^2+\cdots+n^2+(n+1)^2$$
and since the base case is true, the claim holds.
:::

::: figure c1-02-047 {"label": "squares", "image": "local:squares"}
+++ caption
Adding a column and a row to a $3\times3$ square. There are three new squares whose bottom right-hand corner is the cell $3$ (one of them has been coloured).
+++ alt
A four-by-four grid with the new column and row numbered
:::

::: aside c1-02-048
+++ body
Can you count the rectangles in an $n\times m$ rectangle? Do not forget that our motto in this book is: *Count the countables!*
:::

::: code c1-02-049 {"lang": "python", "runnable": true}
+++ code
n = 8      # change the size of the board

squares = sum(1 for size in range(1, n + 1)
                for top in range(n - size + 1)
                for left in range(n - size + 1))
print("squares in", n, "x", n, ":", squares, "  formula:", n * (n + 1) * (2 * n + 1) // 6)

rects = sum(1 for r1 in range(n + 1) for r2 in range(r1 + 1, n + 1)
              for c1 in range(n + 1) for c2 in range(c1 + 1, n + 1))
print("rectangles in", n, "x", n, ":", rects)
:::

::: paragraph c1-02-050
+++ text
The program above counts the squares of an $8\times8$ chessboard one by one and arrives at $204$, which is precisely $1^2+2^2+\cdots+8^2$. It also counts the rectangles; can you predict the number it prints, without a computer?
:::

::: aside c1-02-051
+++ body
The method people use to find $\sum_{i=1}^ni^3$, for example, is to write $\sum_{i=1}^{n+1}i^4$ as $\sum_{i=0}^n(i+1)^4$. This trick can be useful for computing $\sum_{i=1}^ni^k$ inductively.
:::

::: paragraph c1-02-052
+++ text
The value of $a_n$ found in the example above can be given *explicitly*. See the next example.
:::

::: example c1-02-053 {"label": "sum2"}
+++ body
Prove that for every natural number $n$ we have
$$1^2+2^2+\cdots+n^2=\frac{n(n+1)(2n+1)}6.$$
+++ sol
We call the above statement $P(n)$ and assume that $P(n)$ holds (induction hypothesis). Then we have
$$\begin{aligned}
1^2+2^2+\cdots+n^2+(n+1)^2&=\frac{n(n+1)(2n+1)}6+(n+1)^2\\
&=\frac{(n+1)\bigl(n(2n+1)+6(n+1)\bigr)}6\\
&=\frac{(n+1)(2n^2+7n+6)}6\\
&=\frac{(n+1)(n+2)(2n+3)}6\\
&=\frac{(n+1)\bigl((n+1)+1\bigr)\bigl(2(n+1)+1\bigr)}6,
\end{aligned}$$
and this is precisely $P(n+1)$. So the induction step has been taken. Now it is obvious that $P(1)$ is true too (base case), and so the claim holds.
:::

::: paragraph c1-02-054
+++ text
The trouble with the above method is that we can prove a statement by induction only if we know what the statement is. For example, if the next question is what the value of
$$1^3+2^3+\cdots+n^3$$
is, we cannot answer it by the above method. But if the claim is stated as follows, it can be proved by induction.
:::

::: example c1-02-055 {"label": "sum3"}
+++ body
Prove that for every natural number $n$ we have
$$1^3+2^3+\cdots+n^3=\left(\frac{n(n+1)}2\right)^2=(1+2+\cdots+n)^2.$$
+++ sol
It would be no bad thing for you to do this one yourself, as an exercise. By now you should find that you are able to do it.
:::

::: paragraph c1-02-056
+++ text
A computer cannot prove a statement for *all* $n$ in our place, but it can help us to find the statement. The following program computes the sums $1^k+2^k+\cdots+n^k$ for several values of $n$ and, with the SymPy library, finds the polynomial that passes through these points. This polynomial is only a *conjecture*; proving it is the job of induction.
:::

::: code c1-02-057 {"lang": "python", "runnable": true}
+++ code
from sympy import symbols, interpolate, factor

k = 3          # change the power
n = symbols("n")
points = [(m, sum(i ** k for i in range(1, m + 1))) for m in range(1, k + 3)]
guess = factor(interpolate(points, n))
print("1^%d + ... + n^%d  =?" % (k, k), guess)
print("checked up to 200:",
      all(guess.subs(n, m) == sum(i ** k for i in range(1, m + 1)) for m in range(1, 201)))
:::

::: paragraph c1-02-058
+++ text
There are so many interesting examples of induction that it would be a pity to leave them untold.
:::

::: aside c1-02-059
+++ body
Be careful! There is no need to carry out this problem in practice. It is quite enough to think about it in theory! 😬
:::

::: example c1-02-060 {"label": "josephus"}
+++ title
The Josephus problem
+++ body
$n$ people are sitting round a circular table. They belong to a secret society, and they have found out that there is a traitor among them who has betrayed the society. So they all come to the conclusion that they must kill themselves! But since it is not clear who the traitor is, they agree that the ceremony of suicide should follow a definite rule. They number the people round the table in order, clockwise, from $1$ to $n$. It is agreed to begin with person number $2$. This person commits suicide, and the next one remains. Then the fourth person commits suicide, and the fifth remains. They go on in this way, each time doing away with every other person among those who remain. The question is how the number of the person who remains at the end is related to $n$.
+++ sol
To make the problem clear, let us examine the case $n=13$ together (@fig-josephus).

In the first round the people $2$, $4$, $6$, $8$, $10$ and $12$ are eliminated. Now the next person to be eliminated is number $1$. But the next person still alive is number $3$, and after him number $5$; and since it was agreed that every other person *among those who remain* should be eliminated, after $1$ it is the turn of $5$. In this way, after $5$ it is the turn of $9$, and after that the turn of $13$.

Now the people $3$, $7$ and $11$ remain. So after $13$ it is the turn of $7$, and after that the turn of $3$. Hence the person who remains at the end is number $11$.

If we denote the number of the person who remains at the end by $J_n$, then by a simple calculation we can find the first few values of $J_n$. For example, the first $15$ values of $J_n$ are

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $J_n$ | $1$ | $1$ | $3$ | $1$ | $3$ | $5$ | $7$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ | $13$ | $15$ |

What first strikes the eye is that $J_{2^m}=1$. We prove this conjecture by induction.

Suppose that $J_{2^m}=1$ (induction hypothesis). Now if $2^{m+1}$ people are sitting round the table, then in the first round the even numbers are eliminated, and so half of the people, those with odd numbers, remain. So after the first round we have $2^m$ people at the table, and we are back at the place where we started. But by the induction hypothesis, if there are $2^m$ people at the table, the first person at the table remains. So if we continue, the first person must remain. Thus the induction step has been taken. Moreover, it is obvious that if we have $1$ person, then the first person remains (base case). So we have proved by induction that $J_{2^m}=1$.

Now we solve the problem in the general case. Suppose that $n$ people are sitting round the table. We can write $n=2^m+k$ where $0\leqslant k<2^m$, that is, $m$ has the largest possible value (for example, for $n=13$ we can write $13=2^3+5$, that is, $m=3$ and $k=5$). Now we eliminate $k$ people. In this way the numbers $2$, $4$, $\ldots$, $2k$ are crossed out, and we have not yet reached the next round of the table, since $2k<n$. So the number of people remaining at the table is $n-k=2^m$, and we are at a place where, from our point of view, the first person is number $2k+1$. But by what we proved above, whenever there are $2^m$ people at the table, the first person (who from our point of view is number $2k+1$) will remain at the end. So we can say that $J_{2^m+k}=2k+1$.
+++ voice
Guessing, before proving
:::

::: figure c1-02-061 {"label": "josephus", "image": "local:josephus"}
+++ caption
The Josephus problem for $n=13$. The small number beside each person is the turn at which he is eliminated; person $11$ remains.
+++ alt
Thirteen people round a table with the order of elimination
:::

::: aside c1-02-062
+++ body
Do you know a method by which you can guess the inductive statement you are after? Perhaps it is not a bad idea to take the first few steps of the problem in order to find an inductive statement. The computer is a good assistant in this: the following program computes the first hundred values of $J_n$ in a few milliseconds.
:::

::: history c1-02-063
+++ body
This problem is named after Flavius Josephus, a Jewish historian of the first century AD. In his book *The Jewish War* he relates that in the siege of the town of Jotapata he was hiding in a cave with forty comrades, and they drew lots to be killed one by one; Josephus and one other man were the last survivors, and they surrendered to the Romans. The mathematical form of the problem took shape much later.
:::

::: theorem c1-02-064 {"label": "josephus"}
+++ body
Let $c_mc_{m-1}\ldots c_0$ be the representation of $n$ in base $2$, and let $J_n$ be the number of the person who remains at the end in the Josephus problem. Then the representation of $J_n$ in base $2$ is $c_{m-1}\ldots c_0c_m$.

(For example, since $1101$ is the representation of $13$ in base $2$, by the theorem, to compute $J_{13}$ we must take the digit $1$ from the left of this number and carry it to the right. So $1011$ is the representation of $J_{13}$ in base $2$, that is, $J_{13}=11$.)
:::

::: aside c1-02-065
+++ body
If you know nothing about bases, pass over this theorem with an easy mind. You are not supposed to learn everything on your first journey through the book. But do not forget that some day you will have to come back to this theorem. So why should that day not be today?
:::

::: proof c1-02-066 {"of": "thm-josephus"}
+++ body
Since $c_mc_{m-1}\ldots c_0$ is the representation of $n$ in base $2$, $c_m$ is certainly $1$, and in fact $n=2^m+k$ where the representation of $k$ in base $2$ is $c_{m-1}\ldots c_0$. Now, by what was said in the example above, we have $J_n=2k+1$. But if $c_{m-1}\ldots c_0$ is the representation of $k$ in base $2$, then the representation of $2k$ is $c_{m-1}\ldots c_00$, and so the representation of $2k+1$ is $c_{m-1}\ldots c_01$. But, as we explained, $c_m=1$, and so $c_{m-1}\ldots c_01=c_{m-1}\ldots c_0c_m$.
:::

::: code c1-02-067 {"lang": "python", "runnable": true}
+++ code
def josephus(n, q=2):
    # simulate the eliminations
    people, i, order = list(range(1, n + 1)), 0, []
    while len(people) > 1:
        i = (i + q - 1) % len(people)
        order.append(people.pop(i))
    return order, people[0]

n = 13                       # change the number of people
order, last = josephus(n)
print("order:", order, " survivor:", last)

rotate = lambda n: int(bin(n)[3:] + "1", 2)     # carry the first binary digit to the end
print("J_1..J_32:", [josephus(m)[1] for m in range(1, 33)])
print("binary rule correct for n < 5000:",
      all(josephus(m)[1] == rotate(m) for m in range(1, 5000)))
:::

::: lab c1-02-068
+++ title
The Josephus Problem
+++ body
Choose the number of people $n$ and the elimination step $q$ (in the text $q=2$). The people are eliminated one by one, and at the end the survivor and the binary representations of $n$ and $J_n$ are shown.
:::

::: paragraph c1-02-069
+++ text
The Josephus problem has interesting generalisations. For example, instead of eliminating every other person (that is, the second, the fourth, the sixth, $\ldots$), we can cross out every $q$th person (that is, the $q$th, the $2q$th, the $3q$th, $\ldots$). Also, instead of determining only the last person, we can determine the last but one, or the $\ell$th from the end. The solution of these problems again rests on mathematical induction; for the sake of brevity we leave them out. As a good exercise, you may think about questions of this kind.
:::

::: person c1-02-070 {"image": "local:catalan.jpg"}
+++ name
Eugène Charles Catalan
+++ latin
Eugène Charles Catalan
+++ years
1814–1894
+++ bio
A French and Belgian mathematician who taught in Liège. The Catalan numbers are named after him. Catalan is famous not only for his beautiful problem but also for an important conjecture that he put forward in 1844. This conjecture says that the only consecutive natural numbers that are perfect powers of natural numbers are $8$ and $9$. In other words, the equation $x^n-y^m=1$, with $n$ and $m$ natural numbers greater than $1$, has only one solution in natural numbers: $3^2-2^3=1$. The conjecture was finally proved in 2002 by Preda Mihăilescu.
:::

::: example c1-02-071 {"label": "catalan"}
+++ title
Catalan's problem
+++ body
We have $n$ variables $a_1$, $a_2$, $\ldots$, $a_n$. We want to multiply these variables together. To show the multiplications we must put in brackets, because in each multiplication only two numbers or two expressions can be multiplied together. In how many ways can the brackets be put in? (The order in which the variables are written matters.)
+++ sol
To make the problem clear, we examine the case $n=3$. If we have three variables $a_1$, $a_2$ and $a_3$, we can write the following:
$$\begin{aligned}
&(a_1\cdot a_2)\cdot a_3, && a_1\cdot(a_2\cdot a_3),\\
&(a_1\cdot a_3)\cdot a_2, && a_1\cdot(a_3\cdot a_2),\\
&(a_2\cdot a_1)\cdot a_3, && a_2\cdot(a_1\cdot a_3),\\
&(a_2\cdot a_3)\cdot a_1, && a_2\cdot(a_3\cdot a_1),\\
&(a_3\cdot a_1)\cdot a_2, && a_3\cdot(a_1\cdot a_2),\\
&(a_3\cdot a_2)\cdot a_1, && a_3\cdot(a_2\cdot a_1).
\end{aligned}$$
Now if a new variable $a_4$ is added, how many new bracketings arise? In general, one may ask: if we have the list of all the possible bracketings for $n$ variables, how many new bracketings do we get by adding the variable $a_{n+1}$? This question can also be put as follows:

*How many new expressions in the $(n+1)$th list can be made from each of the expressions appearing in the $n$th list?*

We take one of the expressions appearing in the $n$th list and denote it by $R$. A simple thing we can do to add $a_{n+1}$ is to put $a_{n+1}$ at the beginning or at the end of $R$; that is, to write the two expressions $a_{n+1}\cdot(R)$ and $(R)\cdot a_{n+1}$. But other new expressions can be made from the same $R$, because we can *insert* $a_{n+1}$ among the multiplications that appear in $R$. For this purpose we take one of the multiplications appearing in $R$. Suppose, say, that this multiplication stands between the two expressions $S$ and $T$, with $S$ to the left of $T$. ($S$ and $T$ may be two variables, or expressions composed of variables. For example, if $R$ is $((a_1\cdot a_3)\cdot a_2)\cdot a_4$ and we look at the second multiplication, this multiplication is between the expression $S=a_1\cdot a_3$ and the variable $T=a_2$.) Now we can insert $a_{n+1}$ in the following four ways:
$$(a_{n+1}\cdot S)\cdot T,\quad (S\cdot a_{n+1})\cdot T,\quad S\cdot(a_{n+1}\cdot T),\quad S\cdot(T\cdot a_{n+1}).$$
So from each multiplication appearing in $R$ we can make $4$ new expressions. Since $n-1$ multiplications appear in $R$, we may say that altogether $2+4(n-1)$ new expressions are made from $R$. This is true for every $R$ in the $n$th list. (Why is no expression made twice? If we delete $a_{n+1}$ from an expression in the $(n+1)$th list, then both $R$ and the place of the insertion are uniquely determined.) So if we denote the number of expressions in the $n$th list by $O_n$, we have
$$O_{n+1}=(2+4(n-1))O_n=2(2n-1)O_n.$$
Thus the value of $O_n$ is determined inductively, and since $O_1$ is trivially $1$, the later values can be found.
:::

::: paragraph c1-02-072
+++ text
We can also give the value of $O_n$ *explicitly*. Before that, look at an inductive definition.
:::

::: definition c1-02-073 {"label": "factorial"}
+++ body
Let $n$ be a natural number. The [factorial]{.gls key=factorial} of $n$, denoted by $n!$, is defined inductively by
$$1!=1,\qquad (n+1)!=(n+1)\cdot n!$$
Moreover, we agree that $0!=1$.
:::

::: theorem c1-02-074 {"label": "catalan"}
+++ body
Let $O_n$ be the number of different bracketings for multiplying the $n$ variables $a_1$, $a_2$, $\ldots$, $a_n$. Then
$$O_n=\frac{(2n-2)!}{(n-1)!}.$$
:::

::: proof c1-02-075 {"of": "thm-catalan"}
+++ body
We proceed by induction. Suppose that the claim holds for $n$ (induction hypothesis). For $n+1$, by what was proved in the example above, we have
$$\begin{aligned}
O_{n+1}&=2(2n-1)O_n=2(2n-1)\frac{(2n-2)!}{(n-1)!}\\
&=\frac{2n(2n-1)}n\cdot\frac{(2n-2)!}{(n-1)!}=\frac{(2n)\cdot(2n-1)\cdot(2n-2)!}{n\cdot(n-1)!}\\
&=\frac{(2n)!}{n!}=\frac{(2(n+1)-2)!}{((n+1)-1)!}.
\end{aligned}$$
So the claim holds for $n+1$ too, and thus we have taken the induction step. It is obvious that $O_1=1=\frac{(2-2)!}{(1-1)!}$ (base case). Hence the claim holds.
:::

::: aside c1-02-076
+++ body
Consider a train with carriages $1$, $2$, $\ldots$, $n$. To the left of the track there is a tunnel which is a dead end; the train can go into it head first and come out of it tail first, and so get back on the main line. We can decide how many carriages go into the tunnel. Which orders of the carriages can we have at the exit? This question is related to Catalan's problem.
:::

::: paragraph c1-02-077
+++ text
If we keep the order of the variables fixed, that is, if we count only the bracketings of $a_1\cdot a_2\cdots a_n$, we must divide $O_n$ by the number of orders of the $n$ variables, that is, by $n!$, and we arrive at
$$\frac{O_n}{n!}=\frac{(2n-2)!}{n!\,(n-1)!}=1,\ 1,\ 2,\ 5,\ 14,\ 42,\ \ldots$$
These are the [Catalan numbers]{.gls key=catalan}, which we shall meet again and again in the later chapters. The following program really builds all the bracketings and counts them.
:::

::: code c1-02-078 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations
from math import factorial

def brackets(items):
    # all the bracketings in a fixed order
    if len(items) == 1:
        return [items[0]]
    out = []
    for i in range(1, len(items)):
        for L in brackets(items[:i]):
            for R in brackets(items[i:]):
                out.append("(" + L + "·" + R + ")")
    return out

print(brackets(["a1", "a2", "a3"]))
for n in range(1, 8):
    names = ["a%d" % i for i in range(1, n + 1)]
    O = sum(len(brackets(list(p))) for p in permutations(names))
    print(n, O, factorial(2 * n - 2) // factorial(n - 1), len(brackets(names)))
:::

::: aside c1-02-079
+++ body
*All horses are the same colour!* 😜
+++ why_label
Where is the mistake?
+++ why
The two groups $\{H_1,\ldots,H_n\}$ and $\{H_2,\ldots,H_{n+1}\}$ have a horse in common only when $n\geqslant2$. In passing from $n=1$ to $n=2$, the groups are $\{H_1\}$ and $\{H_2\}$, and they have no horse in common. One domino fails to knock over the next, and the whole chain breaks down at this very point.
+++ more_label
Proof
+++ more
Let $P(n)$ be the statement that any $n$ horses are the same colour. If $P(n)$ holds and we take any $n+1$ horses, then by the induction hypothesis the horses $H_1$, $H_2$, $\ldots$, $H_n$ are the same colour, and so are the horses $H_2$, $H_3$, $\ldots$ and $H_{n+1}$. But these two groups of $n$ horses cannot be of two different colours. So all the $n+1$ horses considered are of one colour. For $n=1$ the claim is trivially true.
:::

::: paragraph c1-02-080
+++ text
We shall return to the problems we have examined in this section, but for the moment we bring the discussion to an end here. It is no bad thing to see some other manifestations of induction as well.
:::

## c1-03 | 1.3 | The First Few Pupils in the Queue Refuse the Exam!

::: aside c1-03-000
+++ body
The first $m-1$ dominoes are stuck so firmly in their places that no knock can move them. There is no way out: we have to knock the $m$th domino.
:::

::: paragraph c1-03-001
+++ text
It sometimes happens in inductive proofs that the induction step can be taken but the base case cannot be proved. This is like the situation where every pupil promises to take the exam if the person before him takes it, but however hard we try, we cannot persuade the first person to take the exam.
:::

::: paragraph c1-03-002
+++ text
In such a situation we can give up on the first person and persuade the second person to take the exam. The second person may also refuse, and we may have to turn to the third. In any case, if the persons numbered $1$, $2$, $\ldots$, $m-1$ refuse and the $m$th person agrees to take the exam, then from the $m$th person onwards they are all obliged (according to the promise they have given) to take the exam.
:::

::: paragraph c1-03-003
+++ text
So we are faced with a new form of induction.
:::

::: principle c1-03-004 {"label": "induction-m"}
+++ title
The principle of mathematical induction starting from $m$
+++ body
Let $P(n)$ be a statement about the natural number $n$. If we can prove that for every $n\geqslant m$ the truth of $P(n)$ implies the truth of $P(n+1)$, and if moreover we can prove that $P(m)$ is true, then the statement $P(n)$ is true for every natural number $n$ with $n\geqslant m$.
:::

::: paragraph c1-03-005
+++ text
In mathematical language one may say that
$$\forall n\geqslant m\ \ \bigl(P(n)\Longrightarrow P(n+1)\bigr),\qquad P(m)$$
implies the truth of $P(n)$ for every $n$ with $n\geqslant m$.
:::

::: paragraph c1-03-006
+++ text
See the following very simple example.
:::

::: example c1-03-007 {"label": "2n-n2"}
+++ body
Prove that for every $n\geqslant5$ we have $2^n>n^2$.
+++ sol
Suppose that $2^n>n^2$ (induction hypothesis). Then, if $n\geqslant5$,
$$2^{n+1}=2\cdot2^n>2n^2\geqslant(n+1)^2\qquad(\text{induction claim})$$
(the last inequality is equivalent to $n^2\geqslant2n+1$, which is true for $n\geqslant3$). But we see that the base case runs into trouble for $n=2,3,4$: $2^2=2^2$, $2^3<3^2$ and $2^4=4^2$. Since the claim is true for $n=5$ ($32>25$), we conclude that the claim is true for every $n\geqslant5$.
:::

::: paragraph c1-03-008
+++ text
But if the claim of the problem is not specified, the problem becomes a little harder, because we ourselves have to investigate and find the desired $m$. See the following example.
:::

::: example c1-03-009 {"label": "gossip"}
+++ title
The gossip problem
+++ body
$n$ people called $1$, $2$, $\ldots$, $n$ are in their own homes. Each of them knows a piece of news of which the others know nothing. Everyone has a telephone at home and can pass on his news to any of the other people. When two people $i$ and $j$ talk to each other on the telephone, $i$ tells $j$ all the news he has, and $j$ also tells $i$ all the news he knows. Give an algorithm by which these people can tell one another all the news.
+++ sol
Let us first examine the case $n=3$ (it is not clear whether $m=3$ is really a good start for the induction). In this case $1$ and $2$ exchange their news. Then $1$ calls $3$, tells $3$ his own news and that of $2$ (which he now knows), and gets the news of $3$ in return. Now if $1$ and $2$ call each other again, $2$ can get the news of $3$ from $1$. So with three calls the news is spread among all of them.

What should we do for $4$ people? With a little thought one can see that if $1$ calls $2$, then $3$ calls $4$, after that $1$ calls $3$, and finally $2$ calls $4$, all the news is spread.

But can we see an induction step in this (from $3$ people to $4$)? There does not seem to be any connection between the two methods given for $3$ people and for $4$ people.

Now let us see, in general, what new calls have to be considered when one person joins a company of $n$ people. Suppose that the way of calling for $n$ people is known (induction hypothesis) and that one person, numbered $n+1$, joins this company.

First, person $n+1$ calls person $1$ and gives him his news. Then the people $1$ to $n$ call one another in the way they know by the induction hypothesis, and the news is spread. We note that in this way the news of $n+1$ will also be spread among the people $1$ to $n$. Now $1$ calls $n+1$ and gives him all the news of the other $n$ people. Thus, with two extra calls, everybody comes to know all the news (induction claim).

But why did we not need two extra calls to get from the case $n=3$ to the case $n=4$?

So we may say that for every $n\geqslant 4$ we can get from the $n$th stage to the $(n+1)$th with two extra calls. Now we claim that for every $n\geqslant4$ the job can be done with $2n-4$ calls. We prove this claim by induction.

Suppose that $2n-4$ calls are enough at the $n$th stage. By what has been said, at the $(n+1)$th stage we need two more calls, and so the news is spread with $$2n-4+2=2(n+1)-4$$ calls (induction claim). Hence the induction step has been taken, and since for $n=4$ the number of calls is $4=2n-4$ (base case), the claim holds.
+++ voice
When the start of the induction has to be searched for
:::

::: aside c1-03-010
+++ body
Can you prove that $2n-4$ is the least number of calls needed? You have already seen an example of this in the proof that $2^n-1$ is the minimum in the problem of the Tower of Hanoi. (A warning: this one is much harder! See below.)
:::

::: history c1-03-011
+++ body
This problem became famous in the 1970s as the *gossip problem* or the *telephone problem*. That $2n-4$ calls really are the least possible number for $n\geqslant4$ was proved independently by several groups in 1971 and 1972; among them Tijdeman, and Baker and Shostak.
:::

::: paragraph c1-03-012
+++ text
For small $n$ a computer can find the least number of calls by searching through all the states. The following program, besides building the list of calls of the inductive algorithm and checking it, finds this least number for $n\leqslant6$: $1,3,4,6,8$ for $n=2,\ldots,6$. So, at least for these $n\geqslant4$, one cannot do better than our algorithm.
:::

::: code c1-03-013 {"lang": "python", "runnable": true}
+++ code
from collections import deque
from itertools import combinations

def calls(n):
    # the calls of the inductive algorithm
    if n == 4:
        return [(1, 2), (3, 4), (1, 3), (2, 4)]
    return [(n, 1)] + calls(n - 1) + [(1, n)]

def everybody_knows(n, plan):
    know = {i: {i} for i in range(1, n + 1)}
    for i, j in plan:
        know[i] = know[j] = know[i] | know[j]
    return all(len(k) == n for k in know.values())

n = 7                               # change the number of people (at least 4)
plan = calls(n)
print(len(plan), "calls:", plan, "  works:", everybody_knows(n, plan))

def fewest(n):                      # breadth-first search over all the states of knowledge
    full, start = (1 << n) - 1, tuple(1 << i for i in range(n))
    dist, q = {start: 0}, deque([start])
    while q:
        s = q.popleft()
        if all(x == full for x in s):
            return dist[s]
        for i, j in combinations(range(n), 2):
            t = list(s); t[i] = t[j] = s[i] | s[j]; t = tuple(t)
            if t not in dist:
                dist[t] = dist[s] + 1; q.append(t)

print([fewest(m) for m in range(2, 7)])
:::

::: paragraph c1-03-014
+++ text
As we saw, the difficulty of the problem was that the pattern in the induction step is right from $4$ people onwards, and if we busy ourselves with solving the first three problems we may fail to see this pattern. The next problem is difficult in two respects: first, the claim is not specified, and second, two natural variables appear in the problem, and at first sight one cannot decide on which of the variables induction may be useful.
:::

::: aside c1-03-015
+++ body
As a harder example, try to find the first $m$ for which $m!$ lies between $(\frac{m}3)^m$ and $(\frac{m}2)^m$. Then try to prove, with an inductive argument, that for every $n\geqslant m$ too, $n!$ lies between $(\frac{n}3)^n$ and $(\frac{n}2)^n$.
:::

::: example c1-03-016 {"label": "bowls"}
+++ title
The chocolates and the bowls
+++ body
We have $m$ bowls, in each of which we have put some chocolates. The total number of chocolates is $n$. Some of the bowls may be empty, and the numbers of chocolates in the bowls are not necessarily equal. We want to play a game with these chocolates. The game is that at each step we may take one chocolate from each of two different bowls and put these two chocolates into some **other** bowl. Can all the chocolates be gathered into one bowl?
+++ sol
Let us examine a simple example as a sample. Suppose that we have $m=8$ bowls and have put $n=22$ chocolates in them as follows.
$$1\quad 7\quad 0\quad 5\quad 2\quad 6\quad 0\quad 1$$
The following steps can be carried out (some of the rows are the result of several moves in succession; the lab at the end of this section shows all the moves one by one).

| | | | | | | | |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $0$ | $0$ | $6$ | $2$ | $5$ | $0$ | $9$ | $0$ |
| $0$ | $0$ | $5$ | $1$ | $5$ | $0$ | $11$ | $0$ |
| $0$ | $0$ | $0$ | $1$ | $0$ | $0$ | $21$ | $0$ |
| $0$ | $0$ | $0$ | $0$ | $0$ | $2$ | $20$ | $0$ |
| $0$ | $0$ | $0$ | $0$ | $2$ | $1$ | $19$ | $0$ |
| $0$ | $0$ | $0$ | $2$ | $2$ | $0$ | $18$ | $0$ |
| $0$ | $0$ | $0$ | $1$ | $1$ | $0$ | $20$ | $0$ |
| $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $22$ | $0$ |

Is there some general trick in this? And can the job be done at all for every number of bowls and every number of chocolates?

If we want to solve the problem inductively, we must first decide whether to apply induction to the number of bowls (that is, $m$) or to the number of chocolates (that is, $n$). In other words, we must see whether it is easier to add a bowl or a chocolate.

By adding a bowl, the number of chocolates may change a great deal. So it seems simpler to add a chocolate. Hence we call the claim of the problem $P(n)$ and take the number of bowls to be arbitrary.

Suppose that gathering all the chocolates into one bowl is possible when we have $n$ chocolates (induction hypothesis). Now suppose that one extra chocolate *has been put* in one of the bowls. (Notice that we do not say that *we have put* another chocolate in one of the bowls, because if the placing of the chocolates were up to us, we could have put all of them in one bowl from the beginning and set our minds at rest! So we know nothing about where this new chocolate is.) We mark this new chocolate with a sign $*$ and, taking no notice of it, gather all the other chocolates into one bowl by the induction hypothesis. If $*$ is in the very bowl in which we have gathered all the chocolates, nothing remains to be proved; but if the $n$ other chocolates are in one bowl and $*$ is in another, we proceed as follows:

| | | | |
|:-:|:-:|:-:|:-:|
| $0$ | $0$ | $1$ | $n$ |
| $0$ | $2$ | $0$ | $n-1$ |
| $2$ | $1$ | $0$ | $n-2$ |
| $2$ | $0$ | $2$ | $n-3$ |
| $1$ | $0$ | $1$ | $n-1$ |
| $0$ | $0$ | $0$ | $n+1$ |

Notice that this method is valid only if we have at least four bowls; and since we come across $n-3$ in the above steps, $n-3$ must be greater than or equal to $0$, and so $n+1$ must be at least four.

In short, if we have at least four bowls and at least four chocolates, we can gather the $n+1$ given chocolates into one bowl (induction claim). By examining the different cases of $n=4$ chocolates and $m\geqslant4$ bowls, one can easily show that the claim holds in this case (base case). So, for at least four bowls and at least four chocolates, the chocolates can be gathered into one bowl.

But we have not yet shown that the claim is false for fewer than four bowls or fewer than four chocolates. All that can be said is that our inductive process gives no result there. In fact we need a *counterexample*: an example which shows that the claim is simply not true in this case.

If we have three chocolates and put one of them in one bowl and the other two in another bowl, then, whatever the number of bowls, we *cannot* gather the chocolates into one bowl (this is a counterexample for the case $n<4$).

Also if, for example, we have six chocolates and put one in one bowl, two in another bowl and the other three in yet another, then with three bowls we cannot gather the chocolates into one bowl (this is a counterexample for the case $m<4$).
:::

::: aside c1-03-017
+++ body
After this game has been played, surely nobody will have the heart even to look at these chocolates! 🤢
:::

::: aside c1-03-018
+++ body
*Every human being is bald!* 😜
+++ why_label
Where is the mistake?
+++ why
"Bald" is a vague property and has no sharp boundary. The step "one more hair does not save anyone from baldness" seems acceptable for each single $n$, but for a well-defined mathematical property it cannot be true for *all* $n$. This is the *paradox of the heap* (sorites), known since ancient Greece.
+++ more_label
Proof
+++ more
Let $P(n)$ be the statement that every human being with $n$ hairs is bald. If $P(n)$ is true and we consider a person with $n+1$ hairs, then, since he would be bald if he had $n$ hairs, and since one more hair does not save him from being bald, we can conclude that with $n+1$ hairs he is bald too. It is also obvious that anyone with a single hair is bald.
:::

::: paragraph c1-03-019
+++ text
Why is the job impossible with three bowls and $1$, $2$ and $3$ chocolates? In each move one is taken from each of two bowls and two are added to the third. If we look at the remainders on division by $3$, then $+2$ and $-1$ are the same; so in each move, with three bowls, the remainder of *all three* bowls goes down by one, and the differences of the remainders never change. At the beginning the remainders are $1,2,0$ and no two of them are equal, but in the final position $(0,0,6)$ two bowls have equal remainders. A quantity like this, which does not change in the course of the game, is called an *invariant*, and we shall use invariants many times in the later chapters.
:::

::: paragraph c1-03-020
+++ text
For every arrangement of chocolates that you enter, the lab below finds the shortest sequence of moves by searching through all the states, or announces that the job is impossible. The Python program after it checks the claim of the example for all arrangements with at most $5$ bowls and $9$ chocolates.
:::

::: lab c1-03-021
+++ title
The Chocolates and the Bowls
+++ body
Enter the number of chocolates in each bowl, separated by spaces (for example "1 7 0 5 2 6 0 1"). The lab shows the shortest way of gathering all the chocolates into one bowl.
:::

::: code c1-03-022 {"lang": "python", "runnable": true}
+++ code
from collections import deque
from itertools import combinations

def solve(bowls):
    # the shortest sequence of moves
    start, m = tuple(bowls), len(bowls)
    prev, q = {start: None}, deque([start])
    while q:
        s = q.popleft()
        if sum(1 for x in s if x) <= 1:
            path = []
            while s is not None:
                path.append(s); s = prev[s]
            return path[::-1]
        for i, j in combinations(range(m), 2):
            if s[i] and s[j]:
                for k in range(m):
                    if k != i and k != j:
                        t = list(s); t[i] -= 1; t[j] -= 1; t[k] += 2; t = tuple(t)
                        if t not in prev:
                            prev[t] = s; q.append(t)
    return None

path = solve([1, 7, 0, 5, 2, 6, 0, 1])          # write any arrangement you like
print(len(path) - 1, "moves")
for row in path:
    print(*row)

def all_configs(n, m):
    if m == 1:
        yield (n,); return
    for a in range(n + 1):
        for rest in all_configs(n - a, m - 1):
            yield (a,) + rest

for m in range(3, 6):
    print("m =", m, [n for n in range(1, 10)
                     if all(solve(c) for c in set(tuple(sorted(c)) for c in all_configs(n, m)))])
:::

::: paragraph c1-03-023
+++ text
The last lines of the output print, for each $m$, those numbers $n\leqslant9$ for which *all* arrangements of $n$ chocolates in $m$ bowls can be gathered. For $m\geqslant4$ only $n=3$ is missing from the list, exactly the one we proved in the example (for $n=1$ and $n=2$ the job is possible too, although our induction did not cover them). For $m=3$ the numbers $3$, $6$ and $9$ are missing; can you explain why, with the invariant of remainders on division by $3$?
:::

::: paragraph c1-03-024
+++ text
These examples show that if the trick of induction runs into trouble in proving a problem, we should not lose hope. Perhaps a few steps later we shall find an inductive pattern and be able to give a proof from that step onwards. We shall meet this trick again in solving problems. What matters is that the more varied our tools for proving results are, the more complicated the results we can prove.
:::

## c1-04 | 1.4 | If Everyone Before Me Takes the Exam...

::: aside c1-04-000
+++ body
Which is easier: to be given only a nail, a board and a hammer and be asked to drive the nail into the board, or to have a fully equipped carpenter's workshop put at your disposal for driving the nail into the board?
:::

::: paragraph c1-04-001
+++ text
Suppose that this time each of the pupils in the class promises to take the exam only if *all* the people before him take it. What should be done in this case so that everyone is obliged to take the exam?
:::

::: paragraph c1-04-002
+++ text
Clearly, this time too it is enough to make the first person take the exam. Then, since the only one standing in the queue before the second person is the first person, the second person must take the exam too. Likewise, now that the first and second persons are taking the exam, the third person must take it as well, because all the people standing in the queue before him have agreed to take it. And in the same way all the people in the queue will take the exam.
:::

::: paragraph c1-04-003
+++ text
More precisely:
:::

::: principle c1-04-004 {"label": "strong"}
+++ title
The principle of [strong mathematical induction]{.gls key=strong-induction}
+++ body
Let $P(n)$ be a statement about the natural number $n$. If we can prove that the truth of $P(1)$, $P(2)$, $\ldots$ and $P(n)$ implies the truth of $P(n+1)$, and if moreover we can prove that $P(1)$ is true, then the statement $P(n)$ is true for every natural number $n$.
+++ voice
Why "strong"?
:::

::: paragraph c1-04-005
+++ text
(We note that this principle is another form of the principle of mathematical induction and is easily *proved* from it. You can do this as a simple exercise.)
:::

::: paragraph c1-04-006
+++ text
At first it may seem that the matter has not changed, but it should be noted that in this kind of induction we try to prove the induction claim from stronger assumptions.
:::

::: paragraph c1-04-007
+++ text
On the other hand, when we face a problem that has several assumptions, the question of which assumption is to be used in which part of the argument may make the solution harder.
:::

::: paragraph c1-04-008
+++ text
In any case, what has caused this kind of induction to be called *strong* is that we have a stronger assumption at our disposal for reaching the claim. Let us experience this strength by examining a few results. We note that in strong induction too the induction may start from a number other than $1$, and so one can also use *strong induction starting from $m$* in solving problems.
:::

::: aside c1-04-009
+++ body
Using strong induction, try to show that the factorisation mentioned in the next theorem is always unique.
:::

::: theorem c1-04-010 {"label": "primes"}
+++ body
Every natural number greater than $1$ is a product of prime numbers.
:::

::: proof c1-04-011 {"of": "thm-primes"}
+++ body
Let $P(n)$ be the statement that $n$ can be written as a product of prime numbers.

We prove this statement for every $n\geqslant2$. Suppose that $P(2)$, $\ldots$, $P(n)$ are true (strong induction hypothesis). We consider the number $n+1$. If $n+1$ is prime, then $P(n+1)$ is clearly true; but if $n+1$ is not prime, then it can be written as $ab$ with $2\leqslant a,b\leqslant n$. Now, by the strong induction hypothesis, we know that $P(a)$ and $P(b)$ are true, that is, $a$ and $b$ are products of prime numbers, and hence so is $n+1=ab$ (induction claim).

On the other hand, since $2$ is a prime number, we conclude that $P(2)$ is trivially true. So $P(n)$ holds for every $n\geqslant2$.
:::

::: paragraph c1-04-012
+++ text
This proof is in fact an algorithm: to factorise $n$, find a divisor $a$ and repeat *the same thing* for $a$ and for $n/a$. The following program is this very proof translated into Python.
:::

::: code c1-04-013 {"lang": "python", "runnable": true}
+++ code
def factor(n):
    # the very proof of the theorem: strong induction
    for a in range(2, int(n ** 0.5) + 1):
        if n % a == 0:
            return factor(a) + factor(n // a)
    return [n]                      # n is prime

n = 1386                            # any number you like
print(n, "=", " x ".join(map(str, factor(n))))
print([(m, factor(m)) for m in range(2, 21)])
:::

::: paragraph c1-04-014
+++ text
Strong induction may also appear in solving algorithmic problems. When we solve a problem with an inductive algorithm of the strong kind, we are in fact helped by the problem having been solved in some or all of the previous cases. See the following example.
:::

::: example c1-04-015 {"label": "tetris"}
+++ title
Little Tetris
+++ body
Using rectangles of sizes $1\times2$, $2\times1$ and $2\times2$, we want to make a $2\times n$ rectangle. In how many ways is this possible?
+++ sol
We denote the number of ways of making the rectangle at the $n$th stage by $T_n$. One can easily check that $T_1=1$, $T_2=3$ and $T_3=5$ (@fig-tetris).

To make a $2\times n$ rectangle from smaller rectangles, we can proceed in three ways (look at the last columns of the rectangle):

- we attach one $2\times 1$ rectangle to a $2\times(n-1)$ rectangle;
- we attach one $2\times 2$ rectangle to a $2\times(n-2)$ rectangle;
- we attach two $1\times 2$ rectangles to a $2\times(n-2)$ rectangle.

So from every $2\times(n-1)$ rectangle of the $(n-1)$th stage we can make one rectangle of the $n$th stage, and from every $2\times(n-2)$ rectangle of the $(n-2)$th stage we can make two rectangles of the $n$th stage. Hence
$$T_n=T_{n-1}+2T_{n-2}.$$
In this way, using the two previous steps, one can find the number of rectangles at the $n$th stage. For example,
$$T_4=T_3+2T_2=5+2\times3=11,\qquad T_5=T_4+2T_3=11+2\times5=21,$$
and the other values are calculated in the same way.
:::

::: figure c1-04-016 {"label": "tetris", "image": "local:tetris"}
+++ caption
Top: the three ways of finishing a $2\times n$ rectangle. Bottom: the five ways of making a $2\times3$ rectangle, so $T_3=5$.
+++ alt
Three ending positions and five tilings of a two-by-three rectangle
:::

::: history c1-04-017
+++ body
The game of Tetris was first designed in 1984 by the Russian researcher Alexey Pajitnov. It is played with blocks of four $1\times1$ squares, and its name is taken from the two words *tetra* (four) and *tennis*, Pajitnov's favourite sport.
:::

::: aside c1-04-018
+++ body
The figures made from four $1\times1$ squares are called [tetrominoes]{.gls key=tetromino}. If we count rotations and reflections as the same, we have five different tetrominoes, namely the *square*, the *straight*, the *skew*, the *T* and the *L* tetromino (@fig-tetrominoes). In the game of Tetris the pieces can be rotated but not reflected, and so the L and the skew pieces each come in two kinds, and the game has seven pieces.
:::

::: figure c1-04-019 {"label": "tetrominoes", "image": "local:tetrominoes"}
+++ caption
The five tetrominoes: square, straight, skew, T and L.
+++ alt
Five pieces of four cells each
:::

::: paragraph c1-04-020
+++ text
The value of $T_n$ obtained in the above example can also be given explicitly. This too we do by strong induction.
:::

::: theorem c1-04-021 {"label": "tetris"}
+++ body
The number of rectangles that can be made in little Tetris is
$$T_n=\frac{2^{n+1}+(-1)^n}3.$$
:::

::: proof c1-04-022 {"of": "thm-tetris"}
+++ body
Suppose that the claim is true for all numbers less than $n$ (strong induction hypothesis). For $n$ we have
$$\begin{aligned}
T_n&=T_{n-1}+2T_{n-2}=\frac{2^{n}+(-1)^{n-1}}3+2\cdot\frac{2^{n-1}+(-1)^{n-2}}3\\
&=\frac{2^{n}-(-1)^{n}}3+\frac{2^{n}+2(-1)^{n}}3=\frac{2^{n+1}+(-1)^n}3.
\end{aligned}$$
This calculation is valid for $n\geqslant3$, since we have used $T_{n-2}$. On the other hand we have $T_1=1=\frac{2^{1+1}+(-1)^1}3$ and $T_2=3=\frac{2^{2+1}+(-1)^2}3$. Hence the claim holds.
:::

::: paragraph c1-04-023
+++ text
Look carefully at the proof above: the induction step uses the *two* previous cases, and for this reason the base case must also be checked for the first *two* values. If we check only $T_1$, the second domino never falls!
:::

::: code c1-04-024 {"lang": "python", "runnable": true}
+++ code
def tilings(n):
    # all the tilings, piece by piece from left to right
    if n == 0:
        return [[]]
    if n < 0:
        return []
    return ([t + ["|"] for t in tilings(n - 1)] +          # an upright piece
            [t + ["="] for t in tilings(n - 2)] +          # two lying pieces
            [t + ["#"] for t in tilings(n - 2)])           # a square piece

n = 4                     # change the length of the rectangle
for t in tilings(n):
    print("".join(t))
print([len(tilings(k)) for k in range(1, 13)])
print([(2 ** (k + 1) + (-1) ** k) // 3 for k in range(1, 13)])
:::

::: lab c1-04-025
+++ title
Little Tetris
+++ body
Choose $n$ to have all the ways of making a $2\times n$ rectangle drawn, and their number compared with the formula $\frac{2^{n+1}+(-1)^n}3$.
:::

::: aside c1-04-026
+++ body
We have an $n\times m$ bar of chocolate. Two people play a game with this bar. At his turn, each of them picks up one piece of chocolate and breaks it into two parts along one of its horizontal or vertical lines. The one who makes the last break wins. Who will win the game? The first or the second?
:::

::: paragraph c1-04-027
+++ text
Sometimes several variables appear in an inductive problem. For example, we may have a problem in which three variables $n$, $m$ and $k$ appear. One way of solving such problems is to take all the variables but one to be arbitrary and apply induction to that one variable. For example, one can take $n$ and $m$ to be arbitrary and do induction on $k$. This is what we did in @exm-bowls. To which variable induction should be applied is an important point, and one gets to see it with practice.
:::

::: paragraph c1-04-028
+++ text
But it is not always like this, and sometimes we may have to bring a new variable into the problem and apply induction to that new variable. For example, it may be that none of the variables $n$, $m$ and $k$ is suitable, and we have to apply induction to $\ell=n+m+k$. In such cases strong induction can usually be very useful. See the following example.
:::

::: example c1-04-029 {"label": "bar"}
+++ body
We want to break a rectangular $n\times m$ bar of chocolate into $1\times1$ pieces. How many breaks are needed? A break is made only along a horizontal or a vertical line, and we must break along the whole length of the line.
+++ sol
Let $P(k)$ be the statement that the number of breaks needed to break up a rectangle of area $k$ is $k-1$. In fact, instead of applying induction to $n$ or to $m$, we apply it to $k=nm$.

Suppose that $P(1)$, $P(2)$, $\ldots$ and $P(k)$ are true (strong induction hypothesis). We consider a rectangular bar of chocolate of area $k+1$. With one break, this bar is divided into two rectangles of areas $a$ and $b$, where $k+1=a+b$. By the strong induction hypothesis, we need $a-1$ and $b-1$ breaks to break up these rectangles. So the total number of breaks needed is $1+(a-1)+(b-1)=a+b-1=k$ (induction claim). Since the number of breaks for a rectangle of area $k=1$ is $k-1=0$, the claim holds for every $k$.

The interesting thing is that the answer does not depend on the *order* of the breaks: however we break the bar, exactly $nm-1$ breaks are needed. (Can you now answer the question in the margin about the two-player game with the chocolate?)
:::

::: paragraph c1-04-030
+++ text
The next result is about the [Fibonacci sequence]{.gls key=fibonacci}, which is defined inductively by
$$F_0=1,\quad F_1=1,\qquad F_{n+2}=F_{n+1}+F_{n}\quad (n\geqslant0)$$
(In many books the numbering starts from $F_0=0$ and $F_1=1$; in this book we keep to the above convention. The terms of the sequence are $1,1,2,3,5,8,13,21,\ldots$)
:::

::: person c1-04-031 {"image": "local:fibonacci.jpg"}
+++ name
Leonardo Pisano (Fibonacci)
+++ latin
Leonardo Pisano (Fibonacci)
+++ years
c. 1170 – c. 1250
+++ bio
An Italian mathematician from Pisa who introduced the Hindu–Arabic numeral system to Europe in his book *Liber Abaci* (1202). The Fibonacci sequence appears in this same book, in the problem of the breeding of rabbits.
:::

::: theorem c1-04-032 {"label": "zeckendorf"}
+++ body
Every natural number can be written as a sum of distinct terms of the Fibonacci sequence.
:::

::: proof c1-04-033 {"of": "thm-zeckendorf"}
+++ body
Let $P(n)$ be the statement that $n$ can be written as a sum of distinct terms of the Fibonacci sequence.

Suppose that $P(1)$, $P(2)$, $\ldots$, $P(n)$ are true (strong induction hypothesis). If $n+1$ itself is a term of the Fibonacci sequence, nothing remains to be proved, and if it is not, then there is a number $k$ such that
$$F_k<n+1<F_{k+1}.$$
So $n+1-F_k$ is a natural number less than or equal to $n$, and since, by the strong induction hypothesis, $P(n+1-F_k)$ is true, we can write
$$n+1-F_k=F_{j_1}+\cdots+F_{j_\ell},$$
where the $F_{j_i}$ are distinct numbers and
$$F_{j_i}\leqslant n+1-F_k<F_{k+1}-F_k=F_{k-1}\leqslant F_k.$$
So the $F_{j_i}$ are different from $F_k$. Thus we have been able to write $n+1$ as
$$F_k+F_{j_1}+\cdots+F_{j_\ell}$$
and no two of these numbers are equal (induction claim). It is obvious that $P(1)$ is true, and so the claim holds.
:::

::: paragraph c1-04-034
+++ text
The proof above is an algorithm too: take the greatest Fibonacci term that does not exceed $n$, and repeat the same thing with the remainder. This is called the *greedy algorithm*. If we choose the terms in this way, no two consecutive terms of the sequence appear in the representation, and such a representation is unique; this fact is known as [Zeckendorf's theorem]{.gls key=zeckendorf}.
:::

::: code c1-04-035 {"lang": "python", "runnable": true}
+++ code
def fib_terms(limit):
    F = [1, 2]                         # the distinct terms of the sequence
    while F[-1] + F[-2] <= limit:
        F.append(F[-1] + F[-2])
    return F

def greedy(n):
    out = []
    for f in reversed(fib_terms(n)):
        if f <= n:
            out.append(f); n -= f
    return out

n = 1405                               # any number you like
print(n, "=", " + ".join(map(str, greedy(n))))
print(all(sum(greedy(m)) == m and len(set(greedy(m))) == len(greedy(m)) for m in range(1, 100000)))
:::

::: paragraph c1-04-036
+++ text
To complete the discussion, we study one example of the use of strong induction in number theory, in which we go from the statement for $n$ to the statement for $n/p$; an idea to which we return in the exercises at the end of the chapter under the name of *multiplicative induction*. We recall that for two integers $n$ and $m$ the notation $n\mid m$ means that $m$ is a multiple of $n$, or that $n$ *divides* $m$.
:::

::: example c1-04-037 {"label": "d2n2"}
+++ body
Let $d$ and $n$ be natural numbers with $d\mid 2n^2$. Prove that $n^2+d$ cannot be a perfect square.
+++ sol
Let $P(n)$ be the statement that, under the above hypotheses, $n^2+d$ cannot be a perfect square. Suppose also that $P$ is true for all numbers less than $n$ (strong induction hypothesis).

If $p$ is an odd prime divisor of $d$, then, since $d\mid 2n^2$, we have $p\mid n^2$ and so $p\mid n$. Hence $p^2\mid n^2$. Now if $n^2+d=a^2$, then, since $p\mid n^2$ and $p\mid d$, we have $p\mid a^2$ and so $p\mid a$. Hence $p^2\mid a^2$.

So $p^2\mid a^2-n^2=d$. Therefore we can write
$$\Bigl(\frac{n}p\Bigr)^2+\frac{d}{p^2}=\Bigl(\frac{a}p\Bigr)^2,$$
where $\frac{d}{p^2}\mid 2(\frac{n}p)^2$. So, putting $N=\frac{n}p$, $D=\frac{d}{p^2}$ and $A=\frac{a}p$, we have $D\mid 2N^2$ and $N^2+D=A^2$. But since $N<n$, we know that $P(N)$ is true, and so it is impossible for $N^2+D$ to be a perfect square. So we conclude that $d$ cannot have an odd prime factor. Therefore $d=2^\alpha$ where $\alpha=0,1,2,\ldots$.

If $\alpha\geqslant2$, then in the same way as above we conclude that, putting $N=\frac{n}2$, $D=\frac{d}{2^2}$ and $A=\frac{a}2$, we have $D\mid 2N^2$ and $N^2+D=A^2$, which is again impossible. So $\alpha=0$ or $\alpha=1$, that is, $d=1$ or $d=2$.

Hence $a^2-n^2$ is equal to $1$ or $2$. But we know that the difference of two distinct positive perfect squares is at least $2^2-1^2=3$. So $d$ cannot be $1$ or $2$ either.
:::

::: person c1-04-038 {"image": "local:fermat.jpg"}
+++ name
Pierre de Fermat
+++ latin
Pierre de Fermat
+++ years
1601–1665
+++ bio
A French lawyer and judge who pursued mathematics in his leisure hours and has been called the *prince of amateurs*. Fermat was the first to use the method of infinite descent systematically, and he applied it to Diophantine equations. He claimed to have proved by this method that every prime number of the form $4k+1$ can be written as a sum of two perfect squares; the first published proof of this result is due to Euler.
+++ quote
And perhaps, posterity will thank me for having shown it that the ancients did not know everything.
:::

::: paragraph c1-04-039
+++ text
The following program tests the claim of the example for all $n<300$ and all divisors $d$ of $2n^2$. The result of the experiments with an odd prime number $p$ in place of $2$ is interesting too; see the exercises at the end of the chapter.
:::

::: code c1-04-040 {"lang": "python", "runnable": true}
+++ code
from math import isqrt

def bad_pairs(c, N):
    # the pairs (n, d) for which n^2 + d is a perfect square
    return [(n, d) for n in range(1, N)
                   for d in range(1, c * n * n + 1)
                   if (c * n * n) % d == 0 and isqrt(n * n + d) ** 2 == n * n + d]

print("c = 2:", bad_pairs(2, 300))
for p in (3, 5, 7):
    print("c =", p, ":", bad_pairs(p, 13))
:::

## c1-05 | 1.5 | Infinite Descent

::: paragraph c1-05-000
+++ text
If we mix the principle of strong induction with proof by contradiction, something arises that is called the [principle of infinite descent]{.gls key=descent}. Let $P(n)$ be a statement about the natural number $n$. To show that this statement is true for every $n$, we suppose, for contradiction, that there is an $n_1$ for which the statement is not true. Then we find an $n_2$ which is smaller than $n_1$ and for which the statement does not hold. Now for this $n_2$ too there must be found, in the same way, an $n_3$ which is smaller than $n_2$ and for which the statement does not hold. In this way we obtain a strictly decreasing sequence $n_1,n_2,n_3,\ldots$ of natural numbers. But by the principle of infinite descent such a sequence can never exist.
+++ voice
Infinite descent: induction from top to bottom
:::

::: paragraph c1-05-001
+++ text
This is exactly equivalent to supposing that the statement $P(n)$ holds for all numbers less than $n_1$ and then proving that it holds for $n_1$ too.
:::

::: principle c1-05-002 {"label": "descent"}
+++ title
The principle of infinite descent
+++ body
There is no infinite strictly decreasing sequence of natural numbers.
:::

::: paragraph c1-05-003
+++ text
This principle, and the trick of proving by means of it, is really nothing different from strong induction. Nevertheless it is used, because in some cases it makes the argument easier. We shall deal with only one example of its use, one which is of historical interest.
:::

::: paragraph c1-05-004
+++ text
We recall that [Fermat's Last Theorem]{.gls key=flt} says that the equation $x^n+y^n=z^n$ has no solution in nonzero integers for $n$ greater than or equal to $3$. The result below is something stronger than the case $n=4$ of this theorem, and the proof that will be given for it is attributed to Fermat himself.
:::

::: history c1-05-005
+++ body
Fermat wrote in the margin of his copy of the *Arithmetica* of Diophantus that he had found a marvellous proof of this result which the margin of the book was too narrow to contain. More than 350 years later, in 1994, the result was proved by Andrew Wiles (with the help of Richard Taylor in the final part), and the proof was published in 1995.
:::

::: paragraph c1-05-006
+++ text
In proving this result we use the fact that the solutions of the equation $X^2+Y^2=Z^2$ in natural numbers, on condition that the greatest common divisor of $X$, $Y$ and $Z$ is $1$, are
$$X=2ab,\quad Y=a^2-b^2,\quad Z=a^2+b^2$$
where $a>b>0$ are coprime integers and one of $a$ and $b$ is even (or the same values with $X$ and $Y$ interchanged). These solutions are called primitive [Pythagorean triples]{.gls key=pythagorean}.
:::

::: aside c1-05-007
+++ body
Try to show by the method of infinite descent that the equation
$$x^2+y^2=3(z^2+w^2)$$
has no solution in nonzero integers.
:::

::: theorem c1-05-008 {"label": "fermat4"}
+++ body
The equation $x^4+y^4=z^2$ has no solution in nonzero integers.
:::

::: proof c1-05-009 {"of": "thm-fermat4"}
+++ body
Let $(x,y,z)$ be a solution of this equation in which $z\in \mathbb{N}$ has the least possible value (if $z$ is not a natural number, we can consider $(x,y,-z)$; we may also assume that $x$ and $y$ are positive). We may assume that the greatest common divisor of $x$ and $y$ is $1$, because if $d>1$ is a common divisor of $x$ and $y$, then $d^4\mid x^4+y^4=z^2$ and so $d^2\mid z$. Then we can write
$$\Bigl(\frac{x}d\Bigr)^4+\Bigl(\frac{y}d\Bigr)^4=\Bigl(\frac{z}{d^2}\Bigr)^2.$$
So we have found the solution $(\frac{x}d,\frac{y}d,\frac{z}{d^2})$, in which $\frac{z}{d^2}$ is strictly smaller than $z$, and this contradicts our assumption about $z$.

So $x^2$, $y^2$ and $z$ have no common factor other than $1$, and they form a solution of the equation $X^2+Y^2=Z^2$. Hence
$$x^2=2ab,\quad y^2=a^2-b^2,\quad z=a^2+b^2$$
where $a$ and $b$ are coprime natural numbers with $0<b<a$, and one of the numbers $a$ and $b$ is even (or the same values with $x^2$ and $y^2$ interchanged; but since our original equation is symmetric in $x$ and $y$, we may assume that the values of $x^2$, $y^2$ and $z$ are of the above form).

We claim that $a$ must be odd. For if we suppose, for contradiction, that $a$ is even, then, since $a$ and $b$ are coprime, $b$ must be odd, and so $y^2=a^2-b^2$ must leave the remainder $3$ on division by $4$, which is impossible.

So $b$ is even and $b^2+y^2=a^2$, where $b$, $y$ and $a$ have no common factor other than $1$. Hence, again from the solutions of the equation $X^2+Y^2=Z^2$, we conclude that there are coprime integers $u$ and $v$ such that
$$b=2uv,\quad y=u^2-v^2,\quad a=u^2+v^2.$$
Now we have
$$x^2=2ab=4uv(u^2+v^2).$$
Since $u$ and $v$ are coprime, $u$ and $u^2+v^2$ are coprime, and so are $v$ and $u^2+v^2$. So any two of the three numbers $u$, $v$ and $u^2+v^2$ are coprime, and their product is the perfect square $(x/2)^2$; hence each of them must be a perfect square. That is, there are natural numbers $r$, $s$ and $t$ such that
$$u=r^2,\quad v=s^2,\quad u^2+v^2=t^2.$$
Thus $r^4+s^4=t^2$. So $(r,s,t)$ is a nonzero solution of the equation $x^4+y^4=z^2$ in which $0<t\leqslant t^2=a<a^2+b^2=z$. This contradicts the choice of $z$.
:::

::: aside c1-05-010
+++ body
Try to show by the method of infinite descent that $\sqrt2$ is irrational.
:::

::: paragraph c1-05-011
+++ text
The process that was used in the proof of the above theorem (finding a $t$ smaller than $z$) yields a strictly decreasing sequence of natural numbers, and so, without assuming that $z$ has the least value, we could regard the finding of this sequence as contradicting the principle of infinite descent. Whether we accept the existence of a *least natural $z$* among the $(x,y,z)$ that are solutions of the equation, or apply the principle of infinite descent, or use the principle of strong induction, makes no great difference to the argument. What matters is that these three facts are equivalent: the principle of mathematical induction, the principle of infinite descent, and the [well-ordering principle]{.gls key=well-ordering}.
:::

::: principle c1-05-012 {"label": "wop"}
+++ title
The well-ordering principle for the natural numbers
+++ body
Every nonempty subset of the natural numbers has a least element.
:::

::: paragraph c1-05-013
+++ text
It is no bad thing to see together an example of the use of the above principle as well.
:::

::: theorem c1-05-014 {"label": "bezout"}
+++ body
Let $a$ and $b$ be two natural numbers. Then there are integers $r_0$ and $s_0$ such that $r_0a+s_0b$ is the greatest common divisor of $a$ and $b$. In other words, the greatest common divisor of $a$ and $b$ is a linear combination of these two numbers with integer coefficients.
:::

::: proof c1-05-015 {"of": "thm-bezout"}
+++ body
Let
$$A=\{ra+sb: r,s\in\mathbb{Z},\ ra+sb\in\mathbb{N}\}.$$
Then $A$ is a nonempty subset of the natural numbers (for example, $a\in A$), and by the well-ordering principle it has a least element, say $d$. We claim that $d$ is the greatest common divisor of $a$ and $b$. We note that, since $d$ is an element of $A$, it is of the form $r_0a+s_0b$ for some integers $r_0$ and $s_0$.

Dividing $a$ by $d$, we can write $a=dq+r$ with $0\leqslant r<d$. So we have
$$r=a-dq=a-q(r_0a+s_0b)=a(1-qr_0)+b(-qs_0).$$
This shows that if $r>0$ then we have found in $A$ an element smaller than $d$, and so we conclude that $r$ must be $0$. Therefore $a=dq$, and so $d$ is a divisor of $a$.

In the same way one can show that $d$ is a divisor of $b$ too.

Now let $e$ be another common divisor of $a$ and $b$. Then $$e\mid r_0a+s_0b=d.$$ This shows that $d$ is the greatest common divisor of $a$ and $b$.
:::

::: aside c1-05-016
+++ body
We have two hourglasses, one of which measures $7$ minutes and the other $11$ minutes. Can you measure with these two hourglasses the times of $15$ minutes, $1$ minute and $1386$ minutes?
:::

::: paragraph c1-05-017
+++ text
The proof above proves the existence of $r_0$ and $s_0$, but it shows no way of finding them. The [Euclidean algorithm]{.gls key=euclid} does this inductively: if $b=0$ then $\gcd(a,0)=a=1\cdot a+0\cdot b$; otherwise $\gcd(a,b)=\gcd(b,a\bmod b)$, and the coefficients of the smaller problem can be turned into the coefficients of the original one. This is another example of strong induction, this time on $b$.
:::

::: code c1-05-018 {"lang": "python", "runnable": true}
+++ code
def bezout(a, b):
    # the coefficients of Bezout's identity by strong induction
    if b == 0:
        return a, 1, 0
    q, rem = divmod(a, b)
    g, r, s = bezout(b, rem)          # g = r*b + s*rem = r*b + s*(a - q*b)
    return g, s, r - q * s

a, b = 11, 7                          # any two numbers you like
g, r, s = bezout(a, b)
print("gcd(%d, %d) = %d = (%d)*%d + (%d)*%d" % (a, b, g, r, a, s, b))
:::

## c1-06 | 1.6 | Exercises

::: quote c1-06-000
+++ years
1887–1985
+++ text
What is the difference between method and device? A method is a device which you used twice.
+++ author
George Pólya
:::

::: paragraph c1-06-001
+++ text
Some of the problems in this section are not necessarily solved by induction, and there may be another solution for them; but solving these problems by induction will help you to review what has been said in this chapter and to test your ability to solve inductive problems. The exercises that carry the label *new* were added in the 2026 edition.
:::

::: heading c1-06-002
+++ title
Principles and proof by contradiction
:::

::: exercise c1-06-003 {"tags": ["pure"]}
+++ body
Prove that there are infinitely many prime numbers. (Euclid knew this. The argument he gave for it was based on contradiction.)
+++ hints
Suppose, for contradiction, that $p_1,\ldots,p_k$ are all the prime numbers, and think about the number $p_1p_2\cdots p_k+1$ and @thm-primes.
:::

::: exercise c1-06-004 {"tags": ["pure"]}
+++ body
Show that if the natural number $m$ is not a perfect $n$th power then $\sqrt[n]{m}$ is irrational.
+++ hints
Suppose that $\sqrt[n]{m}=a/b$ with $\gcd(a,b)=1$. Then $a^n=mb^n$. If $b>1$, consider a prime factor of $b$.
:::

::: exercise c1-06-005 {"tags": ["pure"]}
+++ body
Prove that the sum of an irrational number and a rational number is irrational.
:::

::: exercise c1-06-006 {"tags": ["pure"]}
+++ body
Using the principle of mathematical induction, prove the validity of induction starting from $m$.
+++ hints
Consider the statement $Q(n)=P(n+m-1)$.
:::

::: exercise c1-06-007 {"tags": ["pure"]}
+++ body
Using the principle of mathematical induction, prove the validity of strong induction.
+++ hints
Apply the principle of ordinary induction to the statement $Q(n)$: "$P(1)$ and $P(2)$ and … and $P(n)$ are all true".
:::

::: exercise c1-06-008 {"tags": ["pure"]}
+++ body
Prove that the principle of mathematical induction and the principle of infinite descent are equivalent.
:::

::: exercise c1-06-009 {"tags": ["pure"]}
+++ body
Prove that the principle of mathematical induction and the well-ordering principle for the natural numbers are equivalent.
:::

::: exercise c1-06-010 {"tags": ["pure"]}
+++ body
Another form of induction, called *multiplicative induction*, is stated like this: let $P(n)$ be a statement about the natural number $n$; if we can prove, for every $1<n\in\mathbb{N}$, that the truth of $P(n)$ implies the truth of $P(pn)$ for every prime number $p$, and if moreover we can show that $P(p)$ is true for $p=1$ and for every prime number $p$, then $P(n)$ is true for every $n\in\mathbb{N}$. Prove that the principle of mathematical induction and the principle of multiplicative induction are equivalent.
+++ hints
For one direction, do induction on the number of prime factors of $n$ (counted with repetition).
:::

::: exercise c1-06-011 {"tags": ["pure", "omath", "new"]}
+++ body
Prove that for every integer $n\geqslant0$ the number $3^{2n+1}+2^{n+2}$ is divisible by $7$.
+++ hints
If $a_n=3^{2n+1}+2^{n+2}$, then $a_{n+1}-2a_n=7\cdot3^{2n+1}$.
:::

::: heading c1-06-012
+++ title
The Tower of Hanoi
:::

::: exercise c1-06-013 {"answer": "242", "tol": "0", "tags": ["pure", "algorithm"]}
+++ body
Suppose that in @exm-hanoi (the Tower of Hanoi) the transfer of a ring from peg $A$ to peg $C$, and vice versa, is not allowed; that is, every move must go to or from the middle peg $B$. What is then the least number of moves needed for the game to be completed?
+++ hints
To move the largest ring from $A$ to $B$ and then from $B$ to $C$, the other rings must travel the whole way $A\to C$ twice, and in between come back once from $C\to A$. Obtain a relation of the form $a_n=3a_{n-1}+2$.
---
The answer is $3^n-1$. (Interestingly, in this game all the $3^n$ possible positions are seen exactly once!)
+++ prompt
The least number of moves for $n=5$:
:::

::: exercise c1-06-014 {"answer": "119", "tol": "0", "tags": ["pure", "algorithm", "code"]}
+++ body
Let $Q_n$ be the least number of moves needed to transfer the rings from peg $A$ to $C$ in @exm-hanoi (the Tower of Hanoi) with the extra condition that transfers are allowed only from peg $A$ to $C$, from peg $C$ to $B$, and from peg $B$ to $A$. Also let $R_n$ be the least number of moves needed to bring the rings back from peg $C$ to $A$ under the same condition. Prove that
$$Q_n=\begin{cases}0 & n=0\\ 2R_{n-1}+1 & n>0\end{cases}\qquad\qquad R_n=\begin{cases}0 & n=0\\ Q_n+Q_{n-1}+1 & n>0\end{cases}$$
+++ hints
With a program that searches all the positions (like the program in Section 1.2), check the values $Q_1,\ldots,Q_6=1,5,15,43,119,327$.
+++ prompt
The value of $Q_5$:
:::

::: aside c1-06-015
+++ body
Can you give a similar result about the triple, or the $m$-fold, Tower of Hanoi?
:::

::: exercise c1-06-016 {"answer": "2046", "tol": "0", "tags": ["pure", "algorithm"]}
+++ body
A *double Tower of Hanoi* contains $2n$ rings of $n$ different sizes, with $2$ rings of each size. If the rule of the game is the same as in @exm-hanoi, and if we suppose that two rings of the same size cannot be told apart, what is the least number of moves needed to transfer the rings from peg $A$ to peg $C$? If the two rings of the same size are of two different colours, what is the least number of moves needed to transfer the rings in such a way that their order is preserved?
+++ hints
In the first case, replace each ring of the ordinary tower by two rings: $2(2^n-1)$.
---
In the second case the answer is $2^{n+2}-5$ for every $n\geqslant1$. Note that each time two rings of the same size are moved as a pair, their order is reversed.
+++ prompt
The least number of moves in the first case for $n=10$:
:::

::: exercise c1-06-017 {"answer": "2047", "tol": "0", "tags": ["cs", "code", "new"]}
+++ body
How many times does the function `hanoi` in the program of Section 1.2 call itself for $n$ rings (counting the first call and the calls with $n=0$)? Write a recurrence relation for this number and solve it.
+++ hints
If $c_n$ is the number of calls, then $c_0=1$ and $c_n=1+2c_{n-1}$.
+++ prompt
The number of calls for $n=10$:
:::

::: exercise c1-06-018 {"tags": ["algorithm", "code", "new"]}
+++ body
Consider the rule in the margin of Section 1.2: alternately, (1) move the smallest ring in a fixed cyclic direction ($A\to B\to C\to A$ for $n$ even and $A\to C\to B\to A$ for $n$ odd), and (2) make the only other legal move. Prove that this *non-recursive* algorithm produces exactly the same moves as the recursive one. Then write it as a program and compare it with the output of the function `hanoi`.
+++ hints
In the recursive algorithm, ring $1$ moves in the odd-numbered moves. Show by induction that ring $k$ always moves in a fixed cyclic direction, which depends on whether $n-k$ is even or odd.
:::

::: heading c1-06-019
+++ title
Josephus
:::

::: exercise c1-06-020 {"tags": ["pure"]}
+++ body
Let $J_n$ be the sequence introduced in @exm-josephus (the Josephus problem). Find all $n$ for which $J_n=n$.
+++ hints
Use @thm-josephus: when does rotating the binary digits leave a number unchanged?
:::

::: exercise c1-06-021 {"tags": ["pure"]}
+++ body
Let $J_n$ be the sequence introduced in @exm-josephus, and let the function $f:\mathbb{N}\to\mathbb{N}$ be defined by $f(n)=J_n$. Prove that for every $n$ there is a number $m$ such that $f^{m+1}(n)=f^m(n)$, where $f^k$ means the composition of $f$ with itself $k$ times.
+++ hints
Show that $f(n)\leqslant n$ and that the number of digits $1$ in the binary representation does not change. If $f(n)<n$, apply the principle of infinite descent.
:::

::: exercise c1-06-022 {"answer": "9", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let the last person but one in @exm-josephus (the Josephus problem) be denoted by $I_n$. Determine the value of $I_n$ in terms of $n$.
+++ hints
With the program of Section 1.2, print the values of $I_n$: $I_2,I_3,\ldots=2,1,3,5,1,3,5,7,9,11,1,\ldots$. Where does it come back to $1$?
---
For $n\geqslant3$ write $n=3\cdot2^m+k$ with $0\leqslant k<3\cdot2^m$; then $I_n=2k+1$. The proof is like the proof of $J_{2^m+k}=2k+1$.
+++ prompt
The value of $I_{100}$:
:::

::: aside c1-06-023
+++ body
In other words, if Josephus is the $m$th person in a company of $n$ people, can he choose a number $q$ such that, when every $q$th person commits suicide, he himself is left alive at the end?
:::

::: exercise c1-06-024 {"tags": ["pure", "code"]}
+++ body
If in @exm-josephus, instead of eliminating every second person, we eliminate every $q$th person, can one find, for every $n$ and every $m$, a suitable number $q$ such that in a company of $n$ people the person who remains at the end is number $m$?
+++ hints
Experiment with a program: for all $n<30$ and all $m\leqslant n$ such a $q$ exists.
:::

::: exercise c1-06-025 {"answer": "31", "tol": "0", "tags": ["oinf", "algorithm", "code", "new"]}
+++ body
In the Josephus problem with step $q$ (every $q$th person among those remaining is eliminated, and the counting starts from the first person), let $J(n,q)$ be the number of the survivor. Prove that
$$J(1,q)=1,\qquad J(n,q)=\bigl(J(n-1,q)+q-1\bigr)\bmod n\;+\;1,$$
and write an algorithm with $n$ steps for computing $J(n,q)$. (In the famous story Josephus played with $q=3$ and $41$ people.)
+++ hints
After the $q$th person has been eliminated, start numbering from the next person; now we are faced with a problem for $n-1$ people whose numbers have been shifted by $q$.
+++ prompt
The value of $J(41,3)$:
:::

::: exercise c1-06-026 {"tags": ["research", "new"]}
+++ body
**Project: Josephus with step three.** For $q=2$ we have an explicit formula. For $q=3$ the situation is very different.

(a) With the recurrence relation of the previous exercise compute $J(n,3)$ for $n\leqslant100$ and show that, as in the case $q=2$, the sequence grows in "blocks", in steps of $3$, until it would exceed $n$, and then returns to a small number.

(b) Let $n_0<n_1<n_2<\cdots$ be the values of $n$ at which a new block begins. Show that $n_{k+1}$ is approximately $\frac32 n_k$, and find an exact relation for it.

(c) Conclude that $J(n,3)$ can be computed in $O(\log n)$ steps.

(d) Odlyzko and Wilf (1991) showed that the survivor is given by a formula that contains a real constant $K(3)\approx1.6222705$ and the integer-part function. Is $K(3)$ a rational or an algebraic number? This question, as far as we know, is open.
+++ hints
If $J=j$ at the beginning of a block, then, as long as $j+3t\leqslant n+t$, we have $J(n+t,3)=j+3t$.
:::

::: heading c1-06-027
+++ title
Olympiad and combinatorics
:::

::: exercise c1-06-028 {"answer": "56", "tol": "0", "tags": ["pure", "omath"]}
+++ body
We cut a pizza with a knife in such a way that any two different cuts cross each other and no three cuts pass through one point. How many pieces of pizza do we have after $n$ cuts? If we cut a three-dimensional body with $n$ planes, what is the greatest number of regions produced?
+++ hints
The $n$th cut crosses the $n-1$ previous cuts at $n-1$ points, and so it is divided into $n$ segments. Each segment splits one region into two.
---
The answer for the plane is $1+n+\binom n2$, and the answer for space is $\binom n0+\binom n1+\binom n2+\binom n3$.
+++ prompt
The number of pieces after 10 cuts:
:::

::: aside c1-06-029
+++ body
Although it may seem unnatural, in the pizza problem please suppose that your pizza is flat and that the cuts of the knife are lines! 🍕
:::

::: exercise c1-06-030 {"tags": ["omath"]}
+++ body
Let $A$ and $B$ be two finite disjoint sets of real numbers such that for every $x\in A\cup B$ we have $x+1\in A$ or $x-2\in B$. Prove that $|A|=2|B|$, that is, that $A$ has twice as many elements as $B$.
+++ hints
Consider the map $x\mapsto x+1$ or $x\mapsto x-2$, and compute the sum of all the elements of $A\cup B$ in two ways.
:::

::: exercise c1-06-031 {"tags": ["omath", "algorithm"]}
+++ body
Let $A$ and $B$ be two finite disjoint sets of real numbers, and $a$ and $b$ two coprime natural numbers, such that for every $x\in A\cup B$ we have $x+a\in A$ or $x-b\in B$. Prove that $a|A|=b|B|$. Give an inductive algorithm for building such sets.
:::

::: aside c1-06-032
+++ body
Perhaps it is sometimes no bad idea to make a problem harder so that it gets solved! In inductive proofs this pays off now and then.
:::

::: exercise c1-06-033 {"tags": ["omath"]}
+++ body
We have coloured the natural numbers with the two colours black and white in such a way that the sum of two numbers of different colours is black and the product of two numbers of the same colour is white. Determine all the different possible colourings.
+++ hints
Examine the colour of $1$: $1\cdot1=1$.
---
With a program that tries all the colourings of $\{1,\ldots,14\}$ you will see that only one colouring is possible. Now prove it.
:::

::: exercise c1-06-034 {"tags": ["omath"]}
+++ body
We take $n$ points with integer coordinates in the plane. We want to colour these points with the two colours blue and green so that in each row and each column the difference between the number of points coloured blue and the number of points coloured green is at most $1$. Is this possible?
+++ hints
Induction on $n$: if there is a row or a column with two points, what happens? Try to remove two points together and put one "substitute" point in their place.
:::

::: exercise c1-06-035 {"tags": ["omath"]}
+++ body
Let $n$ be a natural number and $p$ an odd prime number. Prove that there is at most one natural $d$ such that $d\mid pn^2$ and $n^2+d$ is a perfect square. Determine this $d$ in terms of $n$ and $p$.
+++ hints
As in @exm-d2n2, remove the prime factors other than $p$ by strong induction, until you get $d=p\cdot\bigl(\frac nk\bigr)^2$.
---
Answer: such a $d$ exists if and only if $\frac{p-1}2\mid n$, and then $d=p\bigl(\frac{2n}{p-1}\bigr)^2$. For example, for $n=2$ and $p=5$ we have $d=5$ and $4+5=9$.
:::

::: exercise c1-06-036 {"tags": ["omath"]}
+++ body
Find all functions $f:\mathbb{N}\to\mathbb{N}$ such that for all $n,m\in\mathbb{N}$ we have $f(n)+f(m)\mid n+m$.
+++ hints
Putting $n=m$ gives $f(n)\mid n$, and so $f(1)=1$. Now show by strong induction that $f(n)=n$.
:::

::: aside c1-06-037
+++ body
To find the right pattern, it is no bad idea to write out the problem for yourself for a few small numbers. To learn to walk, we *must* get up and take a few steps.
:::

::: exercise c1-06-038 {"tags": ["omath"]}
+++ body
Let $n$ be a fixed natural number. Find all natural numbers $m$ for which there are natural numbers $a_1$, $\ldots$, $a_n$ such that
$$m=\frac1{a_1}+\frac2{a_2}+\cdots+\frac{n}{a_n}.$$
+++ hints
The greatest possible value of $m$ is $1+2+\cdots+n$. Show by induction that all the numbers $1,2,\ldots,\frac{n(n+1)}2$ are obtained.
:::

::: exercise c1-06-039 {"answer": "208", "tol": "0", "tags": ["omath", "code"]}
+++ body
Let $n$ be a natural number. How many triangles are there with sides $a$, $b$ and $c$, where $a,b,c\in\mathbb{N}$ and the perimeter is $n$? (Triangles that differ only in the order of their sides are counted as one.)
+++ hints
Write a program that prints the values for $n\leqslant24$: $0,0,1,0,1,1,2,1,3,2,4,3,\ldots$. Guess a relation between $n$ and $n+3$.
---
The answer is the integer nearest to $\frac{n^2}{48}$ for $n$ even, and nearest to $\frac{(n+3)^2}{48}$ for $n$ odd (Alcuin's sequence).
+++ prompt
The number of triangles for $n=100$:
:::

::: exercise c1-06-040 {"tags": ["omath"]}
+++ body
Prove that for every natural number $n$ the equation $x^2+y^2=z^n$ has a solution in $\mathbb{N}$.
+++ hints
Go from $n$ to $n+2$: if $x^2+y^2=z^n$, then $(xz)^2+(yz)^2=z^{n+2}$. Check the first two cases separately.
:::

::: exercise c1-06-041 {"tags": ["omath"]}
+++ body
*Bertrand's postulate* says that for every $n>1$ there is a prime number between $n$ and $2n$. Using this theorem, prove that every natural number greater than $6$ can be written as a sum of *distinct* prime numbers.
+++ hints
Strong induction starting from $7$: for large $n$, take a prime $p$ between $\frac n2$ and $n$, and write $n-p$. Check the small cases by hand (or by computer).
:::

::: exercise c1-06-042 {"tags": ["omath"]}
+++ body
Let $n$ and $m$ be natural numbers greater than $1$. Find all the solutions of the equation
$$1!\,3!\cdots(2n-1)!=m!$$
+++ hints
There are three solutions: $(n,m)=(2,3),(3,6),(4,10)$. To prove that there is no other solution, think about a prime number between $2n-1$ and $m$ (Bertrand's postulate).
:::

::: exercise c1-06-043 {"answer": "17", "tol": "0", "tags": ["omath", "new"]}
+++ body
Prove that every amount of $n\geqslant8$ tomans can be paid with coins of $3$ and $5$ tomans only. Then find the greatest amount that *cannot* be paid with coins of $4$ and $7$ tomans.
+++ hints
Strong induction starting from $8$: if $n-3$ can be paid, so can $n$. So it is enough to check $8$, $9$ and $10$.
---
For $4$ and $7$, find four consecutive amounts all of which can be paid.
+++ prompt
The greatest amount that cannot be paid with 4 and 7:
:::

::: exercise c1-06-044 {"tags": ["omath", "new"]}
+++ body
Prove that for every $n\geqslant6$ a square can be divided into $n$ squares (not necessarily of the same size). Is this also possible for $n=2,3,5$?
+++ hints
Dividing one square into four squares increases the number by $3$. So it is enough to construct $6$, $7$ and $8$.
:::

::: exercise c1-06-045 {"answer": "341", "tol": "0", "tags": ["omath", "algorithm", "new"]}
+++ body
One cell, any one we like, has been removed from a $2^n\times2^n$ chessboard. Prove that the rest of the board can be covered with L-shaped pieces of three cells (L *trominoes*). How many pieces are needed? Write a recursive algorithm for finding this covering.
+++ hints
Divide the board into four quarters. Place one L piece at the centre of the board in such a way that it covers one cell of each of the three quarters that do not contain the removed cell.
+++ prompt
The number of pieces for $n=5$:
:::

::: exercise c1-06-046 {"tags": ["omath", "new"]}
+++ body
In @exm-coins we had ten coins. Show that if we had only the first three rows (six coins), the claim would not be true; that is, find an arrangement of six coins that has no equilateral triangle whose three vertices show the same side. Then prove that the claim is true for a triangle with more than four rows too.
+++ hints
Among six coins there are only five equilateral triangles. Try the lab "The Triangle of Coins" with three rows.
---
In every larger triangle there is a four-row triangle.
:::

::: heading c1-06-047
+++ title
Series and identities
:::

::: exercise c1-06-048 {"tags": ["pure"]}
+++ body
Let $n$ be a natural number. Prove that
$$\sum_{k=1}^n\frac{k}{(k+1)!}=1-\frac1{(n+1)!}.$$
:::

::: exercise c1-06-049 {"tags": ["pure"]}
+++ body
Prove that the product of any $n$ consecutive numbers is a multiple of $n!$.
+++ hints
If $f(n,m)=m(m+1)\cdots(m+n-1)$, then $f(n,m+1)-f(n,m)=n\cdot f(n-1,m+1)$. Induction on $n$ and then on $m$.
:::

::: exercise c1-06-050 {"tags": ["pure"]}
+++ body
Sometimes induction can be used backwards; that is, instead of getting from the $n$th stage to the $(n+1)$th, we can return from the $(n+1)$th stage to the $n$th! For example, let $P(n)$ be the following statement:
$$x_1\cdots x_n\leqslant\left(\frac{x_1+\cdots+x_n}n\right)^n,\qquad x_1,\ldots,x_n\geqslant0.$$
This statement is true for $n=2$, and if $P(n)$ is true then $P(n-1)$ is true too (it is enough to put $\frac{x_1+\cdots+x_{n-1}}{n-1}$ in place of $x_n$). Also, the truth of $P(n)$ and $P(2)$ implies the truth of $P(2n)$ (why?). Explain why the statement will be proved in this way for every $n$.
:::

::: aside c1-06-051
+++ body
Some call this kind of induction *backward induction*. The proof is due to Cauchy.
:::

::: exercise c1-06-052 {"tags": ["pure"]}
+++ body
Prove that the equation $x^2-y^2=10$ has no solution in natural numbers.
+++ hints
$x^2-y^2=(x-y)(x+y)$, and the two factors have the same parity.
:::

::: heading c1-06-053
+++ title
Graphs
:::

::: exercise c1-06-054 {"tags": ["omath"]}
+++ body
We have coloured the edges of the [complete graph]{.gls key=complete-graph} $K_n$ with the two colours blue and red. (We recall that a *graph* $G=(V,E)$ consists of a set $V$ of vertices and a set $E$ of edges, where each edge $e$ of $E$ lies between two vertices of $V$. Also, the *complete graph* $K_n$ consists of $n$ vertices $v_1$, $v_2$, $\ldots$, $v_n$, with one edge between any two of them.) Prove that we can name the vertices of $K_n$ as $u_1$, $u_2$, $\ldots$, $u_n$ in such a way that the edges between $u_1$ and $u_2$, $u_2$ and $u_3$, $\ldots$, $u_n$ and $u_1$ are either all blue, or all red, or consist of several blue edges followed by several red ones.
+++ hints
Add the vertex $v_{n+1}$ to the cycle you have built for $n$ vertices: insert it between two consecutive vertices at the place where the colour of the edges changes.
:::

::: exercise c1-06-055 {"answer": "9", "tol": "0", "tags": ["omath"]}
+++ body
We want to colour the edges of $K_n$ in such a way that it contains no triangle whose three sides have different colours. What is the greatest number of colours that can be used?
+++ hints
With $n-1$ colours it is possible: colour the edges from the vertex $v_k$ to the vertices $v_1,\ldots,v_{k-1}$ with colour $k-1$.
---
To prove that more is not possible, use induction on $n$: show that there is a vertex whose removal destroys at most one colour.
+++ prompt
The greatest number of colours for $n=10$:
:::

::: exercise c1-06-056 {"tags": ["pure", "algorithm"]}
+++ body
For a graph $G=(V,E)$, its *complement*, denoted by $\overline{G}$, is the graph whose set of vertices is the same $V$, and there is an edge between two vertices of $V$ in $\overline{G}$ if and only if there is no edge between those two vertices in $G$. We call the graph $G$ *self-complementary* if we can renumber the vertices of $\overline{G}$ in such a way that $G$ and $\overline{G}$ become the same. (For example, the pentagon with vertices $1$, $2$, $3$, $4$ and $5$, which has edges between the vertices $1$ and $2$, the vertices $2$ and $3$, the vertices $3$ and $4$, the vertices $4$ and $5$, and finally between the vertices $5$ and $1$, is self-complementary. Why?) Prove that if $G$ is a self-complementary graph with $n$ vertices, then $n$ or $n-1$ is a multiple of $4$. Give an algorithm that builds self-complementary graphs with $4$, $5$, $8$, $9$, $12$, $13$, $\ldots$ vertices.
+++ hints
$G$ and $\overline G$ divide the edges of $K_n$ into two halves, so $\binom n2$ is even.
---
From a self-complementary graph $G$ and the path $P_4$ (which is self-complementary) build a graph with $n+4$ vertices: join each of the two middle vertices of $P_4$ to all the vertices of $G$.
:::

::: aside c1-06-057
+++ body
If you have not yet properly learnt the trick of solving problems by induction, never go on to the next chapter! Try to find another collection of inductive problems in other books, and solve them.
:::

::: heading c1-06-058
+++ title
Code and informatics olympiad
:::

::: exercise c1-06-059 {"tags": ["cs", "code", "new"]}
+++ body
If we read each code in the list of codes of @thm-gray from right to left, we get the following list, which is known in engineering as the *reflected binary Gray code*:
$$000,\ 001,\ 011,\ 010,\ 110,\ 111,\ 101,\ 100.$$
Prove that the $i$th code of this list (starting from $i=0$) is the binary representation of the number $i\oplus\lfloor i/2\rfloor$, where $\oplus$ is the digit-by-digit operation "exclusive or" (in Python, `i ^ (i >> 1)`). Write a program that checks this for $n\leqslant12$ and, conversely, recovers the number $i$ from the Gray code $g$.
+++ hints
Use the reflected structure: the second half of the $n$-digit list is the same as the first half, reversed and with its most significant digit changed to $1$.
:::

::: exercise c1-06-060 {"answer": "2", "tol": "0", "tags": ["oinf", "new"]}
+++ body
Two people play the game in the margin of Section 1.4 with an $n\times m$ bar of chocolate: at his turn, each of them breaks one piece into two pieces along a line, and the one who makes the last break wins. Who is the winner?
+++ hints
Use @exm-bar: the total number of breaks does not depend on the play.
+++ prompt
For a $7\times9$ bar, does the first person win or the second? (1 or 2)
:::

::: exercise c1-06-061 {"answer": "715827883", "tol": "0", "tags": ["oinf", "code", "new"]}
+++ body
In how many ways can a $2\times30$ rectangle be covered with pieces of sizes $1\times2$, $2\times1$ and $2\times2$? (The answer is less than one billion; compute it both with the formula of @thm-tetris and with a program that uses the relation $T_n=T_{n-1}+2T_{n-2}$. Why is a program that *builds* all the tilings not suitable for $n=30$?)
+++ prompt
$T_{30}$:
:::

::: exercise c1-06-062 {"answer": "10", "tol": "0", "tags": ["oinf", "algorithm", "new"]}
+++ body
$n$ people have pieces of news, and each telephone call, as in @exm-gossip, exchanges all the news of two people between them. Suppose that calls can be made *simultaneously*, provided that at any moment each person talks to only one other. If $n=2^k$, show that in $k$ rounds of simultaneous calls all the news is spread, and that fewer rounds are not enough.
+++ hints
In each round the number of pieces of news that a person knows is at most doubled. For the construction, name the people with the $k$-digit binary numbers, and in round $i$ let everyone call the person who differs from him only in the $i$th digit (an edge of the hypercube!).
+++ prompt
The number of rounds for $n=1024$:
:::

::: heading c1-06-063
+++ title
A research project
:::

::: exercise c1-06-064 {"answer": "49", "tol": "0", "tags": ["research", "code", "new"]}
+++ body
**Project: the Tower of Hanoi with four pegs.** If instead of three pegs we have four, we denote the least number of moves for transferring $n$ rings by $h_4(n)$.

(a) Consider the Frame–Stewart algorithm (1941): for a suitable $k$, take the top $k$ rings to an auxiliary peg, using all four pegs; then take the remaining $n-k$ rings to the destination using *three* pegs (that is, with $2^{n-k}-1$ moves); and then bring the $k$ rings onto them again. Show that this algorithm works with
$$FS(n)=\min_{0\leqslant k<n}\bigl(2\,FS(k)+2^{n-k}-1\bigr)$$
moves, and compute the values $1,3,5,9,13,17,25,33,41,49$ for $n=1,\ldots,10$.

(b) With a program that searches all the positions of the game (like the program of Section 1.2, but with four pegs), show that $h_4(n)=FS(n)$ for $n\leqslant8$.

(c) Show that $FS(n)-FS(n-1)$ is always a power of $2$, and that the power $2^j$ is repeated exactly $j+1$ times.

(d) That the Frame–Stewart algorithm is optimal for four pegs was proved by Thierry Bousch in 2014. For five pegs or more this statement, as far as we know, is still a *conjecture*. By exhaustive search, check the optimality for five pegs and small $n$. Up to which $n$ can you go?
+++ hints
In (b) the number of positions is $4^n$; for $n=8$ this is $65536$, which is no problem for breadth-first search.
+++ prompt
$FS(10)$:
:::

::: thread c1-06-065
+++ title
The Tower of Hanoi with several pegs
+++ body
The problem of the Tower of Hanoi with four pegs was posed by Henry Dudeney in 1908 under the name "The Reve's Puzzle". In 1941 Frame and Stewart gave an algorithm for $p$ pegs, and for more than seventy years nobody could prove that it was optimal even for four pegs. In 2014 Bousch settled the case of four pegs. For $p\geqslant5$ pegs the optimality of the Frame–Stewart algorithm is still open, and the best evidence is computer calculations for small numbers of rings. A good first step: do the research exercise above, and see how far exhaustive search for five pegs can go.
+++ reading
T. Bousch, *La quatrième tour de Hanoï*, Bull. Belg. Math. Soc. 21 (2014) 895–912 · A. M. Hinz et al., *The Tower of Hanoi – Myths and Maths*, 2nd edition, Birkhäuser 2018.
:::

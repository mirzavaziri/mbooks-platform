# Chapter 4 · The Return

## c4-00 | 4.0 | What You Will Read in This Chapter

::: quote c4-00-000 {"image": "local:bolyai.jpg"}
+++ years
1802–1860
+++ text
Mathematical discoveries, like springtime violets in the woods, have their season which no human can hasten or retard.
+++ author
János Bolyai
:::

::: paragraph c4-00-001
+++ text
As you may have noticed by now, it often happens in solving counting problems that the answer is determined by a recurrence relation. In fact, whenever we use mathematical induction to answer a counting question, we meet a recurrence relation. The process may go by ordinary induction or by strong induction. If we denote the answer to our counting question by $a_n$ and the question is solved by ordinary induction, then the relation that we obtain for determining $a_n$ will be a function of $a_{n-1}$ and $n$; in fact, knowing $a_{n-1}$, we can find the next term of the sequence, that is, $a_n$. But if we use strong induction, then to determine $a_n$ we have to use some or all of the previous terms, that is, $a_1$, $\ldots$, $a_{n-1}$.
+++ voice
The return: why is the answer to so many counting problems built out of the terms that came before?
:::

::: paragraph c4-00-002
+++ text
So we meet sequences $a_n$ that satisfy a relation such as
$$a_n=f(n,a_1,\ldots,a_{n-1})$$
where $f$ is a function that tells how $a_n$ is connected with the previous terms of the sequence and with the number $n$. An expression of the above form is called a [recurrence relation]{.gls key=recurrence} or a *recurrence equation*. The use of the word *equation* implies that there is something here to be *solved*, and so when we meet a recurrence equation, the aim ought to be to find some unknown. But what is this unknown?
:::

::: paragraph c4-00-003
+++ text
By solving a recurrence equation we mean giving an *explicit* formula for the sequence $\{a_n\}$; a formula that yields the value of $a_n$ directly in terms of $n$, without regard to the previous values of $a_n$. The explicit answer that we find for a recurrence equation may itself hide some kind of recurrence in its computations. But even when that happens, we still call the answer an explicit solution of the equation.
:::

::: aside c4-00-004
+++ body
For instance, if we give the explicit solution of the equation in the form $a_n=n!$, is the value of $a_n$ really determined explicitly?
:::

::: paragraph c4-00-005
+++ text
Let us make things clear with an example. As we saw in @exm-hanoi, the number of moves needed to transfer $n$ rings from the first peg to the third in the Tower of Hanoi is obtained from the recurrence relation
$$a_n=2a_{n-1}+1$$
Knowing the first term of this sequence, which is $1$, we can find its next terms. We have
$$a_1=1,\ a_2=3,\ a_3=7,\ a_4=15,\ \ldots$$
But as we saw in @thm-hanoi, the value of $a_n$ is determined by the explicit formula $a_n=2^n-1$. This formula gives the value of $a_n$ without consulting its previous values, and for this reason it is called the explicit solution of the sequence. Of course, to determine $a_{10}$, say, we must compute $2^{10}-1$, and computing this number needs a kind of recurrent calculation; but, be that as it may, $a_n=2^n-1$ is called *an* explicit solution of the recurrence equation $a_n=2a_{n-1}+1$ with the condition $a_1=1$.
:::

::: paragraph c4-00-006
+++ text
The word *an* in the last sentence gives the impression that this equation may have other explicit solutions too, with the same condition $a_1=1$; but the truth is that it has not, and this is in fact the *only* possible solution of the equation. It is easily proved that with the condition $a_1=1$ the recurrence equation $a_n=2a_{n-1}+1$ has a unique solution: if $\{a_n\}$ and $\{b_n\}$ are two solutions, then $a_1=b_1$, and from $a_{n-1}=b_{n-1}$ it follows that $a_n=2a_{n-1}+1=2b_{n-1}+1=b_n$; so, by induction, the two solutions are equal.
:::

::: aside c4-00-007
+++ body
If we have no initial condition, is the solution unique?
+++ more_label
Answer
+++ more
No. Every sequence of the form $a_n=c\,2^n-1$ satisfies $a_n=2a_{n-1}+1$, and only the initial condition determines $c$ ($a_1=1$ means $c=1$).
:::

::: paragraph c4-00-008
+++ text
As we know, the answers to counting problems are not always sequences in one variable; we may meet a counting problem in which several variables are involved. As famous examples of this kind we can mention the nine problems that we dealt with in the last chapter. When we want to examine the number of ways of placing $r$ balls in $n$ boxes, we certainly meet an answer of the form $a_{r,n}$. For example, the Stirling numbers of the first and second kinds, that is, ${r\brack n}$ and ${r\brace n}$, are examples of sequences in two variables.
:::

::: paragraph c4-00-009
+++ text
In such cases the value of $a_{r,n}$ may be determined by the previous values $a_{r,1}$, $\ldots$, $a_{r,n-1}$, or the value of $a_{r,n}$ may be connected with the previous values $a_{1,n}$, $\ldots$, $a_{r-1,n}$. If this happens, we can in fact regard one of the variables as an arbitrary parameter and define a new sequence, which has one variable and is obtained recurrently. For instance, in the first case we can consider the sequence $b_n$ given by $b_n=a_{r,n}$ for an arbitrary but fixed parameter $r$, and in the second case we can define the sequence $c_r$ by $c_r=a_{r,n}$ for an arbitrary but fixed parameter $n$.
:::

::: paragraph c4-00-010
+++ text
In practice, however, we meet problems that are not so simple; that is, the value of $a_{r,n}$ is connected with the values $a_{r,1}$, $\ldots$, $a_{r,n-1}$ and the values $a_{1,n}$, $\ldots$, $a_{r-1,n}$, and even with values such as $a_{r-1,n-1}$ in which both variables have changed. For example, by @thm-stirling2-rec the sequence $a_{r,n}={r\brace n}$ satisfies the recurrence relation
$$a_{r,n}=a_{r-1,n-1}+na_{r-1,n}$$
In any case, recurrence relations of this sort, too, are obtained by an inductive process when we answer a counting question.
:::

::: paragraph c4-00-011
+++ text
In solving counting problems by means of recurrence relations, three things are of special importance. The first is to be able to *guess* the recurrence relation. The second is to be able to *prove* the relation that we have guessed. And, most important of all, we should be able to find an *explicit solution* for it, if there is one. In this chapter we shall attend to all three.
:::

::: aside c4-00-012
+++ body
In the problem of the Tower of Hanoi, for instance, we came across all three.
:::

::: paragraph c4-00-013
+++ text
In this edition three labs have been added to this chapter: *Eulerian Numbers*, in which you build the triangle of Eulerian numbers and see the permutations of each cell with their signs of ascent and descent; *Catalan in Four Guises*, which shows one Catalan object at the same time as a bracketing, a triangulation, a path and the movements of wagons in a tunnel; and *The Recurrence Solver*, which, for any linear recurrence with constant coefficients, puts side by side the terms, the roots of the characteristic equation, the explicit solution and the generating function.
:::

## c4-01 | 4.1 | Finding Recurrence Relations

::: quote c4-01-000 {"image": "local:wiener.jpg"}
+++ years
1894–1964
+++ text
One of the chief duties of a mathematician in acting as an advisor to scientists is to discourage them from expecting too much of mathematicians.
+++ author
Norbert Wiener
:::

::: paragraph c4-01-001
+++ text
We have already seen examples of counting problems that lead to recurrence relations: the Tower of Hanoi (@exm-hanoi), squares (@exm-squares), Catalan's problem (@exm-catalan), little Tetris (@thm-tetris), the Fibonacci sequence (@thm-fib-matrix), derangements (@thm-derangement), necklaces (@exm-necklace), partitions of integers (@thm-partition-rec) and the Stirling numbers (@thm-stirling2-rec and @thm-stirling1-rec). But it would do no harm to try our hand at a few more.
:::

::: paragraph c4-01-002
+++ text
Interesting examples of recurrence relations can be seen in finding the number of permutations of some special kind. As we saw in @thm-derangement, the problem of finding the number of derangements is an example of this sort. The interesting point in this example is how important the initial condition of the problem can be in determining the sequence. We saw that the number of derangements, $D_n$, satisfies the recurrence relation
$$D_n=(n-1)(D_{n-1}+D_{n-2})$$
where the initial condition of the problem is $D_1=0$ and $D_2=1$. In this way the next terms of the sequence can be found. The first few values are
$$D_1=0,\ D_2=1,\ D_3=2,\ D_4=9,\ D_5=44,\ D_6=265,\ D_7=1854,\ D_8=14833,\ \ldots$$
:::

::: paragraph c4-01-003
+++ text
On the other hand, the sequence $a_n=n!$ satisfies this very same recurrence relation! One easily sees that
$$a_n=n!=(n-1)(n-2)!\,n=(n-1)(n-2)!\,(n-1+1)=(n-1)\bigl((n-1)!+(n-2)!\bigr)=(n-1)(a_{n-1}+a_{n-2}).$$
So $D_n$ and $n!$ both satisfy one recurrence relation, and what makes these two sequences so completely different from each other is their initial values. For $D_n$ we have $D_1=0$ and $D_2=1$, and for $a_n=n!$ we have $a_1=1$ and $a_2=2$. This shows that the initial values of a sequence can have a great effect on its shape. Here the sequence $a_n$ is determined by the explicit relation $a_n=n!$, and $D_n$ is given by the explicit formula
$$D_n=n!\sum_{k=0}^n\frac{(-1)^k}{k!}$$
:::

::: paragraph c4-01-004
+++ text
Since $D_n$ and $n!$ both satisfy the same recurrence relation, $D_n$ is sometimes denoted by the symbol $n¡$ and called the [subfactorial]{.gls key=subfactorial} of the number $n$. Hence $n¡=(n-1)\bigl((n-1)¡+(n-2)¡\bigr)$, and its explicit value is given by $n¡=n!\sum_{k=0}^n\frac{(-1)^k}{k!}$.
:::

::: aside c4-01-005
+++ body
*When you come to the symbol ¡ there is no need to turn the book through 180 degrees. The sign has been printed correctly!* 🙃
:::

::: paragraph c4-01-006
+++ text
In @thm-partition-rec we found a recurrence relation for the number of partitions of $r$ into $n$ numbers, that is, $\Pi(r,n)$. Now we prove another recurrence relation for the same sequence.
:::

::: theorem c4-01-007 {"label": "partition-rec2"}
+++ body
Let $r$ and $n$ be natural numbers with $r\geqslant n$. Then
$$\Pi(r,n)=\Pi(r-1,n-1)+\Pi(r-n,n),$$
where, as in @thm-partition-rec, we put $\Pi(0,0)=1$, and $\Pi(r,0)=0$ for $r\geqslant1$, and $\Pi(r,n)=0$ for $n>r$.
:::

::: proof c4-01-008 {"of": "thm-partition-rec2"}
+++ body
We know that $\Pi(r,n)$ is the number of ways of placing $r$ identical balls in $n$ identical boxes so that no box is empty. When $r$ balls are placed in $n$ boxes, two cases may occur; **either** there is a box that contains exactly $1$ ball **or** there are at least $2$ balls in every box.

If there is a box containing exactly $1$ ball, then the rest of the balls must be placed in the rest of the boxes, which can be done in $\Pi(r-1,n-1)$ ways. And if there are to be at least $2$ balls in every box, then we put $1$ ball in each box and place the remaining $r-n$ balls in the boxes in such a way that every box gets at least $1$ ball. This can be done in $\Pi(r-n,n)$ ways. Hence, by the rule of sum, the claim follows.
:::

::: aside c4-01-009
+++ body
(2026 edition) In the earlier editions this result appeared under the title "A *false* recurrence relation proved by a *wrong* method", and the reader was asked to find the fault in the proof. But the result is true, and so is the proof! (Direct counting confirms the relation for all $r\leqslant30$.) The two cases "there is a box with exactly one ball" and "all the boxes have at least two balls" are disjoint and cover all the possibilities, and in both cases the correspondences are one-to-one. In its place we have put here a claim that really is false, with a proof that really is wrong.<br>

*For all* $r$ *and* $n$ *we have* $\Pi(r,n)=\Pi(r-1,n-1)+\Pi(r-1,n)$. 😜
+++ why_label
Where is the mistake?
+++ why
The balls are identical; so "the $r$th ball" has no meaning, and this is the argument that was right for ${r\brace n}$ (with distinct balls). When we add a ball to "one of the boxes", for each arrangement we have several choices, which may lead to different partitions, and on the other hand one partition may be made from several different arrangements. For example, $\Pi(5,2)=2$ (namely $4+1$ and $3+2$), but $\Pi(4,1)+\Pi(4,2)=1+2=3$.
+++ more_label
Proof
+++ more
**Either** the $r$th ball is alone in a box, and then the others are arranged in $\Pi(r-1,n-1)$ ways, **or** it is in a box with other balls; in this case we arrange the other $r-1$ balls in $n$ boxes in $\Pi(r-1,n)$ ways and add the $r$th ball to one of the boxes.
:::

::: aside c4-01-010
+++ body
In how many ways can $r$ identical balls be placed in $n$ identical boxes so that there are at least $k$ balls in every box?
+++ more_label
Answer
+++ more
$\Pi\bigl(r-n(k-1),n\bigr)$: first put $k-1$ balls in each box.
:::

::: paragraph c4-01-011
+++ text
We saw that the number of partitions of a set with $r$ elements into $n$ nonempty sets is given by the Stirling numbers of the second kind, which are denoted by ${r\brace n}$, read "$r$ subset $n$". So one can say that the number of partitions of a set with $r$ elements (into $1$ **or** $2$ **or** $\ldots$ **or** $r$ sets) is $\sum_{n=1}^r{r\brace n}$. We denote this number by $B_r$. See the following definition.
:::

::: definition c4-01-012 {"label": "bell"}
+++ body
Let $r\in\mathbb{N}$. We denote the number of partitions of $\{1,2,\ldots,r\}$ by $B_r$. These numbers are called the [Bell numbers]{.gls key=bell-number}. We agree that $B_0=1$.
:::

::: example c4-01-013 {"label": "b3"}
+++ body
Determine the value of $B_3$ and write down all the partitions of $\{1,2,3\}$.
+++ sol
The number of partitions of a set with $3$ elements is $5$, and they are
$$\{1,2,3\},\quad\{1\}\cup\{2,3\},\quad\{2\}\cup\{1,3\},\quad\{3\}\cup\{1,2\},\quad\{1\}\cup\{2\}\cup\{3\}.$$
:::

::: figure c4-01-014 {"label": "bell4", "image": "local:bell4"}
+++ caption
The fifteen partitions of the set $\{1,2,3,4\}$, so $B_4=15$. Each number is a vertical line, and the lines of one part are joined at the top (in the style of the Genji symbols; see the history below). The partitions stand in four rows according to the number of their parts: ${4\brace1}=1$, ${4\brace2}=7$, ${4\brace3}=6$ and ${4\brace4}=1$.
+++ alt
The fifteen partitions of a four-element set, the members of each part being joined by a line
:::

::: paragraph c4-01-015
+++ text
This number is equal to the number of [equivalence relations]{.gls key=equivalence-relation} on $\{1,2,\ldots,r\}$. An equivalence relation on a set $X$ is a relation that is *reflexive*, *symmetric* and *transitive*; in other words, a relation $\sim$ on $X$ is called an equivalence relation if for every $x\in X$ we have $x\sim x$ (it is reflexive); for all $x,y\in X$, if $x\sim y$ then $y\sim x$ (it is symmetric); and for all $x,y,z\in X$, if $x\sim y$ and $y\sim z$ then $x\sim z$ (it is transitive). For example, $=$ is an equivalence relation on the set of real numbers.
:::

::: aside c4-01-016
+++ body
Is the relation of being a brother, among human beings, a symmetric relation?
+++ more_label
Answer
+++ more
No! Ali is Zahra's brother, but just try calling Zahra Ali's brother. 😉 (The relation of being *siblings* is symmetric.)
:::

::: paragraph c4-01-017
+++ text
There is a one-to-one correspondence between the partitions of a set and the equivalence relations on it; for a partition $X_1$, $\ldots$, $X_n$ of the set $X$ it is enough to define the relation $\sim$ in this way: $x\sim y$ if and only if $x$ and $y$ both lie in one of the sets $X_i$. On the other hand, for a given equivalence relation $\sim$ on $X$, we can consider the sets $[x]_\sim=\{y\in X: y\sim x\}$. These sets form a partition of $X$.
:::

::: paragraph c4-01-018
+++ text
So the problem of finding the number of partitions of a set with $r$ elements, that is, of finding $B_r$, is equivalent to the problem of finding the number of equivalence relations on that set. As we said above, this number is
$$B_r=\sum_{n=1}^r{r\brace n}.$$
But this sequence can also be computed by another recurrence relation.
:::

::: theorem c4-01-019 {"label": "bell-rec"}
+++ body
Let $r$ be a nonnegative integer. Then
$$B_{r+1}=\sum_{n=0}^r\binom rnB_n.$$
:::

::: proof c4-01-020 {"of": "thm-bell-rec"}
+++ body
We consider the number $1$. In the partition this number may have come in one set with $n$ other elements of $\{1,2,\ldots,r+1\}$, where $n$ can be $0$ **or** $1$ **or** $\ldots$ **or** $r$.

But for $1$ to come in one set with $n$ other elements, we must first choose $n$ elements from among the others (that is, $2$ to $r+1$) **and** partition the remaining elements. This can be done in $\binom rn$ **multiplied by** $B_{(r+1)-(n+1)}$ ways (because the number of remaining elements, which have to be partitioned, is $(r+1)-(n+1)$). So we have
$$B_{r+1}=\sum_{n=0}^r\binom rnB_{r-n}=\sum_{n=0}^r\binom r{r-n}B_{r-n}=\sum_{n=0}^r\binom rnB_n.$$
:::

::: paragraph c4-01-021
+++ text
With this relation one can easily make the table of the Bell numbers:
$$B_0=1,\ B_1=1,\ B_2=2,\ B_3=5,\ B_4=15,\ B_5=52,\ B_6=203,\ B_7=877,\ B_8=4140,\ \ldots$$
:::

::: history c4-01-022
+++ body
Before Eric Temple Bell wrote about these numbers in the 1930s, the courtiers of Japan in the Edo period had a game called *genji-ko* (the Genji incense game): five packets of incense were burnt, and the players had to guess which of the packets had had the same scent. Every answer is a partition of a set with five elements, and for each of them a symbol was drawn, made of five vertical lines joined at the top; $52$ symbols, that is, $B_5=52$, each of them called by the name of one of the chapters of *The Tale of Genji*. @fig-bell4 shows the same symbols for four packets.
:::

::: code c4-01-023 {"lang": "python", "runnable": true}
+++ code
from math import comb

def partitions(s):                       # all the partitions of the list s
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):          # first joins one of the parts
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p              # or it makes a new part

B = [1]                                  # B_{r+1} = sum C(r,n) B_n
for r in range(12):
    B.append(sum(comb(r, n) * B[n] for n in range(r + 1)))
print(B)
print([sum(1 for _ in partitions(list(range(r)))) for r in range(9)])
for p in partitions([1, 2, 3]):
    print(p)
:::

::: paragraph c4-01-024
+++ text
Before we turn to more complicated recurrence relations, let us examine a few simple examples. We recall that, by the rule of product, the number of sequences of $r$ letters in which every letter can have $n$ different values is $n^r$. This is also the number of ways of placing $r$ distinct balls in $n$ distinct boxes.
:::

::: aside c4-01-025
+++ body
At most how many sequences of $r$ letters can be made with the letters $1$ to $n$ so that any two different sequences differ in at least two places?
+++ more_label
Answer
+++ more
$n^{r-1}$. If two sequences have the same first $r-1$ letters, they differ in one place only; so we have at most $n^{r-1}$ sequences. On the other hand, the $n^{r-1}$ sequences whose last letter is the remainder of the sum of the first $r-1$ letters on division by $n$ (plus $1$) satisfy the condition. This is the very idea of the *check digit* in identity numbers and bank card numbers.
:::

::: example c4-01-026 {"label": "no00"}
+++ body
Find the number of sequences of $r$ digits with the digits $0$ and $1$ in which $00$ does not occur.
+++ sol
For $r=1,2,3,4$ these sequences are
$$\begin{aligned}&0,1.\\&01,10,11.\\&010,011,101,110,111.\\&0101,0110,0111,1010,1011,1101,1110,1111.\end{aligned}$$
If we want to write the suitable sequences of $5$ digits, we must put at their left end **either** $0$ **or** $1$. If we put $0$ at the left, then the digit after it must be $1$ (since $00$ must not occur), and so we must have $01$ at the left. Thus $3$ other digits remain, which, by the cases above, can be written in $5$ ways. But if we want to put $1$ at the left, then $4$ other digits remain, which can be written in $8$ ways. So the required sequences of $5$ digits are
$$\begin{aligned}&01010,01011,01101,01110,01111,\\&10101,10110,10111,11010,11011,11101,11110,11111.\end{aligned}$$
In general, the required sequences of $r$ digits are obtained by adding $01$ at the left of the suitable sequences of $r-2$ digits **or** by adding $1$ at the left of the suitable sequences of $r-1$ digits. So if $a_r$ is the answer to the problem, we have
$$a_r=a_{r-1}+a_{r-2}.$$
With $a_1=2$ and $a_2=3$, this is the Fibonacci sequence itself, two steps ahead.
:::

::: paragraph c4-01-027
+++ text
In the next example we put another condition on the sequences and find their number. The aim is that, with these examples, you should gain some experience in finding recurrence relations.
:::

::: example c4-01-028 {"label": "no20"}
+++ body
Find the number of sequences of $r$ digits with the digits $0$, $1$ and $2$ in which no digit $0$ comes to the right of a digit $2$.
+++ sol
The question means that if the digit $2$ occurs somewhere in the sequence, the digits after it (that is, all those that stand to the right of the digit $2$) cannot be $0$. To make the question clear, we list the various cases for $r=1,2,3$:
$$\begin{aligned}&0,1,2.\\&00,01,02,10,11,12,21,22.\\&000,001,002,010,011,012,021,022,100,101,102,110,111,112,121,122,211,212,221,222.\end{aligned}$$
To write a sequence of $4$ digits, the leftmost digit can be $0$ **or** $1$ **or** $2$. If the leftmost digit is $0$, then, by the cases written above, the other $3$ digits can be written in $20$ ways. Likewise, if the leftmost digit is $1$, we can write the other $3$ digits in $20$ ways. But if the leftmost digit is $2$, then no $0$ may occur after it, and so the following digits must be $1$ or $2$, which can be written in $2^3$ ways. Hence we have $20+20+8=48$ sequences of $4$ digits.

In general, if we denote the answer to the problem by $a_r$, by the same argument about the leftmost digit we have
$$a_r=2a_{r-1}+2^{r-1}.$$
But by another argument one can determine the value of $a_r$ explicitly. It is enough to look at the first occurrence of the number $2$. If the first occurrence of $2$ is in the $n$th digit, then the digits before it are $0$ **or** $1$ (since this is the first occurrence of $2$) and the digits after it are $1$ or $2$ (since after the occurrence of $2$ we must not have $0$). So each of the remaining digits (other than the $n$th digit) is determined in $2$ ways, and as a result we have $2^{r-1}$ cases. But $n$ can be $1$ **or** $2$ **or** $\ldots$ **or** $r$. So the number of these cases is $r\cdot2^{r-1}$. But we have forgotten something! It may be that $2$ has not occurred at all. The number of these cases is $2^r$. To sum up,
$$a_r=r\cdot2^{r-1}+2^r=(r+2)2^{r-1}.$$
:::

::: aside c4-01-029
+++ body
In the same way, argue about the rightmost digit and find the recurrence relation. Check also that the explicit answer $(r+2)2^{r-1}$ satisfies the recurrence relation $a_r=2a_{r-1}+2^{r-1}$.
:::

::: aside c4-01-030
+++ body
If we use the digits $0$, $1$, $\ldots$, $n$, how many sequences are there with this condition (that is, with no $0$ to the right of an $n$)?
+++ more_label
Answer
+++ more
By the same argument of "the first $n$": $n^r+r\,n^{r-1}$; if the first $n$ is in the $k$th place, then each of the $k-1$ digits before it has $n$ possibilities (the digits $0$ to $n-1$) and each of the $r-k$ digits after it has $n$ possibilities (the digits $1$ to $n$).
:::

::: paragraph c4-01-031
+++ text
The next example is a little harder. But only a little!
:::

::: example c4-01-032 {"label": "last2"}
+++ body
Find the number of sequences of $r$ digits with the digits $0$, $1$ and $2$ in which the digit $2$ occurs at least once and no digit $0$ comes to the right of the *last* occurrence of $2$.
+++ sol
In other words, we want to find the number of sequences in which, when we move from left to right and arrive at the last occurrence of $2$, no $0$ is seen after it. For the first $3$ values of $r$ these sequences are
$$\begin{aligned}&2.\\&02,12,21,22.\\&002,012,021,022,102,112,121,122,202,211,212,221,222.\end{aligned}$$
If we want to write the suitable sequences of $r$ digits and we look at their leftmost digit, this digit is $0$ **or** $1$ **or** $2$. If the leftmost digit is $0$ or $1$, then the other $r-1$ digits can be written in $a_{r-1}$ ways. But if the leftmost digit is $2$, then besides the $a_{r-1}$ suitable sequences of $r-1$ digits we can also put after the $2$ the sequence that consists of $r-1$ times the digit $1$. As a result
$$a_r=a_{r-1}+a_{r-1}+(a_{r-1}+1)=3a_{r-1}+1.$$
On the other hand, we can find another recurrence relation for the same sequence by considering the rightmost digit. This digit cannot be $0$, because the digit $2$ has certainly occurred in the sequence of $r-1$ digits to its left. If we take the rightmost digit to be $1$, then the $r-1$ digits before it are determined in $a_{r-1}$ ways, and if the rightmost digit is $2$, then the digits before it are determined in $3^{r-1}$ ways. So $a_r$ also satisfies the recurrence relation
$$a_r=a_{r-1}+3^{r-1}$$

Then again, the value of $a_r$ can be determined by looking at the last occurrence of $2$. If the digit $2$ occurs for the last time in the $n$th place of the sequence, the digits before it can be $0$ **or** $1$ **or** $2$ **and** the digits after it must be $1$. So there are $3^{n-1}$ **multiplied by** $1$ possible cases. But $n$ can be $1$ **or** $2$ **or** $\ldots$ **or** $r$. As a result
$$a_r=\sum_{n=1}^r3^{n-1}=\frac{3^r-1}2.$$
:::

::: aside c4-01-033
+++ body
Can you find an explicit solution for the recurrence relation $a_r=3a_{r-1}+1$? What about $a_r=a_{r-1}+3^{r-1}$? (See Section 4.4.)
:::

::: paragraph c4-01-034
+++ text
Now that we have found the answer to this question explicitly, we can easily arrive at the same answer by a simpler argument. Before that, see the following example, so that you may discover in it the simpler argument that we claim to have.
:::

::: example c4-01-035 {"label": "ternary3"}
+++ body
Write down all the sequences of $3$ digits with the digits $0$, $1$ and $2$.
+++ sol
We use a method by which we can better recognise the sequences in which no $0$ occurs after the last $2$. For this purpose we write the sequences in the following form:
$$\begin{array}{ccc}&&111\\000&\leftrightarrow&222\\001&\leftrightarrow&221\\010&\leftrightarrow&212\\011&\leftrightarrow&211\\020&\leftrightarrow&202\\100&\leftrightarrow&122\\101&\leftrightarrow&121\\110&\leftrightarrow&112\\120&\leftrightarrow&102\\200&\leftrightarrow&022\\201&\leftrightarrow&021\\210&\leftrightarrow&012\\220&\leftrightarrow&002\end{array}$$
Look at the right-hand column. All the sequences of the right-hand column, except the lonely one at the top, are wanted. In other words, if we put the sequence $111$ aside, then opposite every unwanted sequence there stands a wanted one. So the number of wanted sequences is $\frac{3^3-1}2$. Note that, in writing this one-to-one correspondence, we have replaced in the sequences on the left the digit $0$ by $2$ and the digit $2$ by $0$. There is just one sequence here whose head is left without a hat: the sequence all of whose digits are $1$.
:::

::: theorem c4-01-036 {"label": "last2"}
+++ body
Let $r$ be a natural number. The number of sequences of $r$ digits with the digits $0$, $1$ and $2$ in which the number $2$ occurs at least once and no digit $0$ comes after the last occurrence of $2$ is $\frac{3^r-1}2$.
:::

::: proof c4-01-037 {"of": "thm-last2"}
+++ body
We put aside the sequence whose $r$ digits are all $1$. For every other sequence, we make the corresponding sequence by putting $0$ in place of its $2$s and $2$ in place of its $0$s. In this way an arbitrary sequence is wanted if and only if the sequence corresponding to it is unwanted (why?). So among the $3^r-1$ sequences that we have in hand, the number of unwanted sequences is equal to the number of wanted ones, and hence half of them are wanted.
:::

::: aside c4-01-038
+++ body
Why? Look at the last digit that is not $1$!
+++ more_label
Answer
+++ more
In a sequence whose digits are not all $1$, the last digit other than $1$ is either $0$ or $2$. The sequence is wanted only when this digit is $2$ (after it only $1$s have come, and there is no $0$ after the last $2$; and if this digit is $0$, then either we have no $2$ at all or the last $2$ comes before this $0$). Interchanging $0$ and $2$ turns this very digit from $2$ into $0$ and vice versa.
:::

::: aside c4-01-039
+++ body
Generalise this result to the sequences of $r$ digits with the digits $0$, $1$, $\ldots$, $n$ in which $n$ occurs at least once and no digit $0$ comes after the last occurrence of $n$.
:::

::: code c4-01-040 {"lang": "python", "runnable": true}
+++ code
from itertools import product

def count(r, ok):
    return sum(1 for w in product('012', repeat=r) if ok(''.join(w)))

no00   = lambda w: '00' not in w and set(w) <= {'0', '1'}
no20   = lambda w: '0' not in w[w.find('2'):] if '2' in w else True
last2  = lambda w: '2' in w and '0' not in w[w.rfind('2'):]

for r in range(1, 9):
    print(r, count(r, no00), count(r, no20), (r + 2) * 2 ** (r - 1),
          count(r, last2), (3 ** r - 1) // 2)
:::

## c4-02 | 4.2 | Ascents and Descents

::: paragraph c4-02-000
+++ text
More complicated recurrence relations arise when the sequence that answers the problem has more than one variable, or when the answer is determined by two different sequences that are connected with each other recurrently. We now turn to sequences with more than one variable. Of course we have already seen many examples of this sort. For instance, if we take $a_{r,n}$ to be $\binom rn$, then by Khayyam's triangle we know that this sequence satisfies the recurrence relation
$$a_{r,n}=a_{r-1,n-1}+a_{r-1,n}$$
Also the sequence $b_{r,n}=P(r,n)$ satisfies the recurrence relation
$$b_{r,n}=nb_{r-1,n-1}+b_{r-1,n}$$
(@thm-pascal-p, with $r$ and $n$ in place of the letters used there). Other sequences of this kind whose recurrence relations are known to us are $c_{r,n}={r\brace n}$ and $d_{r,n}={r\brack n}$, which satisfy the recurrence relations
$$c_{r,n}=c_{r-1,n-1}+nc_{r-1,n},\qquad d_{r,n}=d_{r-1,n-1}+(r-1)d_{r-1,n}$$
We remember that these sequences came from the problem of placing $r$ distinct balls in $n$ identical boxes so that no box is left empty; in the first we merely put the balls in the boxes, and in the second we arranged the balls of each box round a circle. If we want to put the balls of each box one behind another in a queue, what sequence will arise? See the following definition.
:::

::: definition c4-02-001 {"label": "lah"}
+++ body
Let $r$ and $n$ be natural numbers. We denote by ${r\atopwithdelims|| n}$ the number of ways of placing $r$ distinct balls in $n$ identical boxes so that the boxes are not empty and the balls in each box are arranged in a queue, and we read it "$r$ queue $n$".
:::

::: aside c4-02-002
+++ body
In English books these numbers are called the *Lah numbers*, and they are explicitly equal to $\binom{r-1}{n-1}\frac{r!}{n!}$. Can you prove this explicit formula by a combinatorial argument?
+++ more_label
One way
+++ more
Arrange the $r$ balls in a queue in $r!$ ways **and** cut the queue into $n$ nonempty queues with $n-1$ walls in the $r-1$ gaps between the balls ($\binom{r-1}{n-1}$ ways). Since the boxes are identical, every arrangement has been counted $n!$ times (once for each order of the queues).
:::

::: theorem c4-02-003 {"label": "lah-rec"}
+++ body
Let $r$ and $n$ be natural numbers greater than or equal to $2$. Then
$${r\atopwithdelims|| n}={r-1\atopwithdelims|| n-1}+(n+r-1){r-1\atopwithdelims|| n}.$$
:::

::: proof c4-02-004 {"of": "thm-lah-rec"}
+++ body
We consider ball number $1$. **Either** this ball is alone in a box **or** there is another ball too in the box that contains it. If this ball is alone in a box, then we must place the rest of the balls in the rest of the boxes, which can be done in ${r-1\atopwithdelims|| n-1}$ ways. And if there is to be another ball in the box containing this ball, then we must place the rest of the balls in all the boxes (in ${r-1\atopwithdelims|| n}$ ways) **and** this ball can come at the head of the queue of any box (in $n$ ways) **or** it can stand behind one of the other balls in one of the queues (in $r-1$ ways). Hence, by the rule of sum and the rule of product, the claim follows.
:::

::: aside c4-02-005
+++ body
Let $a_{r,n}$ be ${r\atopwithdelims|| n}-{r-1\atopwithdelims|| n-1}$. Which recurrence relation does the sequence $\{a_{r,n}\}$ satisfy?
:::

::: aside c4-02-006
+++ body
*In how many ways can* $30$ *different balls be put in* $5$ *different boxes so that the first and the fourth boxes get an even number of balls and the other boxes an odd number?* 🤔
+++ more_label
Answer
+++ more
In no way at all! Three boxes have an odd number of balls and two boxes an even number, so the total number of balls is odd and cannot be $30$. (If in place of $30$ we put an odd number such as $31$, the answer is the coefficient of $\frac{x^{31}}{31!}$ in the exponential generating function $\cosh^2x\,\sinh^3x$; see Section 4.5.)
:::

::: paragraph c4-02-007
+++ text
It is still worth looking at other examples of finding recurrence relations in order to answer counting problems. We do not forget that *guessing*, *proving* and *solving* recurrence relations are the three important matters that we mean to deal with in this chapter, and that in this section we are attending to the first two.
:::

::: paragraph c4-02-008
+++ text
To make the statement of the next problem, and the result that we are after, more tangible, let us first examine the following example together.
:::

::: example c4-02-009 {"label": "updown4"}
+++ body
Write down all the permutations of the four numbers $1$, $2$, $3$ and $4$, and, by putting the signs $\uparrow$ and $\downarrow$ between the consecutive terms of each permutation, show whether the term on the left ascends to reach the term after it or descends.
+++ sol
For example, if we consider the permutation $1342$, we must put the sign $\uparrow$ between $1$ and $3$, because the term on the left must ascend to reach the next term. Between $3$ and $4$ we must do the same, but from $4$ to $2$ we must have a descent. So we write $1\uparrow3\uparrow4\downarrow2$. In this way the list of all the permutations of the four numbers $1$, $2$, $3$ and $4$ is as follows:
$$\begin{array}{llll}
1\uparrow2\uparrow3\uparrow4 & 1\uparrow2\uparrow4\downarrow3 & 1\uparrow3\downarrow2\uparrow4 & 1\uparrow3\uparrow4\downarrow2\\
1\uparrow4\downarrow2\uparrow3 & 1\uparrow4\downarrow3\downarrow2 & 2\downarrow1\uparrow3\uparrow4 & 2\downarrow1\uparrow4\downarrow3\\
2\uparrow3\downarrow1\uparrow4 & 2\uparrow3\uparrow4\downarrow1 & 2\uparrow4\downarrow1\uparrow3 & 2\uparrow4\downarrow3\downarrow1\\
3\downarrow1\uparrow2\uparrow4 & 3\downarrow1\uparrow4\downarrow2 & 3\downarrow2\downarrow1\uparrow4 & 3\downarrow2\uparrow4\downarrow1\\
3\uparrow4\downarrow1\uparrow2 & 3\uparrow4\downarrow2\downarrow1 & 4\downarrow1\uparrow2\uparrow3 & 4\downarrow1\uparrow3\downarrow2\\
4\downarrow2\downarrow1\uparrow3 & 4\downarrow2\uparrow3\downarrow1 & 4\downarrow3\downarrow1\uparrow2 & 4\downarrow3\downarrow2\downarrow1
\end{array}$$
Counting the signs $\uparrow$, we see that we have $1$ permutation with no ascent, $11$ permutations with one ascent, $11$ permutations with two ascents and $1$ permutation with three ascents.
:::

::: paragraph c4-02-010
+++ text
The question that now arises is how many of the permutations that can be written with the numbers $1$, $\ldots$, $r$ show the sign of ascent $n$ times.
:::

::: aside c4-02-011
+++ body
How many signs of descent shall we have then?
+++ more_label
Answer
+++ more
$r-1-n$; because between $r$ numbers there are $r-1$ signs.
:::

::: definition c4-02-012 {"label": "eulerian"}
+++ body
Let $r$ be a natural number and $n$ a nonnegative integer. We denote by $\genfrac\langle\rangle{0pt}{}{r}{n}$ the number of permutations of the numbers $1$, $\ldots$, $r$ in which we have $n$ ascents. These numbers are called the [Eulerian numbers of the first order]{.gls key=eulerian-number}.
:::

::: theorem c4-02-013 {"label": "eulerian-rec"}
+++ body
Let $r\geqslant2$ be a natural number and $0\leqslant n\leqslant r-1$. Then
$$\genfrac\langle\rangle{0pt}{}{r}{n}=(r-n)\genfrac\langle\rangle{0pt}{}{r-1}{n-1}+(n+1)\genfrac\langle\rangle{0pt}{}{r-1}{n},$$
where $\genfrac\langle\rangle{0pt}{}{r-1}{-1}=0$ and $\genfrac\langle\rangle{0pt}{}{r-1}{r-1}=0$.
:::

::: proof c4-02-014 {"of": "thm-eulerian-rec"}
+++ body
We consider a permutation $i_1i_2\ldots i_{r-1}$ of the numbers $1$, $\ldots$, $r-1$. If the sign $\uparrow$ stands between two consecutive numbers $i_ki_{k+1}$ of this permutation and we put the number $r$ between those two, then this part of the permutation turns into $i_k\uparrow r\downarrow i_{k+1}$; that is, in this way the number of signs $\uparrow$ does not change. But if the sign between these two consecutive numbers of the permutation is $\downarrow$, then by turning this part into $i_k\uparrow r\downarrow i_{k+1}$ we in fact add one to the number of signs $\uparrow$. Also, putting $r$ at the left end of a permutation makes no change in the number of signs $\uparrow$, but if we put $r$ at its right end, the number of $\uparrow$s goes up by one.

So when $r$ is added to a permutation, two cases may arise; the number of $\uparrow$s does not change or it goes up by one. If we put $r$ at the left end of the permutation **or** in places where $\uparrow$ has occurred, the number of $\uparrow$s does not change, and if we put $r$ at the right end of the permutation **or** in places where $\downarrow$ has occurred, the number of $\uparrow$s goes up by one.

As a result, to make a permutation of $r$ numbers with $n$ ascents, **either** we choose a permutation of $r-1$ numbers with $n$ ascents (in $\genfrac\langle\rangle{0pt}{}{r-1}{n}$ ways) **and** add $r$ in such a way that the number of ascents does not change (in $1+n$ ways: the left end or one of the $n$ ascents) **or** we choose a permutation of $r-1$ numbers with $n-1$ ascents (in $\genfrac\langle\rangle{0pt}{}{r-1}{n-1}$ ways) **and** add $r$ in such a way that the number of ascents goes up by one (in $1+(r-2)-(n-1)=r-n$ ways: the right end or one of the descents). Since every permutation of $r$ numbers is made, in one way only, from exactly one permutation of $r-1$ numbers (the one we get by deleting $r$), the claim holds.
:::

::: aside c4-02-015
+++ body
What is your answer in this theorem if the numbers have been written round a circle?
:::

::: paragraph c4-02-016
+++ text
This theorem shows that the sequence $a_{r,n}=\genfrac\langle\rangle{0pt}{}{r}{n}$ satisfies the recurrence relation
$$a_{r,n}=(r-n)a_{r-1,n-1}+(n+1)a_{r-1,n}$$
Another interesting point is that these numbers are, in a way, symmetric. The result that follows is something like the identity $\binom nk=\binom n{n-k}$, whose proof we have already seen (@thm-sym).
:::

::: theorem c4-02-017 {"label": "eulerian-sym"}
+++ body
Let $r$ be a natural number and $0\leqslant n\leqslant r-1$. Then
$$\genfrac\langle\rangle{0pt}{}{r}{n}=\genfrac\langle\rangle{0pt}{}{r}{r-1-n}.$$
:::

::: proof c4-02-018 {"of": "thm-eulerian-sym"}
+++ body
We consider the permutation $i_1\ldots i_r$. If this permutation has $n$ ascents, then its *reflection*, that is, the permutation $i_r\ldots i_1$, will have $(r-1)-n$ ascents, because the signs $\uparrow$ turn into $\downarrow$ and vice versa (we note that the total number of signs is $r-1$, and when we have $n$ ascents, we must have $(r-1)-n$ descents). So reflection in fact sets up a one-to-one correspondence between the permutations with $n$ ascents and the permutations with $(r-1)-n$ ascents, and hence the claim holds.
:::

::: aside c4-02-019
+++ body
Using the recurrence relation of @thm-eulerian-rec, make a triangle like Khayyam's triangle and show how the result of @thm-eulerian-sym makes the numbers of that triangle symmetric. (The lab further down in this section does just this.)
:::

::: paragraph c4-02-020
+++ text
There are of course other results about the Eulerian numbers, which are usually proved by a combinatorial argument. Here is another simple example.
:::

::: theorem c4-02-021 {"label": "eulerian-sum"}
+++ body
Let $r$ be a natural number. Then
$$\sum_{n=0}^{r-1}\genfrac\langle\rangle{0pt}{}{r}{n}=r!.$$
:::

::: proof c4-02-022 {"of": "thm-eulerian-sum"}
+++ body
Every permutation can have $0$ ascents **or** $1$ ascent **or** $\ldots$ **or** $r-1$ ascents. So the claim clearly holds.
:::

::: paragraph c4-02-023
+++ text
It is obvious that $\genfrac\langle\rangle{0pt}{}{r}{0}=\genfrac\langle\rangle{0pt}{}{r}{r-1}=1$. The permutation with no ascent at all is $r\,(r-1)\ldots1$, and the permutation with $r-1$ ascents is $1\,2\ldots r$. There are also other identities about the Eulerian numbers and their connection with the Stirling numbers, which will be introduced in the exercises. The first few rows of the triangle of Eulerian numbers are as follows:
$$\begin{array}{ccccccccccc}
&&&&&1&&&&&\\
&&&&1&&1&&&&\\
&&&1&&4&&1&&&\\
&&1&&11&&11&&1&&\\
&1&&26&&66&&26&&1&\\
1&&57&&302&&302&&57&&1
\end{array}$$
:::

::: lab c4-02-024
+++ title
Eulerian Numbers
+++ body
Choose $r$, and the triangle of Eulerian numbers will be built down to the $r$th row. Tap any cell: the lab lists all the permutations of that cell with the signs $\uparrow$ and $\downarrow$ (for $r\leqslant6$) and shows how the number in the cell is made from the two cells above it with the coefficients $r-n$ and $n+1$. The option "second order" does the same for the Eulerian numbers of the second order (further down in this section).
:::

::: history c4-02-025
+++ body
Leonhard Euler introduced these numbers in 1755 in his book *Institutiones calculi differentialis* (Foundations of Differential Calculus), while computing sums such as $\sum_kk^mx^k$; they are the coefficients of the polynomials that appear in the numerator of the fraction $\sum_{k\geqslant0}(k+1)^mx^k=\frac{\sum_n\genfrac\langle\rangle{0pt}{}{m}{n}x^n}{(1-x)^{m+1}}$. Their combinatorial meaning, that is, counting the ascents of permutations, was found much later, in the works of Percy MacMahon at the beginning of the twentieth century.
:::

::: paragraph c4-02-026
+++ text
Another interesting problem that can be posed about the number of special permutations is to find the number of permutations in which the signs $\uparrow$ and $\downarrow$ appear alternately. We first examine this problem for the permutations of $5$ numbers.
:::

::: example c4-02-027 {"label": "alt5"}
+++ body
Write down all the permutations of the numbers $1$, $2$, $3$, $4$ and $5$ in which we have no two consecutive ascents and no two consecutive descents.
+++ sol
For instance, the permutation $1\uparrow3\downarrow2\uparrow5\downarrow4$ is an example of such permutations, but $1\uparrow3\downarrow2\uparrow4\uparrow5$ is not of this kind. The permutations that begin with $\uparrow$ and have this property are
$$\begin{aligned}&13254,14253,14352,15243,15342,23154,24153,24351,\\&25143,25341,34152,34251,35142,35241,45132,45231.\end{aligned}$$
And the permutations that begin with $\downarrow$ and have this property are
$$\begin{aligned}&53412,52413,52314,51423,51324,43512,42513,42315,\\&41523,41325,32514,32415,31524,31425,21534,21435.\end{aligned}$$
:::

::: aside c4-02-028
+++ body
How many permutations do we have with no three consecutive ascents and no two consecutive descents?
:::

::: definition c4-02-029 {"label": "alternating"}
+++ body
We call a permutation $i_1\ldots i_r$ of the numbers $1$, $\ldots$, $r$ [alternating]{.gls key=alternating-permutation} if there are no two consecutive ascents and no two consecutive descents in it. We call the alternating permutation $i_1\ldots i_r$ *increasing* if $i_1<i_2$ and *decreasing* if $i_1>i_2$.
:::

::: paragraph c4-02-030
+++ text
In view of this definition and of the above example, we can guess that the number of increasing alternating permutations is equal to that of the decreasing ones. One might imagine that if an alternating permutation is increasing, then its reflection is decreasing; but this very example shows that this is not true. In fact it is true only when the number of the numbers in the permutation is even.
:::

::: lemma c4-02-031 {"label": "alt-sym"}
+++ body
Let $r\geqslant2$ be a natural number, and let $A_r$ be the number of increasing alternating permutations of $r$ numbers and $A'_r$ the number of decreasing alternating permutations of $r$ numbers. Then $A_r=A'_r$.
:::

::: proof c4-02-032 {"of": "lem-alt-sym"}
+++ body
To every permutation $i_1\ldots i_r$ we assign the permutation $(r+1-i_1)\ldots(r+1-i_r)$. This turns every ascent into a descent and every descent into an ascent. So the permutation $i_1\ldots i_r$ is increasing alternating if and only if the permutation $(r+1-i_1)\ldots(r+1-i_r)$ is decreasing alternating. In this way a one-to-one correspondence arises between the increasing alternating permutations and the decreasing alternating permutations, and hence their numbers are equal.
:::

::: theorem c4-02-033 {"label": "alt-rec"}
+++ body
Let $A_r$ be the number of increasing alternating permutations of $r$ numbers, and let us agree that $A_0=A_1=1$. Then for every natural number $r$
$$A_{r+1}=\frac12\sum_{n=0}^r\binom rnA_nA_{r-n}.$$
:::

::: proof c4-02-034 {"of": "thm-alt-rec"}
+++ body
We consider the number $r+1$. Suppose that this number has come in the $(n+1)$th place, where $n$ can be $0$ **or** $1$ **or** $\ldots$ **or** $r$. Wherever this number has come (except at the two ends of the permutation), it appears in the form $\uparrow(r+1)\downarrow$. So the $n$ numbers before it, when they are read from right to left, must form an increasing alternating permutation, and the $r-n$ numbers after it must form an increasing alternating permutation in the direction from left to right. As a result, to make an alternating permutation of $r+1$ numbers, we first choose $n$ numbers from among the numbers $1$, $\ldots$, $r$ (in $\binom rn$ ways), then we write them from right to left in increasing alternating form (in $A_n$ ways), after that we write $r+1$, and after it we write the rest of the numbers in increasing alternating form from left to right (in $A_{r-n}$ ways). But in this way both the increasing alternating permutations and the decreasing ones are made (and the convention $A_0=A_1=1$ counts correctly just those cases in which $r+1$ is at one of the two ends of the permutation or has only one number on one side). Hence $\sum_{n=0}^r\binom rnA_nA_{r-n}$ will be equal to $A_{r+1}+A'_{r+1}$, that is, by @lem-alt-sym, to $2A_{r+1}$.
:::

::: aside c4-02-035
+++ body
(2026 edition) In the earlier editions the convention $A_0=A_1=1$ and the condition $r\geqslant1$ were not mentioned. For $r=0$ the relation gives $A_1=\frac12A_0^2=\frac12$, which is not right; for a single number "increasing" and "decreasing" are one and the same, and the factor $\frac12$ no longer has any meaning.
:::

::: aside c4-02-036
+++ body
Using the result of this theorem, determine the first $10$ values of $A_r$.
+++ more_label
Answer
+++ more
$A_1,\ldots,A_{10}$ are $1,1,2,5,16,61,272,1385,7936,50521$. These are the *zigzag numbers* or *André numbers*; in 1879 Désiré André showed that $\sum_rA_r\frac{x^r}{r!}=\sec x+\tan x$.
:::

::: code c4-02-037 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations
from math import comb, factorial

def ascents(p):
    return sum(p[i] < p[i + 1] for i in range(len(p) - 1))

def euler_row(r):                            # direct counting
    row = [0] * r
    for p in permutations(range(r)):
        row[ascents(p)] += 1
    return row

E = {(1, 0): 1}                              # the recurrence relation
for r in range(2, 9):
    for n in range(r):
        E[r, n] = (r - n) * E.get((r - 1, n - 1), 0) + (n + 1) * E.get((r - 1, n), 0)
for r in range(1, 8):
    row = [E[r, n] for n in range(r)]
    print(r, row, row == euler_row(r), sum(row) == factorial(r), row == row[::-1])

def is_alt_up(p):
    return all((p[i] < p[i + 1]) == (i % 2 == 0) for i in range(len(p) - 1))
A = [1, 1]
for r in range(1, 10):
    A.append(sum(comb(r, n) * A[n] * A[r - n] for n in range(r + 1)) // 2)
print(A)
print([sum(is_alt_up(p) for p in permutations(range(r))) for r in range(2, 9)])
:::

::: paragraph c4-02-038
+++ text
We now want to generalise the definition of the Eulerian numbers of the first order, but before that we need to study a few things about *multisets*.
:::

::: definition c4-02-039 {"label": "multiset"}
+++ body
A [multiset]{.gls key=multiset} is a collection of completely specified (and not necessarily distinct) objects. In other words, if $X$ is a set, then any function $m:X\to\mathbb{N}\cup\{0\}$ is called a multiset, in which we call $m(x)$ the *multiplicity* of the element $x$. To represent a multiset we use the same symbol $\{\}$ that is used to represent sets.
:::

::: paragraph c4-02-040
+++ text
To put it more simply, a multiset is something like a set, with the difference that its elements can be repeated.
:::

::: aside c4-02-041
+++ body
How many submultisets does a finite multiset have?
+++ more_label
Answer
+++ more
$\prod_x\bigl(m(x)+1\bigr)$: of the element $x$ one can take $0$, $1$, $\ldots$ or $m(x)$ copies. (Compare with @cor-tau-formula; the divisors of $p_1^{t_1}\cdots p_r^{t_r}$ are just the submultisets of $\{p_1,\ldots,p_1,\ldots,p_r,\ldots,p_r\}$!)
:::

::: example c4-02-042 {"label": "mult1"}
+++ body
Determine the multiplicity of every element of the multiset $\{1,1,1,2,3,3,3,3,7,7\}$.
+++ sol
If we denote the multiplicity of $x$ by $m(x)$, we have
$$m(1)=3,\quad m(2)=1,\quad m(3)=4,\quad m(7)=2,$$
and one can say that for every $x$ other than $1$, $2$, $3$ and $7$ we have $m(x)=0$.
:::

::: paragraph c4-02-043
+++ text
So, to specify a multiset, we can give its multiplicity function, that is, $m$.
:::

::: example c4-02-044 {"label": "mult2"}
+++ body
If
$$m(3)=5,\quad m(7)=4,\quad m(\square)=2,\quad m(\diamond)=6$$
then write down the multiset that $m$ specifies.
+++ sol
This multiset is
$$\{3,3,3,3,3,7,7,7,7,\square,\square,\diamond,\diamond,\diamond,\diamond,\diamond,\diamond\}$$
:::

::: paragraph c4-02-045
+++ text
As we know, the number of permutations of a set with $r$ elements is $r!$. An interesting counting problem may be to determine the number of permutations of a multiset.
:::

::: theorem c4-02-046 {"label": "multiset-perm"}
+++ body
Let $r$ be a natural number and $m:\{1,\ldots,r\}\to\mathbb{N}$ a multiset. Then the number of permutations of the multiset that $m$ specifies is
$$\frac{\bigl(m(1)+\cdots+m(r)\bigr)!}{m(1)!\cdots m(r)!}.$$
:::

::: proof c4-02-047 {"of": "thm-multiset-perm"}
+++ body
If the multiset that $m$ specifies is denoted by $M$, then $M$ has $m(1)$ times $1$, $m(2)$ times $2$, $\ldots$ and $m(r)$ times $r$; that is, altogether $M$ will have $a=m(1)+\cdots+m(r)$ elements.

Now we consider $a$ places with the numbers $1$, $\ldots$, $a$. If all our objects were different, they could be put next to one another in $a!$ ways, but among them the number $i$ has come $m(i)$ times, and these copies have no difference from one another and can change places among themselves in $m(i)!$ different ways without making any difference to the arrangement. So we must divide $a!$ by the number of ways in which the $1$s, the $2$s, $\ldots$ and the $r$s can change places among themselves, and this is equal to $m(1)!\cdots m(r)!$.
:::

::: aside c4-02-048
+++ body
We have met this number before, as a coefficient in the multinomial expansion (@thm-multinomial). What is the connection between these two problems?
:::

::: aside c4-02-049
+++ body
In how many ways can the elements of $M$ be placed round a circle?
+++ more_label
Answer
+++ more
This question is just the problem of necklaces with a given number of beads of each colour, and its answer is found by the method of @exm-necklace: if $d=\gcd\bigl(m(1),\ldots,m(r)\bigr)$ and $a=\sum m(i)$, the answer is $\frac1a\sum_{e\mid d}\varphi(e)\frac{(a/e)!}{\prod_i(m(i)/e)!}$.
:::

::: definition c4-02-050 {"label": "2-set"}
+++ body
The multiset $M$ specified by the multiplicity function $m$ is called a $2$*-set* if for every $x\in M$ we have $m(x)=2$.
:::

::: corollary c4-02-051 {"label": "2-set-perm"}
+++ body
Let $M=\{1,1,2,2,\ldots,r,r\}$ be a $2$-set. Then the number of permutations of $M$ is $\frac{(2r)!}{2^r}$.
:::

::: proof c4-02-052 {"of": "cor-2-set-perm"}
+++ body
Since $m(1)=\cdots=m(r)=2$, the claim is obvious by @thm-multiset-perm.
:::

::: paragraph c4-02-053
+++ text
The counting problems about ordinary permutations can also be posed for the permutations of a multiset. One of them is a problem like that of determining the number of permutations with $n$ ascents. Let us first examine an example.
:::

::: example c4-02-054 {"label": "good3"}
+++ body
We consider the $2$-set $M=\{1,1,2,2,3,3\}$. We call a permutation of $M$ *good* if, for each $n=1,2,3$, either no number occurs between the two occurrences of $n$ or every number that has come between the two occurrences of $n$ is greater than $n$. How many permutations of $M$ are there altogether? Write down all the good permutations of $M$.
+++ sol
We know that the total number of permutations of $M$ is $\frac{6!}{2^3}=90$. Since $3$ is the greatest number, the two occurrences of $3$ must be next to each other (because there is no greater number to occur between them). So we can regard $33$ as one object. Now $33$ may come between the two occurrences of $1$ and between the two occurrences of $2$. In other words, we can write $33$ anywhere we like. With these remarks, the good permutations are
$$\begin{aligned}&331122,133122,113322,112332,112233,\\&331221,133221,123321,122331,122133,\\&332211,233211,223311,221331,221133.\end{aligned}$$
:::

::: paragraph c4-02-055
+++ text
The method used in the above example gives an inductive way of writing the good permutations. Note that all the good permutations of $\{1,1,2,2\}$ are $1122$, $1221$ and $2211$. So, to make the good permutations of $\{1,1,2,2,3,3\}$, one can put $33$ anywhere between two members of the previous good permutations or at either end of them.
:::

::: theorem c4-02-056 {"label": "good-count"}
+++ body
Let $r$ be a natural number and $M=\{1,1,\ldots,r,r\}$. Then the number of permutations of $M$ in which, for each $n=1,\ldots,r$, either no number has come between the two occurrences of $n$ or every number that has come between the two occurrences of $n$ is greater than $n$ is
$$1\cdot3\cdots(2r-1)=\frac{(2r)!}{2^rr!}.$$
:::

::: proof c4-02-057 {"of": "thm-good-count"}
+++ body
The two occurrences of $r$ must be next to each other. So $rr$ is one object, which can occur anywhere in the good permutations of $\{1,1,\ldots,r-1,r-1\}$. Since the number of these numbers is $2(r-1)$, we have $2(r-1)+1$ places in which to put $rr$. So if $a_r$ is the answer to the problem, then
$$a_r=\bigl(2(r-1)+1\bigr)a_{r-1}=(2r-1)a_{r-1},$$
and since $a_1=1$, the claim is proved by induction on $r$.
:::

::: aside c4-02-058
+++ body
How many good permutations do we have in which the $1$s have come before the $2$s?
:::

::: paragraph c4-02-059
+++ text
By a *good* permutation in the following definition we mean one of those permutations whose number we found in the above theorem.
:::

::: definition c4-02-060 {"label": "eulerian2"}
+++ body
Let $r$ be a natural number and $n$ a nonnegative integer. We denote by $\bigl\langle\!\genfrac\langle\rangle{0pt}{}{r}{n}\!\bigr\rangle$ the number of *good* permutations of the $2$-set $\{1,1,\ldots,r,r\}$ in which we have $n$ (strict) ascents. We call these numbers the *Eulerian numbers of the second order*.
:::

::: aside c4-02-061
+++ body
And so how many (strict) descents do we have? (Take care: between two equal numbers standing side by side there is neither an ascent nor a descent.)
:::

::: paragraph c4-02-062
+++ text
We can now prove a recurrence relation for the Eulerian numbers of the second order. It is something like the recurrence relation for the Eulerian numbers of the first order in @thm-eulerian-rec, with the difference that the coefficient of the first term on the right-hand side of the equality is $2r-1-n$ in place of $r-n$. This is why we call these numbers Eulerian of the second order.
:::

::: theorem c4-02-063 {"label": "eulerian2-rec"}
+++ body
Let $r\geqslant2$ be a natural number and $n\geqslant0$. Then
$$\Bigl\langle\!\!\genfrac\langle\rangle{0pt}{}{r}{n}\!\!\Bigr\rangle=(2r-1-n)\Bigl\langle\!\!\genfrac\langle\rangle{0pt}{}{r-1}{n-1}\!\!\Bigr\rangle+(n+1)\Bigl\langle\!\!\genfrac\langle\rangle{0pt}{}{r-1}{n}\!\!\Bigr\rangle,$$
where we take the term with $n-1=-1$ to be zero.
:::

::: proof c4-02-064 {"of": "thm-eulerian2-rec"}
+++ body
We agree to put between two consecutive members of a permutation either $\uparrow$ (in the case of a strict ascent) or $\downarrow$ (in the case of a strict descent) or no sign at all (in the case of equality). We consider a good permutation $i_1i_2\ldots i_{2(r-1)}$ of the $2$-set $\{1,1,\ldots,r-1,r-1\}$. If the sign $\uparrow$ stands between two consecutive numbers $i_ki_{k+1}$ of this permutation and we put $rr$ between those two, then this part of the permutation turns into $i_k\uparrow rr\downarrow i_{k+1}$; that is, the number of signs $\uparrow$ does not change. But if the sign between these two numbers is not $\uparrow$ (that is, it is $\downarrow$ or there is no sign), then by turning this part into $i_k\uparrow rr\downarrow i_{k+1}$ we add one to the number of signs $\uparrow$. Also, putting $rr$ at the left end of a permutation makes no change in the number of signs $\uparrow$, but if we put $rr$ at its right end, the number of $\uparrow$s goes up by one.

So, to make a good permutation of $\{1,1,\ldots,r,r\}$ with $n$ ascents, **either** we choose a good permutation of $\{1,1,\ldots,r-1,r-1\}$ with $n$ ascents **and** add $rr$ in such a way that the number of ascents does not change (in $1+n$ ways) **or** we choose a good permutation with $n-1$ ascents **and** add $rr$ in such a way that the number of ascents goes up by one. The number of these places is $1$ (the right end) **plus** the number of places between two consecutive numbers that have no $\uparrow$, that is, $1+(2(r-1)-1)-(n-1)=2r-1-n$.
:::

::: paragraph c4-02-065
+++ text
By the above theorem one can easily prove by induction that $\bigl\langle\!\genfrac\langle\rangle{0pt}{}{r}{r}\!\bigr\rangle=0$. As in @thm-eulerian-sum, we can prove the following result.
:::

::: theorem c4-02-066 {"label": "eulerian2-sum"}
+++ body
Let $r$ be a natural number. Then
$$\sum_{n=0}^{r-1}\Bigl\langle\!\!\genfrac\langle\rangle{0pt}{}{r}{n}\!\!\Bigr\rangle=\frac{(2r)!}{2^rr!}.$$
:::

::: proof c4-02-067 {"of": "thm-eulerian2-sum"}
+++ body
Since in a good permutation we have at most $r-1$ (strict) ascents, and the total number of good permutations is, by @thm-good-count, equal to $\frac{(2r)!}{2^rr!}$, the claim holds.
:::

::: paragraph c4-02-068
+++ text
For instance, for $r=3$, of the fifteen good permutations in @exm-good3, one ($332211$) has no ascent, eight have one ascent and six have two ascents: $1+8+6=15$. The next row is $1,22,58,24$, whose sum is $105=1\cdot3\cdot5\cdot7$.
:::

::: code c4-02-069 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations

def good(r):                       # the good permutations of {1,1,...,r,r}
    out = []
    for p in set(permutations([i for i in range(1, r + 1) for _ in (0, 1)])):
        if all(min(p[p.index(n):len(p) - p[::-1].index(n)]) >= n for n in range(1, r + 1)):
            out.append(p)
    return out

def E2(r, n):
    if r == 0:
        return 1 if n == 0 else 0
    if n < 0:
        return 0
    return (2 * r - 1 - n) * E2(r - 1, n - 1) + (n + 1) * E2(r - 1, n)

for r in range(1, 6):
    G = good(r)
    row = [sum(1 for p in G if sum(p[i] < p[i + 1] for i in range(2 * r - 1)) == n) for n in range(r)]
    print(r, len(G), row, [E2(r, n) for n in range(r)])
:::

## c4-03 | 4.3 | Catalan Numbers, Again

::: paragraph c4-03-000
+++ text
In @exm-catalan we found a recurrence relation for computing the number of different bracketings for $n$ different variables, and in @thm-catalan we gave an explicit answer to this problem. If all the variables are taken to be the same, then the number of possible cases, which we call a [Catalan number]{.gls key=catalan} and denote by $C_{n-1}$, is $\frac{O_n}{n!}$. So, by @thm-catalan, one can say that
$$C_n=\frac{\frac{(2n)!}{n!}}{(n+1)!}=\frac1{n+1}\binom{2n}n.$$
This is a result that was also proved in another way in @exm-catalan-number. Now we want to prove another recurrence relation for the Catalan numbers.
+++ voice
The Catalan numbers: one recurrence relation, four problems
:::

::: theorem c4-03-001 {"label": "catalan-rec"}
+++ body
Let $r$ be a nonnegative integer. Then
$$C_{r+1}=\sum_{n=0}^{r}C_nC_{r-n}.$$
:::

::: proof c4-03-002 {"of": "thm-catalan-rec"}
+++ body
We consider $r+2$ identical variables, $a$ say. The number of ways in which the multiplications among these variables can be bracketed is $C_{r+1}$. On the other hand, if we look at the last multiplication that has to be done, we see that this multiplication can be in the $(n+1)$th place, where $n$ is $0$ **or** $1$ **or** $\ldots$ **or** $r$ (we know that for $r+2$ variables the number of multiplications is $r+1$). Now if we look to the left and to the right of this multiplication, we meet two groups of variables, in one of which there are $n$ multiplications **and** in the other $r-n$ multiplications. The number of ways in which variables can be multiplied together with $n$ multiplications is $C_n$, **and** the number of ways in which variables can be multiplied together with $r-n$ multiplications is $C_{r-n}$. Hence the claim holds.
:::

::: aside c4-03-003
+++ body
When we know the explicit answer, what need is there to prove a recurrence relation as complicated as the one in @thm-catalan-rec? The truth of the matter is that this relation is very useful for answering questions that resemble Catalan's problem: it is enough to show that the answer to a new problem satisfies this same relation and this same initial condition. In the rest of this section we shall see a few examples of this use.
:::

::: paragraph c4-03-004
+++ text
The first few values of the Catalan numbers are
$$C_0=1,\ C_1=1,\ C_2=2,\ C_3=5,\ C_4=14,\ C_5=42,\ C_6=132,\ C_7=429,\ C_8=1430,\ C_9=4862,\ C_{10}=16796,\ C_{11}=58786,\ \ldots$$
As applications of the Catalan numbers we can give the following few results.
:::

::: theorem c4-03-005 {"label": "triangulation"}
+++ body
The number of [triangulations]{.gls key=triangulation} of a convex $r$-gon ($r\geqslant3$) is
$$\frac1{r-1}\binom{2(r-2)}{r-2}.$$
By a triangulation we mean that we join some of the vertices of the $r$-gon by diagonals that do not cross one another, so that the $r$-gon is divided into triangles.
:::

::: figure c4-03-006 {"label": "triang", "image": "local:triang"}
+++ caption
The fourteen triangulations of a hexagon: $T_6=C_4=14$. In each of them the triangle that contains the bottom side (between the vertices $1$ and $6$) has been shaded; the third vertex of this triangle splits the hexagon into two smaller polygons.
+++ alt
Fourteen hexagons, each divided into four triangles by three diagonals that do not cross
:::

::: proof c4-03-007 {"of": "thm-triangulation"}
+++ body
We denote the number of triangulations of an $r$-gon by $T_r$ and number the vertices in order from $1$ to $r$. Clearly $T_3=1$. Let $r\geqslant4$. The following three cases may occur:

- Vertex number $1$ is joined to vertex number $3$; in this case the $r$-gon is divided into a triangle and an $(r-1)$-gon, which can be triangulated in $T_{r-1}$ ways.
- The first vertex to which vertex number $1$ is joined is vertex number $n$, where $4\leqslant n\leqslant r-1$; in this case vertex number $2$ must also be joined to vertex number $n$. So the $r$-gon is divided into an $(n-1)$-gon, a triangle and an $(r+2-n)$-gon, which can be triangulated in $T_{n-1}T_{r+2-n}$ ways.
- Vertex number $1$ is not joined to any vertex; in this case vertex number $2$ must be joined to vertex number $r$, and so the $r$-gon is divided into a triangle and an $(r-1)$-gon, which can be triangulated in $T_{r-1}$ ways.

So one can say that
$$T_r=T_{r-1}+\sum_{n=4}^{r-1}T_{n-1}T_{r+2-n}+T_{r-1}.$$
If we agree that $T_2=1$ (a "two-gon", that is, a line segment, is triangulated in one way: let us do nothing!), then the two terms $T_{r-1}$ are just the terms $n=3$ and $n=r$ of the sum, and
$$T_r=\sum_{n=3}^{r}T_{n-1}T_{r+2-n}.$$
This equality is true for $r=3$ too, since $T_3=T_2T_2=1$. Now, putting $C'_k=T_{k+2}$, we have $C'_0=T_2=1$ and
$$C'_{k+1}=\sum_{n=0}^kC'_nC'_{k-n},$$
that is, $C'_k$ satisfies the same recurrence relation and the same initial condition as the Catalan numbers. As a result $T_{k+2}=C_k$ and
$$T_r=C_{r-2}=\frac1{r-1}\binom{2(r-2)}{r-2}.$$
:::

::: aside c4-03-008
+++ body
Try to prove the given explicit answer directly by induction. Is it possible? And can you connect the problem of triangulation directly with the problem of bracketing?
+++ more_label
One way
+++ more
Name the sides of the $r$-gon, except the bottom side, $a_1$, $\ldots$, $a_{r-1}$. Every diagonal that has been drawn puts the sides that lie "under" it in a bracket, and the bottom side corresponds to the whole product. For instance, in a hexagon the triangulation with the diagonals $1$–$3$, $1$–$4$ and $1$–$5$ corresponds to $(((a_1a_2)a_3)a_4)a_5$. The lab further down in this section shows this same correspondence.
:::

::: history c4-03-009
+++ body
The problem of triangulation was posed by Leonhard Euler in 1751 in a letter to Christian Goldbach, and he found the numbers $1,2,5,14,42,132,\ldots$ for it. Johann Segner proved the recurrence relation of @thm-catalan-rec for this same problem in 1758, and in 1838 Eugène Catalan connected the numbers with the problem of bracketing. Ming Antu, a Chinese mathematician of Mongol descent, had found these numbers even before Euler (about 1730), in expansions of trigonometric functions. Today we know more than two hundred counting problems whose answer is the Catalan numbers.
:::

::: paragraph c4-03-010
+++ text
To present the next result, let us first examine an example.
:::

::: example c4-03-011 {"label": "train"}
+++ body
A train with $4$ wagons is standing on a track as follows:
$$1,2,3,4$$
This train wants to go from left to right. On the way there is a dead-end tunnel (@fig-train-tunnel); a few wagons of the train can be sent into the tunnel and kept there for a while. When the wagons come out of the tunnel, their order changes. What permutations can we make on the right in this way?
+++ sol
Note that we can keep the wagons in the tunnel as long as we like, and at any moment take as many of them as we like out of the tunnel; but since the tunnel is a dead end, the wagon that went in later comes out sooner. To make the question clear, let us examine a few of the possible outputs.

For instance, if we send wagons $4$ and $3$ into the tunnel, $3$ stands on top of $4$, and $1,2$ wait behind the tunnel. Now we can pass $2$ straight along the track so that it comes to the right, take wagon $3$ out of the tunnel and place it to the left of wagon $2$, move wagon $1$ across to the right, and after that take $4$ out of the tunnel. In this way the arrangement
$$4,1,3,2$$
results. We could have kept $4$ and $3$ in the tunnel, passed $2$ and after it $1$, and then placed $3$ and $4$ to their left. In this way we arrive at the arrangement $4,3,1,2$.

But some arrangements cannot be produced in the output. For instance, the arrangement $2,4,1,3$ never arises, because if we want to have $3$ on the right, we must keep $4$ in the tunnel and pass $3$. But since the second number from the right is $1$, certainly $2$ too has gone into the tunnel, and this while $4$ had already been placed in the tunnel; so $2$ stands on top of $4$, and $4$ cannot be taken out of the tunnel before $2$; that is, $4$ cannot come to the right of $2$.

With a little thought we can see that the following arrangements arise in the output:
$$\begin{array}{lllllll}1,2,3,4&1,2,4,3&1,3,2,4&1,4,2,3&1,4,3,2&2,1,3,4&2,1,4,3\\3,1,2,4&3,2,1,4&4,1,2,3&4,1,3,2&4,2,1,3&4,3,1,2&4,3,2,1\end{array}$$
:::

::: figure c4-03-012 {"label": "train-tunnel", "image": "local:train-tunnel"}
+++ caption
The train $1,2,3,4$ and the dead-end tunnel. Counting from the right, the wagons reach the junction in the order $4$, $3$, $2$, $1$; each wagon either goes straight on or enters the tunnel, and the last wagon to have entered the tunnel is the first that can come out. In this picture $3$ and $4$ are in the tunnel, and the output so far is $2$.
+++ alt
A train on a track, a vertical dead-end tunnel with two wagons in it, and one wagon that has passed the tunnel
:::

::: aside c4-03-013
+++ body
Do take the trouble to give it that little thought, and find all the possible cases for yourself. In computer science such a tunnel is called a *stack*, and the above permutations are called *stack-realisable permutations*; Donald Knuth posed this same problem, with wagons and a dead-end track, in the first volume of *The Art of Computer Programming*.
:::

::: paragraph c4-03-014
+++ text
If we look at the place of the greatest number, we can find a recurrence relation for the number of output permutations.
:::

::: theorem c4-03-015 {"label": "stack"}
+++ body
Under the same assumptions as in @exm-train, if the number of wagons is $r$, then the number of output permutations is
$$\frac1{r+1}\binom{2r}r.$$
:::

::: proof c4-03-016 {"of": "thm-stack"}
+++ body
We denote the number of wanted permutations by $S_r$. Suppose that we have $r+1$ wagons, standing as
$$1,2,\ldots,r,r+1$$
In the output permutation wagon $r+1$ can be in the $(n+1)$th place (from the right), where $n$ is $0$ **or** $1$ **or** $\ldots$ **or** $r$.

If $r+1$ is in the $(n+1)$th place, then there are $n$ wagons to the right of it and $r-n$ wagons to the left. Wagon $r+1$ is the first wagon to reach the junction; for exactly $n$ wagons to arrive at the output before it, we must keep $r+1$ in the tunnel and get the $n$ wagons that come after it, that is, $r$, $r-1$, $\ldots$, $r-n+1$, over it or past it somehow, and then take $r+1$ out of the tunnel. So the sets of the numbers of the wagons before and after $r+1$ must be as in
$$\{1,2,\ldots,r-n\},\ r+1,\ \{r-n+1,\ldots,r\}$$
where the wagons to the left and to the right of $r+1$ have not necessarily appeared in order. But in what orders can these wagons be placed?

In fact the $n$ wagons on the right, while $r+1$ is at the bottom of the tunnel, behave exactly like a train of $n$ wagons and are arranged in $S_n$ ways, **and** the $r-n$ wagons on the left, after $r+1$ has come out, are arranged in $S_{r-n}$ ways. Hence, by the rule of product, we have
$$S_{r+1}=\sum_{n=0}^rS_nS_{r-n}.$$
This is the very recurrence relation of the Catalan numbers, and since $S_0=C_0=1$, for every $r$ we have $S_r=C_r$. As a result the claim holds.
:::

::: aside c4-03-017
+++ body
Can you connect this problem directly with the problem of bracketing?
+++ more_label
One way
+++ more
Every time a wagon enters the tunnel, write "$($", and every time a wagon leaves the tunnel, write "$)$" (going straight on means "$()$"). The sequence of moves is a matched string of $r$ opening brackets and $r$ closing brackets, and conversely, every matched string of brackets is exactly one sequence of moves that can be carried out. The next result says that the number of these strings is $C_r$.
:::

::: paragraph c4-03-018
+++ text
The next result, too, is an application of the recurrence relation of @thm-catalan-rec, but it would not be a bad idea to examine it first in the form of an example.
:::

::: example c4-03-019 {"label": "ballot3"}
+++ body
We want to write a sequence of $6$ digits, using three digits $1$ and three digits $0$, in such a way that when we move from left to right, the number of $1$s is always greater than or equal to the number of $0$s. In how many ways can this be done?
+++ sol
The question means that if our sequence is $a_1a_2a_3a_4a_5a_6$, then in each of the beginnings $a_1$, $a_1a_2$, $\ldots$, $a_1a_2\ldots a_6$ the number of $1$s must be greater than or equal to the number of $0$s. Such sequences are
$$111000,\quad 110100,\quad 110010,\quad 101100,\quad 101010.$$
Move from the left and look for the first place at which the numbers of $1$s and $0$s become equal. For $111000$ and $110100$ this happens at the last digit, that is, when the number of $1$s and of $0$s is $3$. For $110010$ it happens at the fourth digit (the number is $2$), and for $101100$ and $101010$ at the second digit (the number is $1$).
:::

::: aside c4-03-020
+++ body
If in this problem we put an opening bracket in place of each $1$ and a closing bracket in place of each $0$, we get the different ways of writing $r$ opening brackets and $r$ closing brackets so that the brackets *match*. And if you take $1$ to be "one step to the right" and $0$ "one step up", you arrive at the paths of @fig-dyck in Chapter 2.
:::

::: paragraph c4-03-021
+++ text
This is the golden key to the proof of the next result! It is enough to look at the first place at which the numbers of $1$s and $0$s become equal.
:::

::: theorem c4-03-022 {"label": "ballot"}
+++ body
The number of sequences of $2r$ digits, with $r$ digits $0$ and $r$ digits $1$, in which, when we move from left to right, the number of $1$s is always greater than or equal to the number of $0$s is
$$\frac1{r+1}\binom{2r}r.$$
:::

::: proof c4-03-023 {"of": "thm-ballot"}
+++ body
We denote the number wanted by $W_r$. Suppose that we have $r+1$ digits $1$ and $r+1$ digits $0$. We move from the left and look for the first place at which the numbers of $1$s and $0$s become equal. We call this number $n+1$, where $n$ can be $0$ **or** $1$ **or** $\ldots$ **or** $r$.

For the numbers of $1$s and $0$s to be equal to each other and to $n+1$, we must have $n+1$ times $1$ and $n+1$ times $0$. Clearly the first digit on the left must be $1$, but the last digit of this part must also be $0$. So to the left of this place we have a sequence of $2(n+1)$ digits whose leftmost digit is $1$ and whose rightmost digit is $0$, and *in between* the number of $1$s is always strictly greater. Hence this sequence is made of a wanted sequence of $2n$ digits with a $1$ placed at its left and a $0$ at its right. The number of such sequences is $W_n$.

On the other hand, after this place there must come a sequence of $2(r-n)$ digits, and since at the present place the numbers of $1$s and $0$s are equal, from here on too we must have a wanted sequence, and the number of these is $W_{r-n}$. Now, by the rule of product, we have
$$W_{r+1}=\sum_{n=0}^rW_nW_{r-n}$$
and since $W_0=C_0=1$, the sequence $W_r$ is the Catalan sequence itself, and hence the claim holds.
:::

::: aside c4-03-024
+++ body
A famous mathematician was asked: how old are you? He said: I was $x$ years old in the year $x^2$. Who is this mathematician?
+++ more_label
Answer
+++ more
Augustus De Morgan (1806–1871), who was forty-three years old in the year $1849=43^2$. The same man whose words you will read at the beginning of the next section.
:::

::: aside c4-03-025
+++ body
Among the sequences that have $r$ digits $1$ and $r$ digits $0$ and satisfy this condition, which is the $k$th sequence? (We order the sequences by their values in base $2$.)
:::

::: paragraph c4-03-026
+++ text
There are many examples of the use of the Catalan numbers, some of which you will see in the exercises. The following lab puts the four problems of this section side by side; choose any one of the $C_n$ objects and see that in all four guises it is built by the same splitting at the "first return".
:::

::: lab c4-03-027
+++ title
Catalan in Four Guises
+++ body
Choose $n$ and, with the buttons for the previous and the next one (or "Random"), see one of the $C_n$ objects. Each object is shown at the same time as a matched sequence of $1$s and $0$s (the path below the diagonal), a bracketing of a product of $n+1$ factors, a triangulation of an $(n+2)$-gon, and a sequence of movements of the wagons in the tunnel together with its output permutation.
:::

::: code c4-03-028 {"lang": "python", "runnable": true}
+++ code
from itertools import product, permutations
from math import comb
from functools import lru_cache

C = [comb(2 * n, n) // (n + 1) for n in range(9)]

def ballot(r):                       # the matched sequences
    out = 0
    for w in product((1, 0), repeat=2 * r):
        h = 0
        for d in w:
            h += 1 if d else -1
            if h < 0:
                break
        else:
            out += h == 0
    return out

@lru_cache(None)
def triang(r):                       # the triangulations of an r-gon
    if r <= 3:
        return 1
    return sum(triang(n - 1) * triang(r + 2 - n) for n in range(3, r + 1))

def stack_perms(r):                  # the outputs of the tunnel
    res = set()
    def go(rest, tunnel, out):
        if not rest and not tunnel:
            res.add(tuple(out))
        if rest:
            go(rest[:-1], tunnel + [rest[-1]], out)
        if tunnel:
            go(rest, tunnel[:-1], [tunnel[-1]] + out)
    go(list(range(1, r + 1)), [], [])
    return res

for r in range(8):
    print(r, C[r], ballot(r), triang(r + 2), len(stack_perms(r)))
print(sorted(stack_perms(4)))
:::

## c4-04 | 4.4 | Solving Recurrence Relations

::: quote c4-04-000 {"image": "local:demorgan.jpg"}
+++ years
1806–1871
+++ text
The moving power of mathematical invention is not reasoning but imagination.
+++ author
Augustus De Morgan
:::

::: paragraph c4-04-001
+++ text
In this section we present methods for solving a few very simple recurrence relations. We could have offered here a detailed discussion of homogeneous and inhomogeneous recurrence relations and the various ways of solving them; but the truth of the matter is that most beautiful recurrence relations are problems that are solved by tricks of their own, and the usual methods are of no avail with them. Sometimes problems about recurrence relations are solved by spotting familiar examples and turning the problem into a familiar one. For instance, in the last section we saw how one can prove that the answer to a particular problem satisfies the Catalan recurrence relation; and after that, since we know the solution of the Catalan recurrence relation, we can obtain the explicit answer to the problem.
+++ voice
Solving a recurrence relation: from the telescoping sum to the characteristic equation
:::

::: paragraph c4-04-002
+++ text
Since every recurrence relation with its initial condition (or conditions) has a unique solution, if we can present an explicit solution of it, or present a method by which a solution can be reached, that is enough for the problem, and so there is no need to argue where this solution was brought from.
:::

::: paragraph c4-04-003
+++ text
The simplest kind of recurrence equations are equations of the form $a_n=a_{n-1}+f(n)$, where $f$ is an arbitrary function of $n$. For example, the greatest number of regions that can be made by drawing $n$ lines in a plane satisfies the recurrence relation $a_n=a_{n-1}+n$.
:::

::: aside c4-04-004
+++ body
Why? The $n$th line cuts the $n-1$ previous lines in at most $n-1$ points, and these points cut it into $n$ pieces; each piece splits one region in two. With $a_0=1$ we have $a_n=1+\frac{n(n+1)}2$.
:::

::: example c4-04-005 {"label": "sum-rec"}
+++ body
Solve the recurrence relation
$$a_n=a_{n-1}+2n-1$$
with the initial condition $a_0=5$.
+++ sol
We have
$$\begin{aligned}a_1&=a_0+1,\\a_2&=a_1+3,\\a_3&=a_2+5,\\&\ \ \vdots\\a_{n-1}&=a_{n-2}+2(n-1)-1,\\a_n&=a_{n-1}+2n-1.\end{aligned}$$
Now if we add up the right-hand sides and add up the left-hand sides, and cancel $a_1+a_2+\cdots+a_{n-1}$ from both sides of the equality, we have
$$a_n=a_0+1+3+5+\cdots+(2n-3)+(2n-1)=5+1+3+\cdots+(2n-1).$$
Although this is an explicit solution of our recurrence relation, since $1+3+5+\cdots+(2n-1)$ is equal to $n^2$ it can also be written in the simpler form $a_n=n^2+5$.
:::

::: aside c4-04-006
+++ body
Prove by induction that $1+3+\cdots+(2n-1)=n^2$. (Or look at @fig-squares in Chapter 1!)
:::

::: paragraph c4-04-007
+++ text
This method can be used to solve equations of this kind in general.
:::

::: theorem c4-04-008 {"label": "rec-sum"}
+++ body
Suppose that the sequence $\{a_n\}$ satisfies the recurrence relation
$$a_n=a_{n-1}+f(n)$$
where $f$ is a function defined on the natural numbers. Then
$$a_n=a_0+\sum_{k=1}^nf(k).$$
:::

::: proof c4-04-009 {"of": "thm-rec-sum"}
+++ body
We have $a_n-a_{n-1}=f(n)$. Therefore
$$a_n-a_0=\sum_{k=1}^n(a_k-a_{k-1})=\sum_{k=1}^nf(k).$$
Hence the claim holds. (The sum in the middle is called a *telescoping sum*; the terms slide into one another like the tubes of a telescope, and only the two ends remain.)
:::

::: aside c4-04-010
+++ body
If $a_n$ is equal to $a_{n-2}+f(n)$, what is the explicit solution?
+++ more_label
Answer
+++ more
The even terms and the odd terms part company: $a_{2m}=a_0+\sum_{k=1}^mf(2k)$ and $a_{2m+1}=a_1+\sum_{k=1}^mf(2k+1)$.
:::

::: paragraph c4-04-011
+++ text
With a similar trick one can solve the recurrence equation $a_n=f(n)a_{n-1}$.
:::

::: example c4-04-012 {"label": "prod-rec"}
+++ body
Solve the recurrence relation
$$a_n=2^na_{n-1}$$
with the initial condition $a_0=3$.
+++ sol
We have
$$a_1=2a_0,\quad a_2=2^2a_1,\quad a_3=2^3a_2,\quad\ldots,\quad a_{n-1}=2^{n-1}a_{n-2},\quad a_n=2^na_{n-1}.$$
Now if we multiply the right-hand sides together and multiply the left-hand sides together, and cancel $a_1a_2\cdots a_{n-1}$ from both sides of the equality, we have
$$a_n=3\cdot2\cdot2^2\cdot2^3\cdots2^{n-1}\cdot2^n.$$
Although this is an explicit solution of our recurrence relation, it can also be written in the simpler form
$$a_n=3\cdot2^{1+2+\cdots+n}=3\cdot2^{\frac{n(n+1)}2}$$
:::

::: theorem c4-04-013 {"label": "rec-prod"}
+++ body
Suppose that the sequence $\{a_n\}$ satisfies the recurrence relation
$$a_n=f(n)a_{n-1}$$
where $f$ is a function defined on the natural numbers. Then
$$a_n=a_0\prod_{k=1}^nf(k).$$
:::

::: proof c4-04-014 {"of": "thm-rec-prod"}
+++ body
By induction on $n$: for $n=0$ the empty product is equal to $1$ and the claim holds, and if $a_{n-1}=a_0\prod_{k=1}^{n-1}f(k)$, then $a_n=f(n)a_{n-1}=a_0\prod_{k=1}^nf(k)$. (If $f$ and $a_0$ are never zero, this is the same argument by "telescoping division", $\frac{a_n}{a_0}=\prod_{k=1}^n\frac{a_k}{a_{k-1}}$, that appeared in the previous edition.)
:::

::: aside c4-04-015
+++ body
If $a_n$ is equal to $f(n)a_{n-2}$, what is the explicit solution?
:::

::: paragraph c4-04-016
+++ text
But what is to be done if our recurrence relation is of the form $a_n=f(n)a_{n-1}+g(n)$? Look at the following example.
:::

::: example c4-04-017 {"label": "sumprod-ex"}
+++ body
Solve the recurrence relation
$$a_n=2^na_{n-1}+(2n-1)$$
with the initial condition $a_0=1$.
+++ sol
First we solve the recurrence relation $b_n=2^nb_{n-1}$. From the previous example we know that its solution is $b_n=b_02^{\frac{n(n+1)}2}$. Now we put $a_n=b_nc_n$ into the original recurrence relation. We have
$$b_02^{\frac{n(n+1)}2}c_n=a_n=2^na_{n-1}+(2n-1)=2^nb_02^{\frac{(n-1)n}2}c_{n-1}+(2n-1)=b_02^{\frac{n(n+1)}2}c_{n-1}+(2n-1).$$
Therefore
$$c_n=c_{n-1}+\frac{2n-1}{b_02^{\frac{n(n+1)}2}}$$
and by @thm-rec-sum we have
$$c_n=c_0+\sum_{k=1}^n\frac{2k-1}{b_02^{\frac{k(k+1)}2}}.$$
So (bearing in mind that $b_0c_0=a_0=1$)
$$a_n=b_nc_n=2^{\frac{n(n+1)}2}\left(1+\sum_{k=1}^n\frac{2k-1}{2^{\frac{k(k+1)}2}}\right).$$
:::

::: aside c4-04-018
+++ body
Why must $a_n$ be equal to $b_nc_n$?
+++ more_label
Answer
+++ more
There is no "must" about it; we *define* $c_n$ to be $c_n=\frac{a_n}{b_n}$. Since $f(n)=2^n$ is never zero, if $b_0\neq0$ then $b_n$ is never zero, and so $c_n$ is well defined. All we have done is to find a simpler recurrence relation for $c_n$.
:::

::: paragraph c4-04-019
+++ text
This method works for recurrence equations of this kind in general. The following theorem states the result in the general case. We recall that the choice $a_n=b_nc_n$ can lead us to the explicit solution of this equation, and since the solution is unique, there is logically no need to say where this solution came from.
:::

::: theorem c4-04-020 {"label": "rec-sumprod"}
+++ body
Suppose that the sequence $\{a_n\}$ satisfies the recurrence relation
$$a_n=f(n)a_{n-1}+g(n)$$
where $f$ and $g$ are functions defined on the natural numbers and $f$ is never zero. Then $a_n=b_nc_n$, where $b_n$ satisfies the recurrence relation
$$b_n=f(n)b_{n-1},\qquad b_0=1$$
and $c_n$ satisfies the recurrence relation
$$c_n=c_{n-1}+\frac{g(n)}{b_n},\qquad c_0=a_0$$
:::

::: proof c4-04-021 {"of": "thm-rec-sumprod"}
+++ body
Under the hypotheses of the theorem we have
$$b_nc_n=f(n)b_{n-1}\left(c_{n-1}+\frac{g(n)}{b_n}\right)=f(n)b_{n-1}c_{n-1}+\frac{f(n)b_{n-1}g(n)}{b_n}=f(n)\,b_{n-1}c_{n-1}+g(n).$$
So the sequence $b_nc_n$ satisfies the very recurrence equation of the theorem, and $b_0c_0=a_0$. Since the solution of this recurrence equation with its initial condition is unique, the claim holds.
:::

::: example c4-04-022 {"label": "hanoi-solve"}
+++ body
Solve the recurrence equation of the Tower of Hanoi.
+++ sol
We have $a_n=2a_{n-1}+1$ with $a_0=0$. First we solve the equation $b_n=2b_{n-1}$ with $b_0=1$. By @thm-rec-prod we have $b_n=\prod_{k=1}^n2=2^n$. Therefore, by @thm-rec-sumprod, we have $a_n=b_nc_n$, where $c_n$ satisfies the recurrence relation
$$c_n=c_{n-1}+\frac1{2^n},\qquad c_0=0$$
So by @thm-rec-sum we have $c_n=\sum_{k=1}^n\frac1{2^k}$. Hence
$$a_n=b_nc_n=2^n\sum_{k=1}^n\frac1{2^k}=\sum_{k=1}^n2^{n-k}=\sum_{k=0}^{n-1}2^k=2^n-1.$$

But sometimes there are ingenious ways that are much simpler. Let $x_n=a_n+1$. Then we have
$$x_n=a_n+1=2a_{n-1}+1+1=2(x_{n-1}-1)+2=2x_{n-1}.$$
So $x_n$ satisfies the recurrence relation $x_n=2x_{n-1}$, and since $x_0=1$, by @thm-rec-prod we have $x_n=2^n$. Hence $a_n=x_n-1=2^n-1$.
:::

::: aside c4-04-023
+++ body
Of course this is a very simple problem, in which $f(n)$ and $g(n)$ are constant functions. Taking $f(n)=c\neq1$ and $g(n)=d$, find the solution in the general case.
+++ more_label
Answer
+++ more
$a_n=c^na_0+d\,\frac{c^n-1}{c-1}$. (The same trick: $x_n=a_n+\frac d{c-1}$ satisfies $x_n=cx_{n-1}$.)
:::

::: paragraph c4-04-024
+++ text
In fact we arrived at the second method of solving the above recurrence equation because we already knew that the solution of this equation is $a_n=2^n-1$, and so we could guess that the sequence $a_n+1$ behaves better than the sequence $a_n$ and satisfies a simpler recurrence equation. There is yet another method, which will be presented in the next section.
:::

::: paragraph c4-04-025
+++ text
Sometimes the solution of a recurrence equation can be obtained by guessing, and since the solution of a recurrence equation is unique, if the solution that we have guessed satisfies the equation and the initial conditions, we conclude that we really have found the solution.
:::

::: example c4-04-026 {"label": "binet"}
+++ body
Obtain the explicit solution of the Fibonacci equation, that is,
$$a_n=a_{n-1}+a_{n-2}$$
with the conditions $a_0=0$ and $a_1=1$.
+++ sol
We guess that the solution is of the form $a_n=\lambda^n$. Let us put this solution to the test. If $\lambda^n$ is to be a solution of this equation, then we must have
$$\lambda^n=\lambda^{n-1}+\lambda^{n-2}.$$
So $\lambda^2=\lambda+1$, and hence
$$\lambda=\frac{1\pm\sqrt5}2.$$
Both of the sequences $\bigl(\frac{1+\sqrt5}2\bigr)^n$ and $\bigl(\frac{1-\sqrt5}2\bigr)^n$ satisfy the equation, and since the equation is *linear*, every linear combination of them satisfies the equation too. Therefore
$$a_n=\alpha\left(\frac{1+\sqrt5}2\right)^n+\beta\left(\frac{1-\sqrt5}2\right)^n$$
and from the conditions $a_0=0$ and $a_1=1$ we can obtain $\alpha$ and $\beta$. We have
$$0=a_0=\alpha+\beta,\qquad 1=a_1=\alpha\,\frac{1+\sqrt5}2+\beta\,\frac{1-\sqrt5}2.$$
As a result $\alpha=-\beta=\frac1{\sqrt5}$, and hence
$$a_n=\frac{\left(\frac{1+\sqrt5}2\right)^n-\left(\frac{1-\sqrt5}2\right)^n}{\sqrt5}.$$
:::

::: aside c4-04-027
+++ body
*How did we come to make such a guess?* 🤔 *And if our guess was right, why did the solution not turn out to be of the form* $\lambda^n$*, but of the form* $\alpha\lambda_1^n+\beta\lambda_2^n$*?* 😅
+++ more_label
Answer
+++ more
The guess comes from the earlier solutions: $2^n$, $3^n$ and so on were all exponential. And the guess was right! Each of $\lambda_1^n$ and $\lambda_2^n$ really does satisfy the *equation*; it is just that neither of them on its own satisfies the *initial conditions*. The linear combination provides the freedom that is needed to meet two initial conditions.
:::

::: aside c4-04-028
+++ body
Check this solution for the first few values of $n$. Why is it that, although $\sqrt5$ is irrational, the result always comes out as an integer?
:::

::: history c4-04-029
+++ body
This formula is usually called *Binet's formula*, after Jacques Philippe Marie Binet, who published it in 1843. But more than a century earlier Abraham de Moivre had arrived at the same formula by the method of generating functions (next section), and he published it in 1730; Daniel Bernoulli knew it too.
:::

::: paragraph c4-04-030
+++ text
What we did in the above example can be generalised as follows.
:::

::: theorem c4-04-031 {"label": "homog"}
+++ body
Suppose that the sequence $\{a_n\}$ satisfies the recurrence relation
$$c_0a_n+c_1a_{n-1}+\cdots+c_ma_{n-m}=0\qquad(n\geqslant m)$$
where $c_0$ and $c_m$ are nonzero. If $\lambda_1$, $\ldots$, $\lambda_k$ are the distinct roots (real or complex) of the [characteristic equation]{.gls key=characteristic-polynomial}
$$c_0x^m+c_1x^{m-1}+\cdots+c_{m-1}x+c_m=0$$
and the multiplicity of $\lambda_i$ is $m_i$, then
$$a_n=\sum_{i=1}^k\bigl(\alpha_{i1}+\alpha_{i2}n+\cdots+\alpha_{im_i}n^{m_i-1}\bigr)\lambda_i^n,$$
where the $\alpha_{ij}$ are constants that are determined by the initial conditions of the recurrence relation.
:::

::: proof c4-04-032 {"of": "thm-homog"}
+++ body
Let $a_n=\lambda^n$. Then $c_0\lambda^n+c_1\lambda^{n-1}+\cdots+c_m\lambda^{n-m}=0$. So $\lambda$ satisfies the equation $p(x)=c_0x^m+c_1x^{m-1}+\cdots+c_{m-1}x+c_m=0$. But if $\lambda$ is a root of this equation with multiplicity $t$, then $p(x)$ is divisible by $(x-\lambda)^t$, and so we can write $p(x)=(x-\lambda)^tq(x)$. If we compute the successive derivatives of $p$, we see that $\lambda$ is also a root of the derivatives of $p$ from the first to the $(t-1)$th:
$$p(\lambda)=p'(\lambda)=\cdots=p^{(t-1)}(\lambda)=0.$$
The same is true of the polynomial $x^{n-m}p(x)=c_0x^n+c_1x^{n-1}+\cdots+c_mx^{n-m}$ (it has the root $\lambda\neq0$ with the same multiplicity). Now consider the operator $D=x\frac{d}{dx}$, which takes $x^j$ to $jx^j$. With a little calculation we see that for $s<t$ the expression $D^s\bigl(x^{n-m}p(x)\bigr)$ is zero at $x=\lambda$, that is,
$$c_0n^s\lambda^n+c_1(n-1)^s\lambda^{n-1}+\cdots+c_m(n-m)^s\lambda^{n-m}=0.$$
Therefore $a_n=n^s\lambda^n$, for $s=0,1,\ldots,t-1$, also satisfies our recurrence relation. Since the equation is linear, every linear combination of these solutions satisfies the equation as well.

It remains to show that *every* solution is of this form. A solution is completely determined by the $m$ initial values $a_0$, $\ldots$, $a_{m-1}$. On the other hand, the $m$ solutions that we constructed above (there are $m_1+\cdots+m_k=m$ of them) are linearly independent; that is, the system of $m$ equations in $m$ unknowns that we get by equating the initial values always has a solution. So for any initial conditions we can find the $\alpha_{ij}$ in such a way that the above linear combination has those very initial values, and by uniqueness this combination is the solution itself.
:::

::: aside c4-04-033
+++ body
(2026 edition) In the earlier editions the proof showed only that the expressions $n^s\lambda_i^n$ are solutions, and the question "why must every solution of this equation necessarily be a linear combination of these few solutions?" had been left to the margin. We have added the last paragraph of the proof to answer this question. The linear independence of these $m$ solutions is one form of the fact that a determinant resembling the *Vandermonde determinant* is nonzero.
:::

::: paragraph c4-04-034
+++ text
In the next example we see an application of this method.
:::

::: example c4-04-035 {"label": "det"}
+++ body
Let $r$ and $s$ be two real numbers, and let $A_n$ be the $n\times n$ matrix whose entries on the main diagonal are equal to $r$, whose entries above the main diagonal are equal to $r-s$ and whose entries below the main diagonal are equal to $s$. Find a recurrence relation for computing the determinant of $A_n$, and solve it.
+++ sol
By "above the diagonal" and "below the diagonal" we mean the entries that are right next to the main diagonal; the remaining entries are zero:
$$A_4=\begin{pmatrix}r&r-s&0&0\\s&r&r-s&0\\0&s&r&r-s\\0&0&s&r\end{pmatrix}.$$
If we compute the determinant of $A_n$ by expanding along the first row, we have
$$\det(A_n)=r\det(A_{n-1})-(r-s)\det(B_{n-1})$$
where $B_{n-1}$ is an $(n-1)\times(n-1)$ matrix whose first column is $(s,0,\ldots,0)$ and which, if we set aside its first row and first column, leaves an $(n-2)\times(n-2)$ matrix that is just $A_{n-2}$. So to compute the determinant of the matrix $B_{n-1}$ we can expand along the first column, and hence we have
$$\det(A_n)=r\det(A_{n-1})-(r-s)s\det(A_{n-2}).$$
As a result, if $a_n=\det(A_n)$, then
$$a_n=ra_{n-1}-(r-s)sa_{n-2},$$
where $a_1=r$ and $a_2=r^2-s(r-s)=r^2-rs+s^2$. (If we put $a_0=1$, the relation is true for $n=2$ as well.)

To solve this recurrence relation, by @thm-homog we must first solve the equation
$$x^2-rx+(r-s)s=0$$
The roots of this equation are $r-s$ and $s$. (If $(r-s)s=0$, the relation is simply $a_n=ra_{n-1}$ and hence $a_n=r^n$, which agrees with the result below; so let $(r-s)s\neq0$.) Now two cases arise.

**First case.** $r\neq2s$. In this case the roots of the equation are distinct, and the solution of the recurrence relation is of the form $a_n=\alpha(r-s)^n+\beta s^n$. From $a_0=1$ and $a_1=r$ we have $\alpha+\beta=1$ and $\alpha(r-s)+\beta s=r$, so
$$\alpha=\frac{r-s}{r-2s},\qquad\beta=\frac{-s}{r-2s},\qquad a_n=\frac{(r-s)^{n+1}-s^{n+1}}{r-2s}.$$

**Second case.** $r=2s$. In this case the equation has the double root $r-s=s$, and so $a_n=(\alpha+\beta n)s^n$, where by the initial conditions $\alpha=\beta=1$, and hence $a_n=(1+n)s^n$.

Therefore one can say that
$$\det(A_n)=\begin{cases}\dfrac{(r-s)^{n+1}-s^{n+1}}{r-2s}&r\neq2s,\\[2ex](1+n)s^n&r=2s.\end{cases}$$
:::

::: aside c4-04-036
+++ body
Let $n$ be a natural number. How many permutations $\alpha$ of the $n$ numbers $1$ to $n$ are there in which the value of $\alpha(1)$ is $1$ or $2$, the value of $\alpha(n)$ is $n-1$ or $n$, and the value of $\alpha(i)$, for each $i$ from $2$ to $n-1$, is $i-1$ or $i$ or $i+1$? What has this question to do with the above example?
+++ more_label
Answer
+++ more
$F_{n+1}$ (the Fibonacci number, with $F_1=F_2=1$). In such a permutation each number is either in its own place or changes places with its neighbour; so the permutations are just the tilings of a $1\times n$ strip with tiles $1\times1$ and $1\times2$.<br>

The connection with the above example: in the expansion of the determinant of a tridiagonal matrix only permutations of this very kind give a nonzero term; each fixed point contributes the factor $r$, and each exchange $i\leftrightarrow i+1$ the factor $-(r-s)s$. So if $r=1$ and $-(r-s)s=1$, that is, $s^2-s-1=0$, the determinant counts exactly the number of these permutations. With $s=\frac{1-\sqrt5}2$ we have $r-s=\frac{1+\sqrt5}2$ and $r-2s=\sqrt5$, and the formula of the first case turns into the Fibonacci formula of @exm-binet itself!
:::

::: paragraph c4-04-037
+++ text
The recurrence relation $c_0a_n+c_1a_{n-1}+\cdots+c_ma_{n-m}=0$, which was examined in the above theorem, is called *homogeneous*. In the case
$$c_0a_n+c_1a_{n-1}+\cdots+c_ma_{n-m}=f(n)$$
where $f$ is an arbitrary function defined on the natural numbers, the equation is called *inhomogeneous*. If we have no initial condition for the homogeneous equation, the solution that is obtained for it is called the *general solution* of this equation. If we can obtain the general solution of the homogeneous equation and guess just one solution of the corresponding inhomogeneous equation, then we can obtain the general solution of the inhomogeneous equation. The solution that is guessed is called a *particular solution* of the inhomogeneous equation.
:::

::: aside c4-04-038
+++ body
Usually the best guess one can make is to take a solution of the same kind as $f$. For instance, if $f$ is a polynomial, one can try a solution that is a polynomial, and if $f(n)=c\,\mu^n$, a solution of the form $\gamma\mu^n$ (and if $\mu$ is a simple root of the characteristic equation, $\gamma n\mu^n$).
:::

::: theorem c4-04-039 {"label": "inhomog"}
+++ body
Suppose that the sequence $\{a_n\}$ satisfies the recurrence relation
$$c_0a_n+c_1a_{n-1}+\cdots+c_ma_{n-m}=f(n)$$
where $c_0$ and $c_m$ are nonzero. If $a_n^{(h)}$ is the general solution of the corresponding homogeneous equation and $a_n^{(p)}$ is a particular solution of the inhomogeneous equation, then
$$a_n=a_n^{(h)}+a_n^{(p)}$$
is the general solution of the inhomogeneous equation.
:::

::: proof c4-04-040 {"of": "thm-inhomog"}
+++ body
By the hypotheses of the theorem we have
$$c_0a_n^{(h)}+\cdots+c_ma_{n-m}^{(h)}=0,\qquad c_0a_n^{(p)}+\cdots+c_ma_{n-m}^{(p)}=f(n).$$
Adding these two equalities, we see that $a_n^{(h)}+a_n^{(p)}$ satisfies the inhomogeneous equation. Conversely, if $a_n$ is a solution of the inhomogeneous equation, by subtracting the same two equalities we see that $a_n-a_n^{(p)}$ satisfies the homogeneous equation, and so it is one of the solutions $a_n^{(h)}$. Hence the claim holds.
:::

::: example c4-04-041 {"label": "pizza"}
+++ body
We have divided a circle into $n$ equal sectors and have numbered these slices clockwise from $1$ to $n$. We want to colour the slices with $k$ colours in such a way that no two adjacent slices have the same colour. In how many ways can this be done?
+++ sol
We denote the answer to the problem by $a_n$. We have
$$a_1=k,\qquad a_2=k(k-1),\qquad a_3=k(k-1)(k-2);$$
because if we have one slice, we can colour this one slice in $k$ ways; if we have two slices, then the first slice is coloured in $k$ ways **and** the second slice in $k-1$ ways; and if we have three slices, then the first slice is coloured in $k$ ways **and** the second slice in $k-1$ ways, **and** since the colour of the third slice must differ both from that of the first slice and from that of the second, it is coloured in $k-2$ ways.

But the problem is a little harder when we have four slices, because in this case the colour of the third slice may **or** may not be the same as the colour of the first. If it is the same, then the first slice is coloured in $k$ ways **and** the second in $k-1$ ways **and** the third in $1$ way **and** the fourth in $k-1$ ways. But if the first and the third slices are not of the same colour, then the first is coloured in $k$ ways **and** the second in $k-1$ ways **and** the third in $k-2$ ways **and** the fourth, too, in $k-2$ ways. As a result
$$a_4=k(k-1)^2+k(k-1)(k-2)^2.$$
Now we try to obtain a recurrence relation for determining $a_n$. First we solve another problem. Suppose it does not matter whether slices number $1$ and $n$ have the same colour. That is, we want to count the ways in which $n$ slices can be coloured so that numbers $1$ and $2$ are not of the same colour **and** numbers $2$ and $3$ are not of the same colour **and** $\ldots$ **and** numbers $n-1$ and $n$ are not of the same colour. Clearly, by the rule of product, this can be done in $k(k-1)^{n-1}$ ways. Now we observe that the two slices $1$ and $n$ are not of the same colour **or** they are of the same colour.

If $1$ and $n$ are not of the same colour, then we have done the colouring of our own problem, and this can be done in $a_n$ ways. But if $1$ and $n$ are of the same colour, then we can say that these two slices were really one, and we have done the colouring of our own problem for $n-1$ slices, which can be done in $a_{n-1}$ ways. As a result
$$a_n+a_{n-1}=k(k-1)^{n-1},\qquad n\geqslant3.$$
Now we set about solving this recurrence relation. According to @thm-inhomog, we must first solve the corresponding homogeneous equation, that is, $a_n+a_{n-1}=0$. By @thm-homog the general solution of this equation is of the form $\alpha\lambda^n$, where $\lambda$ is the root of the equation $x+1=0$. So $a_n^{(h)}=\alpha(-1)^n$. On the other hand, since the right-hand side of this inhomogeneous equation is a multiple of $(k-1)^{n}$, we guess that the particular solution is of the form $\gamma(k-1)^n$. Putting this solution into the equation, we have $\gamma(k-1)^n+\gamma(k-1)^{n-1}=k(k-1)^{n-1}$, that is, $\gamma k=k$ and $\gamma=1$. So
$$a_n^{(p)}=(k-1)^n$$
is a particular solution of the inhomogeneous equation. As a result $a_n=\alpha(-1)^n+(k-1)^n$, and since $a_3=k(k-1)(k-2)$, we have
$$\alpha=(k-1)^3-k(k-1)(k-2)=(k-1)\bigl(k^2-2k+1-k^2+2k\bigr)=k-1.$$
Therefore for $n\geqslant2$
$$a_n=(k-1)^n+(-1)^n(k-1).$$
:::

::: figure c4-04-042 {"label": "pizza", "image": "local:pizza"}
+++ caption
A colouring of the six slices of a pizza with three colours in such a way that no two adjacent slices have the same colour. The total number of these colourings is $a_6=2^6+2=66$. If we disregard the fact that slices $1$ and $6$ are adjacent, we have $3\cdot2^5=96$ colourings; the $30$ extra ones are just the colourings in which $1$ and $6$ have the same colour, that is, $a_5=2^5-2=30$.
+++ alt
A circle in six sectors, coloured in turn with three colours
:::

::: aside c4-04-043
+++ body
Before you read the rest of the solution, it would not be a bad idea to examine the case $n=5$ for yourself. The final answer is right for $n=2$ and $n=3$ too. Is it right for $n=1$ as well?
:::

::: paragraph c4-04-044
+++ text
The following lab carries out all these steps for any linear relation with constant coefficients (up to order three, with an arbitrary constant term): it builds the first terms of the sequence, finds the roots of the characteristic equation (complex ones if need be), obtains the coefficients $\alpha_{ij}$ from the initial conditions and compares the explicit solution with the actual terms. It also writes down the generating function of the sequence, which is the subject of the next section.
:::

::: lab c4-04-045
+++ title
The Recurrence Solver
+++ body
Enter the coefficients $c_1$, $c_2$, $c_3$ and the constant term $d$ in $a_n=c_1a_{n-1}+c_2a_{n-2}+c_3a_{n-3}+d$ together with the initial values, or choose one of the examples (Fibonacci, the Tower of Hanoi, a determinant, a double root, $2\times n$ tilings and so on). When $d\neq0$, the lab adds the root $1$ to the characteristic equation; why is this the right thing to do?
:::

::: code c4-04-046 {"lang": "python", "runnable": true}
+++ code
from fractions import Fraction as Fr

def run(rec, init, N=12):            # the first terms of a recurrence relation
    a = list(init)
    for n in range(len(a), N):
        a.append(rec(a, n))
    return a

# a_n = a_{n-1} + 2n - 1,  a_0 = 5
print(run(lambda a, n: a[-1] + 2 * n - 1, [5]), [n * n + 5 for n in range(12)])
# a_n = 2^n a_{n-1},  a_0 = 3
print(run(lambda a, n: 2 ** n * a[-1], [3], 6), [3 * 2 ** (n * (n + 1) // 2) for n in range(6)])
# a_n = 2^n a_{n-1} + 2n - 1,  a_0 = 1  (the explicit solution with exact fractions)
closed = [2 ** (n * (n + 1) // 2) * (1 + sum(Fr(2 * k - 1, 2 ** (k * (k + 1) // 2)) for k in range(1, n + 1)))
          for n in range(7)]
print(run(lambda a, n: 2 ** n * a[-1] + 2 * n - 1, [1], 7), [int(c) for c in closed])

# Binet's formula with high precision
from decimal import Decimal, getcontext
getcontext().prec = 60
r5 = Decimal(5).sqrt()
phi, psi = (1 + r5) / 2, (1 - r5) / 2
print([int(((phi ** n - psi ** n) / r5).to_integral_value()) for n in range(15)])

# the pizza: direct counting against (k-1)^n + (-1)^n (k-1)
from itertools import product
for k in (2, 3, 4):
    print(k, [sum(all(c[i] != c[(i + 1) % n] for i in range(n)) for c in product(range(k), repeat=n))
              for n in range(2, 8)], [(k - 1) ** n + (-1) ** n * (k - 1) for n in range(2, 8)])
:::

## c4-05 | 4.5 | Generating Functions

::: quote c4-05-000 {"image": "local:wittgenstein.jpg"}
+++ years
1889–1951
+++ text
Everything that can be said, can be said clearly.
+++ author
Ludwig Wittgenstein
:::

::: paragraph c4-05-001
+++ text
Let $\{a_n\}_{n=0,1,\ldots}$ be a sequence. With the help of this sequence one can define a function as follows:
$$f(x)=a_0+a_1x+a_2x^2+\cdots$$
We call this function the [generating function]{.gls key=generating-function} of the sequence $\{a_n\}$. Getting to know this function and examining its properties can help us to identify the sequence $\{a_n\}$.
+++ voice
The generating function: a clothesline on which we hang up all the terms of the sequence
:::

::: paragraph c4-05-002
+++ text
When we write the generating function of a sequence we are dealing with an infinite sum, which may or may not exist for a particular $x$. In this discussion we take it that this representation of the generating function is merely a symbolic form, in which what matters to us is determining the coefficients rather than computing the value of $f(x)$ for a particular $x$. So whenever in this section we meet an infinite representation such as $\sum_{n=0}^\infty a_nx^n$, we regard the series in question as convergent and the representation as valid.
:::

::: aside c4-05-003
+++ body
This can be made completely precise: *formal power series* are just sequences of coefficients, which are multiplied together by the rule of the Cauchy product (further down in this section), and there is never any need to take $x$ to be a number. Herbert Wilf summed up this point of view as follows: *"A generating function is a clothesline on which we hang up a sequence of numbers for display."*
:::

::: paragraph c4-05-004
+++ text
Let us give an example to make things clear. We consider the sequence $a_n=1$. The generating function of this sequence is
$$f(x)=1+x+x^2+x^3+\cdots$$
If $|x|<1$, then the value of this series exists and is equal to $\frac1{1-x}$. So the value of $f(x)$ exists only for those $x$ for which $|x|<1$, and only in this case is the above sum valid. But since in the discussion of the present section we are merely in search of an explicit answer to recurrence relations, in cases like this we say, without mentioning the condition $|x|<1$, that the generating function of the sequence $a_n=1$ is $\frac1{1-x}$.
:::

::: example c4-05-005 {"label": "fib-gf"}
+++ body
Find the generating function of the Fibonacci sequence.
+++ sol
In this section we consider the Fibonacci sequence with the initial conditions
$$F_0=1,\qquad F_1=1,\qquad F_n=F_{n-1}+F_{n-2},\quad n\geqslant2$$
Therefore
$$\begin{aligned}f(x)&=\sum_{n=0}^\infty F_nx^n=1+x+\sum_{n=2}^\infty(F_{n-1}+F_{n-2})x^n\\
&=1+x+x\sum_{n=1}^\infty F_nx^n+x^2\sum_{n=0}^\infty F_nx^n\\
&=1+x+x\bigl(f(x)-1\bigr)+x^2f(x).\end{aligned}$$
As a result $f(x)(1-x-x^2)=1$ and
$$f(x)=\frac{1}{1-x-x^2}.$$
:::

::: aside c4-05-006
+++ body
Can the generating function of every recurrent sequence be determined explicitly?
+++ more_label
Answer
+++ more
For relations that are *linear with constant coefficients*, always: the generating function is a rational function whose denominator is $1-c_1x-\cdots-c_mx^m$ (the characteristic equation itself, with its coefficients in reverse order). The lab of the last section writes down this fraction for any relation. For other relations (such as those of $D_n$ or $C_n$, which we shall see below) we sometimes get an algebraic or a differential equation, which may or may not be solvable.
:::

::: paragraph c4-05-007
+++ text
It would not be a bad idea to obtain the generating functions of a few other famous sequences too.
:::

::: example c4-05-008 {"label": "hanoi-gf"}
+++ body
Find the generating function of the sequence in the problem of the Tower of Hanoi.
+++ sol
We have $a_0=0$ and $a_n=2a_{n-1}+1$ for $n\geqslant1$. Therefore
$$f(x)=\sum_{n=1}^\infty(2a_{n-1}+1)x^n=2x\sum_{n=0}^\infty a_nx^n+\sum_{n=1}^\infty x^n=2xf(x)+\frac x{1-x}.$$
As a result
$$f(x)=\frac{x}{(1-x)(1-2x)}=\frac1{1-2x}-\frac1{1-x}.$$
:::

::: paragraph c4-05-009
+++ text
Sometimes we may meet the derivatives of $f$ as well. Look at the next example.
:::

::: example c4-05-010 {"label": "der-ode"}
+++ body
Let $D_n$ be the number of derangements of $n$ numbers. Find a differential equation that is satisfied by the generating function of the sequence $\{D_n\}$.
+++ sol
We have (@cor-derangement2)
$$D_0=1,\qquad D_n=nD_{n-1}+(-1)^n,\quad n\geqslant1.$$
Therefore
$$f(x)=\sum_{n=0}^\infty D_nx^n=1+\sum_{n=1}^\infty nD_{n-1}x^n+\sum_{n=1}^\infty(-x)^n.$$
But since $f(x)=\sum_{n=0}^\infty D_nx^n$, we have $xf(x)=\sum_{n=0}^\infty D_nx^{n+1}$, and so
$$\bigl(xf(x)\bigr)'=\sum_{n=0}^\infty(n+1)D_nx^n=\sum_{n=1}^\infty nD_{n-1}x^{n-1}.$$
As a result $\sum_{n=1}^\infty nD_{n-1}x^n=x\bigl(xf(x)\bigr)'=xf(x)+x^2f'(x)$. Therefore
$$f(x)=1+xf(x)+x^2f'(x)-\frac{x}{1+x}$$
and hence
$$x^2f'(x)+(x-1)f(x)+\frac1{1+x}=0.$$
:::

::: paragraph c4-05-011
+++ text
But we can determine the generating function of this sequence exactly only if we are able to solve the differential equation that we have obtained. (A *differential equation* is an equation whose unknown is a function, and in which the function itself and its derivatives appear.)
:::

::: aside c4-05-012
+++ body
Can you solve this differential equation?
+++ more_label
Answer
+++ more
Not in the form of an ordinary function near zero! The coefficients $D_n$ grow like $n!/e$, and this series does not converge for any $x\neq0$; it is only a formal series. The differences between the solutions of this equation behave near zero like $e^{-1/x}$, and no power series notices them. The moral: for sequences that grow like $n!$ the *exponential* generating function is more suitable; a few pages further on we shall solve this same sequence with it.
:::

::: paragraph c4-05-013
+++ text
It sometimes happens that, in order to determine the generating function of a sequence, we have to multiply two infinite sums of the form $\sum_{n=0}^\infty a_nx^n$ and $\sum_{n=0}^\infty b_nx^n$ together and write the result in the form $\sum_{n=0}^\infty c_nx^n$.
:::

::: theorem c4-05-014 {"label": "cauchy"}
+++ body
Let
$$f(x)=\sum_{n=0}^\infty a_nx^n,\qquad g(x)=\sum_{n=0}^\infty b_nx^n.$$
Then
$$f(x)g(x)=\sum_{n=0}^\infty c_nx^n,\qquad\text{where}\qquad c_n=\sum_{i=0}^na_ib_{n-i}.$$
:::

::: proof c4-05-015 {"of": "thm-cauchy"}
+++ body
To obtain the term in $x^n$ in the product, we must choose the term $a_ix^i$ from the first bracket **and** the term $b_jx^j$ from the second bracket with $i+j=n$, where $i$ can be $0$ **or** $1$ **or** $\ldots$ **or** $n$. So the coefficient of $x^n$ is $\sum_{i=0}^na_ib_{n-i}$.

Another proof, by differentiation: if $h(x)=f(x)g(x)$, then $c_0=h(0)=a_0b_0$, $c_1=h'(0)=f'(0)g(0)+f(0)g'(0)=a_1b_0+a_0b_1$ and
$$2!\,c_2=h''(0)=f''(0)g(0)+2f'(0)g'(0)+f(0)g''(0)=2!\,(a_2b_0+a_1b_1+a_0b_2),$$
and in the same way (with Leibniz's rule for the $n$th derivative of a product) the claim is proved by induction on $n$.
:::

::: aside c4-05-016
+++ body
Give a combinatorial proof of this result: if $a_i$ is the number of objects "of the first kind" with weight $i$, and $b_j$ the number of objects "of the second kind" with weight $j$, what does $c_n$ count?
:::

::: definition c4-05-017 {"label": "cauchy-product"}
+++ body
Let $\{a_n\}$ and $\{b_n\}$ be two sequences and, for each $n$, let
$$c_n=\sum_{i=0}^na_ib_{n-i}.$$
Then we call $\{c_n\}$ the [Cauchy product]{.gls key=cauchy-product} of the two sequences $\{a_n\}$ and $\{b_n\}$.
:::

::: aside c4-05-018
+++ body
Of which sequences is the sequence $\{\frac{2^n}{n!}\}$ the Cauchy product?
:::

::: example c4-05-019 {"label": "catalan-gf"}
+++ body
Obtain the generating function of the Catalan sequence.
+++ sol
We have (@thm-catalan-rec)
$$C_0=1,\qquad C_{n+1}=\sum_{i=0}^nC_iC_{n-i},\quad n\geqslant0.$$
Now if $f(x)=\sum_{n=0}^\infty C_nx^n$, then by @thm-cauchy
$$f(x)^2=\sum_{n=0}^\infty\Bigl(\sum_{i=0}^nC_iC_{n-i}\Bigr)x^n=\sum_{n=0}^\infty C_{n+1}x^n=\frac1x\sum_{n=1}^\infty C_nx^n=\frac1x\bigl(f(x)-1\bigr).$$
Therefore $xf(x)^2-f(x)+1=0$. As a result
$$f(x)=\frac{1\pm\sqrt{1-4x}}{2x}.$$
:::

::: paragraph c4-05-020
+++ text
But which of the two solutions obtained for $f(x)$ in the above example is acceptable? Since $f$ must be written as a power series about $0$ and $f(0)=C_0=1$, we are obliged to accept the solution $f(x)=\frac{1-\sqrt{1-4x}}{2x}$ for it. A little later we shall discuss this matter.
:::

::: paragraph c4-05-021
+++ text
The question that now arises is how, knowing the generating function of a recurrent sequence, we can determine the sequence explicitly.
:::

::: definition c4-05-022 {"label": "maclaurin"}
+++ body
Let $f$ be a function defined in a neighbourhood of $0$. If we can write $f(x)$ in the form $\sum_{n=0}^\infty a_nx^n$, we say that this series is the [Maclaurin expansion]{.gls key=maclaurin} of the function $f$ about $0$.
:::

::: paragraph c4-05-023
+++ text
Let $f(x)=\sum_{n=0}^\infty a_nx^n$. Then
$$\begin{aligned}f(x)&=a_0+a_1x+a_2x^2+\cdots+a_nx^n+\cdots,\\
f'(x)&=a_1+2a_2x+\cdots+na_nx^{n-1}+\cdots,\\
f''(x)&=2a_2+3\cdot2\,a_3x+\cdots+n(n-1)a_nx^{n-2}+\cdots,\\
&\ \ \vdots\\
f^{(n)}(x)&=n!\,a_n+(n+1)!\,a_{n+1}x+\cdots\end{aligned}$$
Therefore $f^{(n)}(0)=n!\,a_n$, and so $a_n=\frac{f^{(n)}(0)}{n!}$. Hence one can say that if $f$ is a function that has a Maclaurin expansion, then by successive differentiation its Maclaurin expansion can be obtained in the form
$$f(x)=\sum_{n=0}^\infty\frac{f^{(n)}(0)}{n!}x^n$$
:::

::: aside c4-05-024
+++ body
Obtain the Maclaurin expansions of $f'$ and $\int_0^xf$ in terms of the Maclaurin expansion of $f$. Then find the Maclaurin expansion of the function $\ln(1-x)$.
+++ more_label
Answer
+++ more
$\ln(1-x)=-\int_0^x\frac{dt}{1-t}=-\sum_{n=1}^\infty\frac{x^n}n$.
:::

::: paragraph c4-05-025
+++ text
This helps us to determine a recurrent sequence explicitly by using its generating function. Look at the following examples.
:::

::: example c4-05-026 {"label": "fib-explicit"}
+++ body
Using the generating function of the Fibonacci sequence, specify this sequence explicitly.
+++ sol
In @exm-fib-gf we saw that the generating function of the Fibonacci sequence is $f(x)=\frac{-1}{x^2+x-1}$. If $\alpha=\frac{-1-\sqrt5}2$ and $\beta=\frac{-1+\sqrt5}2$, then $\alpha$ and $\beta$ are the roots of $x^2+x-1=0$, and so we can write
$$f(x)=\frac{-1}{(\alpha-x)(\beta-x)}=\frac1{\alpha-\beta}\left(\frac1{\alpha-x}-\frac1{\beta-x}\right).$$
Now since $\frac1{1-x}=\sum_{n=0}^\infty x^n$, we have
$$f(x)=\frac1{\alpha-\beta}\left(\frac1\alpha\sum_{n=0}^\infty\Bigl(\frac x\alpha\Bigr)^n-\frac1\beta\sum_{n=0}^\infty\Bigl(\frac x\beta\Bigr)^n\right)=\frac1{\alpha-\beta}\sum_{n=0}^\infty\left(\frac1{\alpha^{n+1}}-\frac1{\beta^{n+1}}\right)x^n.$$
But we have $\alpha\beta=-1$, and so $\frac1\alpha=-\beta$ and $\frac1\beta=-\alpha$. Also $\alpha-\beta=-\sqrt5$. Therefore
$$f(x)=\frac1{-\sqrt5}\sum_{n=0}^\infty\bigl((-\beta)^{n+1}-(-\alpha)^{n+1}\bigr)x^n=\sum_{n=0}^\infty\frac{\left(\frac{1+\sqrt5}2\right)^{n+1}-\left(\frac{1-\sqrt5}2\right)^{n+1}}{\sqrt5}x^n.$$
On the other hand we had $f(x)=\sum_{n=0}^\infty F_nx^n$. Therefore
$$F_n=\frac{\left(\frac{1+\sqrt5}2\right)^{n+1}-\left(\frac{1-\sqrt5}2\right)^{n+1}}{\sqrt5}.$$
Note that since we had taken other initial values in the last section ($a_0=0$ and $a_1=1$), the answer that we have obtained here differs from the answer of @exm-binet by one unit in the index: $F_n=a_{n+1}$.
:::

::: aside c4-05-027
+++ body
(2026 edition) In the earlier editions, in the second line of this computation, $\bigl(\frac x\alpha\bigr)^n$ appeared by mistake in the second sum in place of $\bigl(\frac x\beta\bigr)^n$.
:::

::: paragraph c4-05-028
+++ text
Although it is much easier to obtain the explicit value of the Fibonacci sequence by the method that we introduced in the last section, this method is not without its charm either.
:::

::: example c4-05-029 {"label": "hanoi-explicit"}
+++ body
Using the generating function, present an explicit answer to the problem of the Tower of Hanoi.
+++ sol
In @exm-hanoi-gf we saw that the generating function of the sequence that answers this question is $f(x)=\frac1{1-2x}-\frac1{1-x}$. Therefore
$$f(x)=\sum_{n=0}^\infty(2x)^n-\sum_{n=0}^\infty x^n=\sum_{n=0}^\infty(2^n-1)x^n.$$
On the other hand we had $f(x)=\sum_{n=0}^\infty a_nx^n$. Therefore $a_n=2^n-1$, and this is the very thing that we had already obtained by two methods.
:::

::: example c4-05-030 {"label": "catalan-explicit"}
+++ body
Using the method of generating functions, determine the Catalan sequence explicitly.
+++ sol
In @exm-catalan-gf we saw that $f(x)=\frac{1\pm\sqrt{1-4x}}{2x}$. Since the function $\frac{1+\sqrt{1-4x}}{2x}$ has no Maclaurin expansion about $0$, we take the function $\frac{1-\sqrt{1-4x}}{2x}$ as the generating function of the Catalan sequence. By successive differentiation of the function $\sqrt{1+y}$ we can obtain the Maclaurin expansion of this function in the form
$$\sqrt{1+y}=1-2\sum_{n=1}^\infty\binom{2n-2}{n-1}\left(\frac{-1}4\right)^n\frac{y^n}n$$
Therefore
$$\begin{aligned}f(x)&=\frac{1-\sqrt{1-4x}}{2x}=\frac1{2x}\left(2\sum_{n=1}^\infty\binom{2n-2}{n-1}\left(\frac{-1}4\right)^n\frac{(-4x)^n}n\right)\\
&=\sum_{n=1}^\infty\binom{2n-2}{n-1}\frac{x^{n-1}}n=\sum_{n=0}^\infty\frac1{n+1}\binom{2n}nx^n.\end{aligned}$$
On the other hand we had $f(x)=\sum_{n=0}^\infty C_nx^n$. Therefore
$$C_n=\frac1{n+1}\binom{2n}n.$$
:::

::: aside c4-05-031
+++ body
Why has the function $\frac{1+\sqrt{1-4x}}{2x}$ no Maclaurin expansion?
+++ more_label
Answer
+++ more
When $x\to0$, the numerator tends to $2$ and the denominator to $0$; so the function is unbounded near zero and cannot be equal to a power series. But in $\frac{1-\sqrt{1-4x}}{2x}$ the numerator tends to zero as well, and its limit at zero is $1=C_0$.
:::

::: paragraph c4-05-032
+++ text
For some sequences it is hard to find the generating function in the form described so far. In such cases it may be possible to obtain the [exponential generating function]{.gls key=egf} of the sequence. For a sequence such as $\{a_n\}$, its exponential generating function is defined by
$$f(x)=\sum_{n=0}^\infty a_n\frac{x^n}{n!}$$
Since the terms "generating function" and "exponential generating function" may be confused, the generating function $\sum_{n=0}^\infty a_nx^n$ of this sequence is sometimes called its *ordinary generating function*.
:::

::: paragraph c4-05-033
+++ text
Since the Maclaurin expansion of the exponential function $e^x$ is
$$e^x=\sum_{n=0}^\infty\frac{x^n}{n!}$$
one can say that the exponential generating function of the constant sequence $1$ is $e^x$, and this is why $\sum_{n=0}^\infty a_n\frac{x^n}{n!}$ has been named the *exponential* generating function of the sequence $\{a_n\}$. In view of what was explained about the Maclaurin expansion, one can say that if $f$ has a Maclaurin expansion, then
$$f(x)=\sum_{n=0}^\infty f^{(n)}(0)\frac{x^n}{n!}.$$
We use this fact in the method of solving recurrence equations by means of the exponential generating function.
:::

::: aside c4-05-034
+++ body
Obtain the exponential generating functions of the sequences in the earlier examples. For instance, the exponential generating function of the sequence of the Tower of Hanoi is $e^{2x}-e^x$.
:::

::: example c4-05-035 {"label": "der-egf"}
+++ body
Using the method of exponential generating functions, find an explicit answer to the problem of the number of derangements of $n$ numbers.
+++ sol
We have $D_0=1$ and $D_n=nD_{n-1}+(-1)^n$ for $n\geqslant1$. Therefore
$$\begin{aligned}f(x)&=\sum_{n=0}^\infty D_n\frac{x^n}{n!}=1+\sum_{n=1}^\infty nD_{n-1}\frac{x^n}{n!}+\sum_{n=1}^\infty\frac{(-x)^n}{n!}\\
&=1+x\sum_{n=1}^\infty D_{n-1}\frac{x^{n-1}}{(n-1)!}+e^{-x}-1=xf(x)+e^{-x}.\end{aligned}$$
As a result $(1-x)f(x)=e^{-x}$, and hence
$$f(x)=\frac{e^{-x}}{1-x}=\left(\sum_{n=0}^\infty\frac{(-1)^n}{n!}x^n\right)\left(\sum_{n=0}^\infty x^n\right)=\sum_{n=0}^\infty\left(\sum_{i=0}^n\frac{(-1)^i}{i!}\right)x^n=\sum_{n=0}^\infty\left(n!\sum_{i=0}^n\frac{(-1)^i}{i!}\right)\frac{x^n}{n!}.$$
On the other hand we had $f(x)=\sum_{n=0}^\infty D_n\frac{x^n}{n!}$. Therefore
$$D_n=n!\sum_{i=0}^n\frac{(-1)^i}{i!}.$$
:::

::: aside c4-05-036
+++ body
Can you solve Catalan's problem by this same method?
:::

::: paragraph c4-05-037
+++ text
As we have seen, combinatorial arguments and the use of double counting can yield beautiful combinatorial identities. The method of generating functions, too, can bring us interesting identities, a few examples of which we examine here. What we have seen so far was the use of the recurrence relation of a sequence in order to determine its generating function, but this is not the whole power of the generating function. Sometimes, when the generating function of a sequence is known, a result about the sequence can be proved. You will become acquainted with this trick in the examples that follow.
:::

::: aside c4-05-038
+++ body
Of which sequence is the function $\frac{(e^x-1)^3}{3!}$ the exponential generating function?
+++ more_label
Answer
+++ more
$\{{n\brace3}\}_n$. The coefficient of $\frac{x^n}{n!}$ in $(e^x-1)^3$ is the number of onto functions from $n$ elements to $3$ elements (each factor $e^x-1=\sum_{k\geqslant1}\frac{x^k}{k!}$ means "one nonempty block"), and dividing by $3!$ makes the boxes identical. The exercises ask for the general case.
:::

::: example c4-05-039 {"label": "der-egf2"}
+++ body
Using the method of exponential generating functions, and without using the recurrence relation $D_n=nD_{n-1}+(-1)^n$, obtain the explicit value of the sequence $\{D_n\}$.
+++ sol
Let $f(x)=\sum_{n=0}^\infty D_n\frac{x^n}{n!}$, where $D_0=1$. Putting $F(x)=e^xf(x)$, we have
$$F(x)=\left(\sum_{n=0}^\infty\frac{x^n}{n!}\right)\left(\sum_{n=0}^\infty\frac{D_n}{n!}x^n\right)=\sum_{n=0}^\infty\left(\sum_{i=0}^n\frac1{i!}\cdot\frac{D_{n-i}}{(n-i)!}\right)x^n=\sum_{n=0}^\infty\left(\sum_{i=0}^n\binom niD_{n-i}\right)\frac{x^n}{n!}.$$
But we know that
$$\sum_{i=0}^n\binom niD_{n-i}=n!.$$
To prove this, we can use double counting. We know that the total number of permutations of $n$ numbers is $n!$. In any permutation exactly $i$ numbers are in their own places, where $i$ can be $0$ **or** $1$ **or** $\ldots$ **or** $n$. The number of permutations in which exactly $i$ numbers are in their own places is $\binom ni$ (the number of choices of $i$ numbers from among $n$ numbers) **multiplied by** $D_{n-i}$ (the number of ways in which the remaining numbers can be deranged). Therefore the above equality holds, and so
$$F(x)=\sum_{n=0}^\infty n!\frac{x^n}{n!}=\frac1{1-x}.$$
As a result $f(x)=F(x)e^{-x}=\frac{e^{-x}}{1-x}$, and $D_n$ can be determined as in the previous example.
:::

::: aside c4-05-040
+++ body
Prove the identity $\sum_{i=0}^n\binom niD_{n-i}=n!$ by using the explicit formula for $D_n$.
:::

::: paragraph c4-05-041
+++ text
The following result is just @thm-ieiden, which this time we prove by the method of generating functions.
:::

::: theorem c4-05-042 {"label": "ieiden-gf"}
+++ body
Let $n$, $m$ and $r$ be natural numbers with $r\leqslant m$. Then
$$\sum_{k=0}^n(-1)^k\binom nk\binom{m+n-k}{r-k}=\binom mr.$$
Moreover, if $m<r$, then this sum is zero. (In this sum $\binom ab=0$ if $b<0$.)
:::

::: proof c4-05-043 {"of": "thm-ieiden-gf"}
+++ body
By successive differentiation of the function $\frac1{(1-x)^{a+1}}$ we see that for every nonnegative integer $a$
$$\frac1{(1-x)^{a+1}}=\sum_{j=0}^\infty\binom{a+j}jx^j.$$
(If $m+n<r$, every term of the sum in the theorem is zero and there is nothing to prove; so let $m+n\geqslant r$.) Therefore, with $a=m+n-r$, the coefficient of $x^{r-k}$ in the expansion of $\frac1{(1-x)^{m+n-r+1}}$ is $\binom{m+n-k}{r-k}$ (for $k\leqslant r$). As a result we have
$$\frac1{(1-x)^{m-r+1}}=(1-x)^n\cdot\frac1{(1-x)^{m+n-r+1}}=\left(\sum_{k=0}^n(-1)^k\binom nkx^k\right)\left(\sum_{j=0}^\infty\binom{m+n-r+j}jx^j\right).$$
Now if we want to compute the coefficient of $x^r$ in the expression on the right-hand side, we must multiply the coefficient of $x^k$ in the first sum by the coefficient of $x^{r-k}$ in the second sum, where $k$ can be $0$ **or** $1$ **or** $\ldots$ **or** $n$. Therefore the coefficient of $x^r$ in the expansion of $\frac1{(1-x)^{m-r+1}}$ is
$$\sum_{k=0}^n(-1)^k\binom nk\binom{m+n-k}{r-k}.$$
On the other hand, if $m\geqslant r$, then $\frac1{(1-x)^{m-r+1}}=\sum_{j=0}^\infty\binom{m-r+j}jx^j$, in which the coefficient of $x^r$ is $\binom mr$, and if $m\leqslant r-1$, then
$$\frac1{(1-x)^{m-r+1}}=(1-x)^{r-1-m}=\sum_{i=0}^{r-1-m}(-1)^i\binom{r-1-m}ix^i$$
and the coefficient of $x^r$ in this expansion is $0$. Hence the claim holds.
:::

::: example c4-05-044 {"label": "sqrt-gf"}
+++ body
Let $\{a_n\}$ be a sequence with $a_0=1$ which, for every $n\geqslant0$, satisfies the relation
$$\sum_{k=0}^na_ka_{n-k}=1$$
Determine the value of $a_n$ explicitly.
+++ sol
Let $f(x)=\sum_{n=0}^\infty a_nx^n$ be the generating function of this sequence. By @thm-cauchy
$$f(x)^2=\sum_{n=0}^\infty\left(\sum_{k=0}^na_ka_{n-k}\right)x^n=\sum_{n=0}^\infty x^n=\frac1{1-x}.$$
Therefore (bearing in mind that $f(0)=a_0=1$)
$$f(x)=\frac1{\sqrt{1-x}}=\sum_{n=0}^\infty\frac{(2n)!}{4^n(n!)^2}x^n=\sum_{n=0}^\infty\frac{\binom{2n}n}{4^n}x^n$$
and so $a_n=\frac1{4^n}\binom{2n}n$. For example, $a_1=\frac12$, $a_2=\frac38$ and $a_3=\frac5{16}$.
:::

::: aside c4-05-045
+++ body
(2026 edition) In the earlier editions the answer to this example appeared as $\frac{(2n)!}{2^{2n}n!}$, which is short of one $n!$ in the denominator; for instance, for $n=2$ this expression is $\frac{24}{32}=\frac34$, whereas $a_2=\frac38$. Prove by induction that the correct value satisfies the above recurrence relation.
:::

::: paragraph c4-05-046
+++ text
The next result is just @thm-partition-k, which we prove by using the exponential generating function.
:::

::: theorem c4-05-047 {"label": "partition-k-egf"}
+++ body
Let $X=\{1,2,\ldots,n\}$. Then the number of $(A_1,A_2,\ldots,A_k)$ for which $A_1\cup A_2\cup\cdots\cup A_k=X$ and the $A_j$ are pairwise disjoint is $k^n$.
:::

::: proof c4-05-048 {"of": "thm-partition-k-egf"}
+++ body
We denote the number we want by $a_{n,k}$. The set $A_1$ can have $i$ elements, where $i$ is $0$ **or** $1$ **or** $\ldots$ **or** $n$. If $A_1$ has $i$ elements, then we must put the $n-i$ other elements into the $k-1$ other sets, and this can be done in $a_{n-i,k-1}$ ways. Therefore
$$a_{n,k}=\sum_{i=0}^n\binom nia_{n-i,k-1}.$$
Now if $f_k(x)=\sum_{n=0}^\infty a_{n,k}\frac{x^n}{n!}$ is the exponential generating function of the sequence $\{a_{n,k}\}_n$, then
$$f_k(x)=\sum_{n=0}^\infty\left(\sum_{i=0}^n\frac{a_{n-i,k-1}}{i!\,(n-i)!}\right)x^n=\left(\sum_{n=0}^\infty\frac{a_{n,k-1}}{n!}x^n\right)\left(\sum_{n=0}^\infty\frac1{n!}x^n\right)=f_{k-1}(x)e^x.$$
Since $f_1(x)=\sum_{n=0}^\infty\frac{x^n}{n!}=e^x$, by an inductive argument we have $f_k(x)=e^{kx}=\sum_{n=0}^\infty k^n\frac{x^n}{n!}$. Thus it follows that $a_{n,k}=k^n$.
:::

::: aside c4-05-049
+++ body
If we impose on the $A_j$ the condition of being nonempty, what is your answer?
+++ more_label
Answer
+++ more
The exponential generating function of each $A_j$ turns into $e^x-1$: the answer is the coefficient of $\frac{x^n}{n!}$ in $(e^x-1)^k$, that is, $k!{n\brace k}=\sum_j(-1)^j\binom kj(k-j)^n$ (@thm-surjections).
:::

::: paragraph c4-05-050
+++ text
The following result, which is just @thm-union, is proved with a little more difficulty.
:::

::: theorem c4-05-051 {"label": "union-egf"}
+++ body
Let $X=\{1,2,\ldots,n\}$. Then the number of $(A_1,A_2,\ldots,A_k)$ for which $A_1\cup A_2\cup\cdots\cup A_k=X$ is $(2^k-1)^n$.
:::

::: proof c4-05-052 {"of": "thm-union-egf"}
+++ body
We denote the number we want by $a_{n,k}$. We let the number of elements of $A_1\setminus\bigcup_{j=2}^kA_j$ be $i$, where $i$ can be $0$ **or** $1$ **or** $\ldots$ **or** $n$. (By $X\setminus Y$ we mean the set of all the elements of $X$ that are not in $Y$.) So first we choose $i$ elements (in $\binom ni$ ways) and put them into $A_1$; these $i$ elements do not appear in any of the sets $A_2$ to $A_k$. Then we put the $n-i$ remaining elements into the $k-1$ remaining sets (in $a_{n-i,k-1}$ ways). Now each of these $n-i$ elements may be in $A_1$ **or** not (in $2^{n-i}$ ways). Therefore
$$a_{n,k}=\sum_{i=0}^n\binom nia_{n-i,k-1}2^{n-i}.$$
Now if $f_k(x)=\sum_{n=0}^\infty a_{n,k}\frac{x^n}{n!}$, then
$$f_k(x)=\sum_{n=0}^\infty\left(\sum_{i=0}^n\frac{a_{n-i,k-1}2^{n-i}}{i!\,(n-i)!}\right)x^n=\left(\sum_{n=0}^\infty\frac{a_{n,k-1}}{n!}(2x)^n\right)\left(\sum_{n=0}^\infty\frac{x^n}{n!}\right)=f_{k-1}(2x)e^x.$$
Since $f_1(x)=e^x$, by an inductive argument we have $f_k(x)=e^{(2^k-1)x}$; because if $f_{k-1}(x)=e^{(2^{k-1}-1)x}$, then $f_k(x)=e^{(2^{k-1}-1)2x}e^x=e^{(2^k-1)x}$. Therefore $a_{n,k}=(2^k-1)^n$.
:::

::: paragraph c4-05-053
+++ text
The following result, too, is just Vandermonde's identity (@thm-vandermonde), which this time we prove by the method of generating functions.
:::

::: theorem c4-05-054 {"label": "vandermonde-gf"}
+++ body
Let $r$, $s$ and $n$ be arbitrary natural numbers with $n\leqslant r+s$. Then
$$\binom{r+s}n=\sum_{i=0}^n\binom ri\binom s{n-i}.$$
:::

::: proof c4-05-055 {"of": "thm-vandermonde-gf"}
+++ body
We know that the generating function of the sequence $\{\binom an\}_{n=0,1,\ldots,a}$ is $\sum_{n=0}^a\binom anx^n=(1+x)^a$. Therefore we have
$$\sum_{n=0}^{r+s}\binom{r+s}nx^n=(1+x)^{r+s}=(1+x)^r(1+x)^s=\left(\sum_{n=0}^r\binom rnx^n\right)\left(\sum_{n=0}^s\binom snx^n\right)=\sum_{n=0}^{r+s}\left(\sum_{i=0}^n\binom ri\binom s{n-i}\right)x^n$$
and so the claim holds.
:::

::: paragraph c4-05-056
+++ text
The following two results, too, are just @thm-natural and @thm-arith, which this time we prove by using the generating function.
:::

::: theorem c4-05-057 {"label": "natural-gf"}
+++ body
Let $n$ and $k$ be natural numbers. Then the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers is $\binom{n-1}{k-1}$.
:::

::: proof c4-05-058 {"of": "thm-natural-gf"}
+++ body
We consider the expression $(x+x^2+x^3+\cdots)^k$. If we want to multiply these $k$ brackets together, each term of each bracket must be multiplied by each term of every other bracket. If we choose $x^{x_1}$ from the first bracket, $x^{x_2}$ from the second bracket, $\ldots$, and $x^{x_k}$ from the $k$th bracket, with $x_1+\cdots+x_k=n$, then $x^n$ results. So the coefficient of $x^n$ is the number of solutions of the equation $x_1+\cdots+x_k=n$ in natural numbers. Therefore, if we denote the number of solutions by $a_n$, then the generating function of the sequence $\{a_n\}$ is
$$f(x)=(x+x^2+x^3+\cdots)^k=x^k(1+x+x^2+\cdots)^k=\frac{x^k}{(1-x)^k}.$$
But by successive differentiation of the function $(1-x)^{-k}$ we can write the Maclaurin expansion of this function in the form
$$\frac1{(1-x)^k}=\sum_{n=0}^\infty\binom{n+k-1}{k-1}x^n$$
As a result
$$f(x)=\sum_{n=0}^\infty\binom{n+k-1}{k-1}x^{n+k}=\sum_{n=k}^\infty\binom{n-1}{k-1}x^n.$$
Therefore $a_n=\binom{n-1}{k-1}$, and so the claim holds.
:::

::: aside c4-05-059
+++ body
If, for instance, we add the condition $x_3\leqslant5$, what is the number we want?
+++ more_label
Answer
+++ more
The third bracket turns into $x+x^2+\cdots+x^5=\frac{x(1-x^5)}{1-x}$; the generating function is $\frac{x^k(1-x^5)}{(1-x)^k}$ and the answer is $\binom{n-1}{k-1}-\binom{n-6}{k-1}$.
:::

::: theorem c4-05-060 {"label": "arith-gf"}
+++ body
Let $n$ and $k$ be natural numbers. Then the number of solutions of the equation $n=x_1+\cdots+x_k$ in whole numbers is
$$\binom{n+k-1}n=\binom{n+k-1}{k-1}.$$
:::

::: proof c4-05-061 {"of": "thm-arith-gf"}
+++ body
In the same way as in the previous proof, this time we consider the expression $(1+x+x^2+x^3+\cdots)^k$, because each $x_i$ can be $0$ as well. The coefficient of $x^n$ in this expression is the number of solutions of the equation $x_1+\cdots+x_k=n$ in whole numbers. Therefore, if we denote the number of solutions by $a_n$, then
$$\sum_{n=0}^\infty a_nx^n=(1+x+x^2+\cdots)^k=\frac1{(1-x)^k}=\sum_{n=0}^\infty\binom{n+k-1}{k-1}x^n.$$
Therefore $a_n=\binom{n+k-1}{k-1}$, and so the claim holds.
:::

::: aside c4-05-062
+++ body
If, for instance, we add the condition that the $x_i$ are odd, what is the number we want?
+++ more_label
Answer
+++ more
The generating function is $\bigl(\frac x{1-x^2}\bigr)^k$; if $n-k$ is odd the answer is $0$, and if $n-k=2j$ is even the answer is $\binom{j+k-1}{k-1}$. (Each $x_i=2y_i+1$.)
:::

::: paragraph c4-05-063
+++ text
One might imagine that the generating function is of use only for solving over again problems for which we had already found some other method of solution. But we know of problems for which there really is no better method than the generating function.
:::

::: example c4-05-064 {"label": "ap-cover"}
+++ body
We have partitioned the set of natural numbers into $n\geqslant2$ arithmetic progressions. In other words
$$\{1,2,3,\ldots\}=A_1\cup A_2\cup\cdots\cup A_n$$
where
$$A_i=\{a_i,\ a_i+d_i,\ a_i+2d_i,\ a_i+3d_i,\ \ldots\}$$
and the $A_i$ are pairwise disjoint. Prove that at least two of the common differences (that is, of the $d_i$) are equal and that
$$\sum_{i=1}^n\frac1{d_i}=1.$$
+++ sol
Let
$$f_i(x)=x^{a_i}+x^{a_i+d_i}+x^{a_i+2d_i}+x^{a_i+3d_i}+\cdots$$
Then
$$\sum_{i=1}^nf_i(x)=x+x^2+x^3+\cdots$$
because the exponents on the left-hand side in fact come from the sets $A_1$ to $A_n$, and since these sets are a partition of $\mathbb{N}$, every natural number has appeared exactly once among the exponents. But we have
$$f_i(x)=x^{a_i}\bigl(1+x^{d_i}+(x^{d_i})^2+\cdots\bigr)=\frac{x^{a_i}}{1-x^{d_i}},\qquad x+x^2+x^3+\cdots=\frac x{1-x}.$$
Therefore (for $|x|<1$)
$$\sum_{i=1}^n\frac{x^{a_i}}{1-x^{d_i}}=\frac x{1-x}.$$
Now suppose that the greatest common difference, $d_n$, has appeared only once, that is, $d_i<d_n$ for $i<n$. (Since $n\geqslant2$, no $A_i$ is the whole of $\mathbb{N}$, and so all the $d_i$ are greater than $1$.) We consider the complex number $z=e^{2\pi\mathrm{i}/d_n}$. We have $z^{d_n}=1$, but $z^{d_i}\neq1$ for $i<n$, and $z\neq1$. If we let $x$ approach $z$ inside the unit circle, along the radius that leads to $z$, the term $\frac{x^{a_n}}{1-x^{d_n}}$ becomes unbounded, but the other fractions on the left-hand side and the fraction on the right-hand side remain bounded. This contradiction shows that the greatest common difference has appeared at least twice; so two of the $d_i$ are equal.

Now since $1-x^{d_i}=(1-x)(1+x+x^2+\cdots+x^{d_i-1})$, we have
$$\sum_{i=1}^n\frac{x^{a_i}}{1+x+x^2+\cdots+x^{d_i-1}}=x.$$
The two sides of this equality are functions that are continuous on the interval $[0,1]$ and equal on $[0,1)$; so they are equal at $x=1$ too, and
$$\sum_{i=1}^n\frac1{d_i}=1.$$
:::

::: aside c4-05-065
+++ body
What right have we to put $x$ equal to $1$? Did we not cancel the expression $1-x$ from both sides on the condition that $x\neq1$? (The answer has come in the last paragraph of the solution: continuity.)
:::

::: aside c4-05-066
+++ body
Can you guess a stronger result about the $d_i$ and prove it? Also, give an example in which the set of natural numbers has been partitioned into *infinitely* many arithmetic progressions with pairwise distinct common differences.
+++ more_label
Answer
+++ more
A stronger result: the greatest common difference is repeated at least twice (this is the very thing that we proved!). This result is known as the *Mirsky–Newman* theorem, and it was conjectured by Erdős. An infinite example: take $A_k$ to be the numbers that are divisible by $2^{k-1}$ but not by $2^k$; then $A_k=\{2^{k-1},\,2^{k-1}+2^k,\,\ldots\}$ with common difference $2^k$, and $\sum_k2^{-k}=1$.
:::

::: example c4-05-067 {"label": "abc"}
+++ body
We denote by $a_n$ the number of solutions of the equation
$$a+2b+3c=n$$
where $a$, $b$ and $c$ are whole numbers. Determine the generating function of the sequence $\{a_n\}$.
+++ sol
We consider the expression
$$(1+x+x^2+x^3+\cdots)(1+x^2+x^4+x^6+\cdots)(1+x^3+x^6+x^9+\cdots)$$
If we choose $x^a$ from the first bracket, $x^{2b}$ from the second bracket and $x^{3c}$ from the third bracket, with $a+2b+3c=n$, then $x^n$ results. So the coefficient of $x^n$ is the number of solutions of the equation $a+2b+3c=n$ in whole numbers. On the other hand, this expression is equal to
$$\frac1{1-x}\cdot\frac1{1-x^2}\cdot\frac1{1-x^3}=\frac1{(1-x)^3(1+x)(1+x+x^2)}$$
$$=\frac{\frac{17}{72}}{1-x}+\frac{\frac14}{(1-x)^2}+\frac{\frac16}{(1-x)^3}+\frac{\frac18}{1+x}+\frac{\frac x9+\frac29}{1+x+x^2}.$$
:::

::: paragraph c4-05-068
+++ text
Although the form $\frac1{(1-x)^3(1+x)(1+x+x^2)}$ in the above example is simpler, writing it as a sum of several fractions makes it possible for us to compute the coefficient $a_n$ in the expansion of the generating function explicitly.
:::

::: aside c4-05-069
+++ body
Do this, and obtain the value of $a_n$ explicitly.
+++ more_label
Answer
+++ more
Using $\frac{x+2}{1+x+x^2}=\frac{(x+2)(1-x)}{1-x^3}=\frac{2-x-x^2}{1-x^3}$ we have
$$a_n=\frac{(n+3)^2}{12}-\frac7{72}+\frac{(-1)^n}8+\frac{\varepsilon_n}9,\qquad\varepsilon_n=\begin{cases}2&3\mid n\\-1&\text{otherwise}\end{cases}.$$
Since the last three terms together are less than $\frac12$ in absolute value, $a_n$ is the integer nearest to $\frac{(n+3)^2}{12}$! This is also the number of partitions of $n$ into parts that are at most $3$. The program at the end of the section checks both.
:::

::: paragraph c4-05-070
+++ text
The trick of using the generating function can appear in problems in two ways: we may use a recurrence relation for the sequence $\{a_n\}$ to determine its generating function, and obtain the Maclaurin expansion of the function in order to find an explicit answer for $\{a_n\}$; or we may determine the generating function by a combinatorial argument, and after that find a recurrence relation or an identity for the sequence $\{a_n\}$. The next theorem offers a beautiful application of the generating function, and it may serve as a happy ending to this discussion.
:::

::: theorem c4-05-071 {"label": "at-most-two"}
+++ body
Let $n$ be a natural number. Then the number of partitions of $n$ into natural numbers in which each number has appeared at most twice is equal to the number of partitions of $n$ into natural numbers that are not multiples of $3$.
:::

::: aside c4-05-072
+++ body
For example, for $n=6$ the partitions of the first kind are $6$, $5+1$, $4+2$, $4+1+1$, $3+3$, $3+2+1$ and $2+2+1+1$, and the partitions of the second kind are $5+1$, $4+2$, $4+1+1$, $2+2+2$, $2+2+1+1$, $2+1+1+1+1$ and $1+1+1+1+1+1$. In both lists we have $7$ partitions.
:::

::: proof c4-05-073 {"of": "thm-at-most-two"}
+++ body
We consider the expression
$$(1+x+x^2)(1+x^2+x^4)(1+x^3+x^6)(1+x^4+x^8)\cdots$$
The coefficient of $x^n$ in this expression is the number of ways in which $n$ can be written as a sum of the form $\varepsilon_1\cdot1+\varepsilon_2\cdot2+\varepsilon_3\cdot3+\cdots$, where $\varepsilon_i$ is $0$, $1$ or $2$. In this way each number appears at most twice, and so if $a_n$ is the number of partitions of $n$ in which each number has appeared at most twice, then the above expression is the generating function of the sequence $\{a_n\}$. As a result
$$\begin{aligned}f(x)&=\frac{(1-x)(1+x+x^2)}{1-x}\cdot\frac{(1-x^2)(1+x^2+x^4)}{1-x^2}\cdot\frac{(1-x^3)(1+x^3+x^6)}{1-x^3}\cdots\\
&=\frac{1-x^3}{1-x}\cdot\frac{1-x^6}{1-x^2}\cdot\frac{1-x^9}{1-x^3}\cdot\frac{1-x^{12}}{1-x^4}\cdots\\
&=\frac1{1-x}\cdot\frac1{1-x^2}\cdot\frac1{1-x^4}\cdot\frac1{1-x^5}\cdot\frac1{1-x^7}\cdots=\prod_{3\nmid k}\frac1{1-x^k}\\
&=\prod_{3\nmid k}(1+x^k+x^{2k}+x^{3k}+\cdots).\end{aligned}$$
(In the third line each numerator $1-x^{3j}$ has been cancelled with the denominator $1-x^{3j}$.) Now the coefficient of $x^n$ in the last product is the number of ways in which $n$ can be written as a sum of the form $\varepsilon_1\cdot1+\varepsilon_2\cdot2+\varepsilon_4\cdot4+\cdots$, where $\varepsilon_i$ is the number of times that $i$ appears in the partition of $n$. In this way the numbers that are multiples of $3$ do not appear in the partition, and so if $b_n$ is the number of partitions of $n$ into natural numbers that are not multiples of $3$, then the above expression is the generating function of the sequence $\{b_n\}$ too. Therefore the two sequences $\{a_n\}$ and $\{b_n\}$ have the same generating function, and so they are equal.
:::

::: aside c4-05-074
+++ body
Prove that the number of partitions of $n$ into natural numbers the greatest of which is $k$ is equal to $\Pi(n,k)$.
+++ more_label
One way
+++ more
Reflect the dot diagram of the partition (whose $i$th row is as long as the $i$th part) in its diagonal: the rows become columns. A partition with exactly $k$ parts turns into a partition whose greatest part is $k$.
:::

::: history c4-05-075
+++ body
In 1748, in the book *Introduction to the Analysis of the Infinite*, Euler proved by this same trick that the number of partitions of $n$ into distinct parts is equal to the number of its partitions into odd parts (one of the exercises of this chapter); the above result is a generalisation of it that James Whitbread Glaisher proved in 1883: "each number at most $d-1$ times" has the same count as "no multiple of $d$". Euler is rightly regarded as the father of the method of generating functions in the theory of partitions.
:::

::: code c4-05-076 {"lang": "python", "runnable": true}
+++ code
from fractions import Fraction as Fr

N = 16
def mul(a, b):                       # the Cauchy product
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N)]
def inv(a):                          # 1/a(x) when a_0 = 1
    b = [Fr(1)] + [Fr(0)] * (N - 1)
    for n in range(1, N):
        b[n] = -sum(a[i] * b[n - i] for i in range(1, n + 1))
    return b
def power(alpha, t):                 # (1 + t x)^alpha
    c = [Fr(1)]
    for n in range(1, N):
        c.append(c[-1] * (alpha - n + 1) / n * t)
    return c
def geo(d):                          # 1/(1 - x^d)
    return [1 if n % d == 0 else 0 for n in range(N)]

print([int(c) for c in inv([1, -1, -1] + [0] * (N - 3))])     # 1/(1-x-x^2)
sq = power(Fr(1, 2), -4)                                        # sqrt(1-4x)
print([int(-sq[n + 1] / 2) for n in range(N - 1)])              # (1-sqrt(1-4x))/2x
s = power(Fr(-1, 2), -1)                                        # 1/sqrt(1-x)
print([str(c) for c in s[:6]], [str(c) for c in mul(s, s)[:6]])
abc = mul(mul(geo(1), geo(2)), geo(3))                          # a + 2b + 3c = n
print(abc)
print([round(Fr((n + 3) ** 2, 12)) for n in range(N)])
two = [1] + [0] * (N - 1)                                       # each part at most twice
for k in range(1, N):
    two = mul(two, [1 if n in (0, k, 2 * k) else 0 for n in range(N)])
no3 = [1] + [0] * (N - 1)                                       # no part a multiple of 3
for k in range(1, N):
    if k % 3:
        no3 = mul(no3, geo(k))
print(two)
print(no3)
:::

::: paragraph c4-05-077
+++ text
Let us not forget that all that we have learnt in this book was meant to enable us to take the first steps towards counting the countables. Of course this is not the whole story. There are still a great many counting problems that cannot be solved by the methods set out in this book. This is perhaps the first step on this inductive path. Without doubt you should be thinking of the next steps, so that you may carry on the inductive process of learning.
+++ voice
The next step: how shall we go on counting?
:::

::: quote c4-05-078 {"image": "local:cayley.jpg"}
+++ years
1821–1895
+++ text
As for everything else, so for a mathematical theory: beauty can be perceived but not explained.
+++ author
Arthur Cayley
:::

## c4-06 | 4.6 | Exercises

::: paragraph c4-06-000
+++ text
In some of the exercises that follow you are asked to obtain a recurrence relation for determining the number of ways of doing something. You may be able to obtain an explicit answer without an inductive argument, but it would not be a bad idea to prove the recurrence relation in question and then obtain the explicit answer. To obtain the explicit answer, use all the methods that you have learnt in this chapter, and compare the solutions with one another.
:::

::: paragraph c4-06-001
+++ text
The exercises that carry the label *new* were added in the 2026 edition, and wherever the statement of an exercise was wrong in the earlier editions, we have mentioned its correction in the hints to that exercise. For the exercises that have a numerical answer we have asked for a numerical instance, so that you can test your answer.
:::

::: heading c4-06-002
+++ title
Finding recurrence relations
:::

::: exercise c4-06-003 {"answer": "89", "tol": "0", "tags": ["pure", "code"]}
+++ body
We have a $1\times n$ rectangle that we want to cover with $1\times1$ squares and $1\times2$ rectangles. Let the number of ways of doing this be $a_n$. Prove that $a_n$ satisfies the recurrence relation
$$a_n=a_{n-1}+a_{n-2},\qquad n\geqslant3$$
with the initial conditions $a_1=1$ and $a_2=2$.
+++ hints
Look at the leftmost tile: it is either a square or a $1\times2$ rectangle.
+++ prompt
The value of $a_{10}$:
:::

::: exercise c4-06-004 {"answer": "171", "tol": "0", "tags": ["pure", "omath"]}
+++ body
In how many ways can a $2\times n$ rectangle be covered with $2\times2$ squares and $1\times2$ rectangles (horizontal or vertical)?
+++ hints
Either the leftmost column is covered by a vertical rectangle, or the first two columns by two horizontal rectangles or by a $2\times2$ square: $a_n=a_{n-1}+2a_{n-2}$.
---
The explicit answer: $a_n=\frac{2^{n+1}+(-1)^n}3$.
+++ prompt
For $n=8$:
:::

::: exercise c4-06-005 {"answer": "42", "tol": "0", "tags": ["pure", "cs"]}
+++ body
How many increasing functions $f$ (that is, with $f(i)\leqslant f(i+1)$) are there from $\{1,2,\ldots,n\}$ to $\{0,1,\ldots,n-1\}$ such that $f(i)<i$ for every $1\leqslant i\leqslant n$?
+++ hints
Turn the graph of $f$ into a lattice path that never goes above the diagonal. The answer is $C_n$.
+++ prompt
For $n=5$:
:::

::: exercise c4-06-006 {"answer": "28642", "tol": "0", "tags": ["pure", "oinf"]}
+++ body
Let $n$ be a natural number. How many $n$-digit numbers with the digits $1$, $2$, $3$, $4$ are there in which $1$ and $2$ do not appear next to each other?
+++ hints
Let $b_n$ be the number of wanted sequences that end in $1$ or $2$, and $c_n$ the number of those that end in $3$ or $4$. Show that $b_n=b_{n-1}+2c_{n-1}$ and $c_n=2(b_{n-1}+c_{n-1})$, and conclude that $a_n=3a_{n-1}+2a_{n-2}$.
+++ prompt
For $n=8$:
:::

::: exercise c4-06-007 {"answer": "132", "tol": "0", "tags": ["pure"]}
+++ body
How many ordered $n$-tuples $(a_1,\ldots,a_n)$ of nonnegative integers are there for which $\sum_{i=1}^na_i=n$ and, for every $1\leqslant i\leqslant n$, we have $a_1+\cdots+a_i\geqslant i$?
+++ hints
Take $a_i$ to be the number of $1$s that are written immediately before the $i$th $0$, that is, after the previous zero. The answer is $C_n$.
+++ prompt
For $n=6$:
:::

::: exercise c4-06-008 {"answer": "1430", "tol": "0", "tags": ["pure", "code"]}
+++ body
How many ordered $n$-tuples $(a_1,\ldots,a_n)$ are there such that
$$1\leqslant a_1\leqslant a_2\leqslant\cdots\leqslant a_n\leqslant n$$
and $a_i=i$ for exactly one $i$?
+++ hints
A computer count for $n=1,2,\ldots,8$ gives the numbers $1,2,5,14,42,132,429,1430$. Guess, and prove!
+++ prompt
For $n=8$:
:::

::: aside c4-06-009
+++ body
If we drop the condition that $a_i=i$ for exactly one $i$, how many $n$-tuples are there?
+++ more_label
Answer
+++ more
$\binom{2n-1}n$ (@thm-arith).
:::

::: exercise c4-06-010 {"answer": "42", "tol": "0", "tags": ["pure"]}
+++ body
How many ordered $2n$-tuples $(a_1,\ldots,a_{2n})$ of nonnegative integers are there for which $a_1=1$, $a_{2n}=0$ and, for every $2\leqslant i\leqslant2n$, we have $a_i-a_{i-1}=\pm1$?
+++ hints
(2026 edition) In the earlier editions the condition was $a_{2n}=1$. But from $a_1$ to $a_{2n}$ we take $2n-1$ steps of $\pm1$, which is an odd number, so $a_{2n}$ and $a_1$ do not have the same parity, and there is no $2n$-tuple with $a_1=a_{2n}=1$.
---
By adding $a_0=0$ at the beginning of the sequence we get a path of $2n$ steps from $0$ to $0$ that never becomes negative (@thm-ballot).
+++ prompt
For $n=5$:
:::

::: exercise c4-06-011 {"answer": "132", "tol": "0", "tags": ["pure", "code"]}
+++ body
How many terms does the expression $\prod_{i=1}^n(x_1+\cdots+x_i)$ contain after it has been simplified?
+++ hints
A term $x_1^{e_1}\cdots x_n^{e_n}$ appears if and only if $e_1+\cdots+e_n=n$ and $e_1+\cdots+e_i\geqslant i$ for every $i$. See the fifth exercise.
+++ prompt
For $n=6$:
:::

::: exercise c4-06-012 {"answer": "1013", "tol": "0", "tags": ["pure"]}
+++ body
We toss a coin $n$ times. In how many ways can heads come up at least twice? First find a recurrence relation for the answer, and then solve it.
+++ hints
The answer is $2^n-n-1$. The recurrence relation: $a_n=2a_{n-1}+(n-1)$; why?
+++ prompt
For $n=10$:
:::

::: heading c4-06-013
+++ title
Generating functions: skills
:::

::: exercise c4-06-014 {"tags": ["pure"]}
+++ body
Let $f$ be the generating function of the sequence $\{a_n\}$. Obtain the generating function of the sequence $\{n^2a_n\}$ in terms of $f$.
+++ hints
The operator $D=x\frac{d}{dx}$ takes the sequence $a_n$ to $na_n$. The answer is $x\bigl(xf'(x)\bigr)'=xf'(x)+x^2f''(x)$.
:::

::: exercise c4-06-015 {"tags": ["pure"]}
+++ body
Let $f$ be the generating function of the sequence $\{a_n\}$, with $a_0=0$. Obtain the generating function of the sequence $\{\frac{a_n}{n^2}\}_{n\geqslant1}$ in terms of $f$.
+++ hints
The inverse of the operator $D$ is dividing by $x$ and integrating: $\int_0^x\frac1t\int_0^t\frac{f(u)}u\,du\,dt$. (We have added the condition $a_0=0$ because $\frac{a_0}{0^2}$ is not defined.)
:::

::: exercise c4-06-016 {"tags": ["pure"]}
+++ body
Let $f$ be the generating function of the sequence $\{a_n\}$ and $c$ a constant. Obtain the generating function of the sequence $\{c^na_n\}$ in terms of $f$.
+++ hints
$f(cx)$.
:::

::: exercise c4-06-017 {"tags": ["pure"]}
+++ body
Of which sequence is the function $f(x)=\frac1{(1-x)^k}$ the generating function?
+++ hints
$\binom{n+k-1}{k-1}$; see the proof of @thm-arith-gf.
:::

::: exercise c4-06-018 {"tags": ["pure"]}
+++ body
Obtain the Maclaurin expansions of the functions $\ln(1-x)$ and $\ln(1+x)$.
:::

::: exercise c4-06-019 {"tags": ["pure"]}
+++ body
Let $f$ be the generating function of the sequence $\{a_n\}$. Obtain the generating functions of the sequences $\{a_{2n}\}$ and $\{a_{2n+1}\}$ in terms of $f$.
+++ hints
$\frac{f(x)+f(-x)}2$ keeps only the even powers. The answers are $\frac{f(\sqrt x)+f(-\sqrt x)}2$ and $\frac{f(\sqrt x)-f(-\sqrt x)}{2\sqrt x}$.
:::

::: exercise c4-06-020 {"tags": ["pure"]}
+++ body
Obtain the ordinary and the exponential generating functions of the sequence $a_n=2^n+3^n$.
+++ hints
$\frac1{1-2x}+\frac1{1-3x}$ and $e^{2x}+e^{3x}$.
:::

::: heading c4-06-021
+++ title
Generating functions and famous numbers
:::

::: aside c4-06-022
+++ body
What connection is there between the ordinary generating function and the exponential generating function of a sequence?
+++ more_label
Answer
+++ more
If $F(x)=\sum a_n\frac{x^n}{n!}$, then (formally) $f(x)=\sum a_nx^n=\int_0^\infty e^{-t}F(xt)\,dt$, because $\int_0^\infty e^{-t}t^n\,dt=n!$. This is the *Laplace–Borel transform*.
:::

::: exercise c4-06-023 {"answer": "966", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $m$ be a fixed natural number. Prove that the function
$$f(x)=\frac{x^m}{(1-x)(1-2x)\cdots(1-mx)}$$
is the generating function of the sequence $a_n={n\brace m}$.
+++ hints
By induction on $m$ and by the relation ${n\brace m}={n-1\brace m-1}+m{n-1\brace m}$, show that $f_m(x)(1-mx)=xf_{m-1}(x)$.
+++ prompt
The coefficient of $x^8$ for $m=3$:
:::

::: exercise c4-06-024 {"tags": ["pure"]}
+++ body
Let $m$ be a fixed natural number. Prove that the function
$$f(x)=\frac{(e^x-1)^m}{m!}$$
is the exponential generating function of the sequence $a_n={n\brace m}$.
:::

::: exercise c4-06-025 {"tags": ["pure"]}
+++ body
Let $m$ be a fixed natural number. Prove that
$$x(x+1)(x+2)\cdots(x+m-1)=\sum_{n=0}^m{m\brack n}x^n,$$
that is, this polynomial is the generating function of the sequence $\{{m\brack n}\}_n$.
+++ hints
(2026 edition) In the earlier editions it was said that this function is the generating function of the sequence $a_n={n\brack m}$; but the fixed number $m$ must sit at the *top*: the product has degree $m$ and its coefficients are ${m\brack0},\ldots,{m\brack m}$. Compare it with @thm-rising.
:::

::: exercise c4-06-026 {"tags": ["pure"]}
+++ body
Let $m$ be a fixed natural number. Prove that the function
$$f(x)=\frac1{m!}\left(\ln\frac1{1-x}\right)^m$$
is the exponential generating function of the sequence $a_n={n\brack m}$.
+++ hints
(2026 edition) The factor $\frac1{m!}$ had been left out in the earlier editions; for $m=2$ and $n=2$ the coefficient of $\frac{x^2}{2!}$ in $\bigl(\ln\frac1{1-x}\bigr)^2=x^2+\cdots$ is $2$, whereas ${2\brack2}=1$.
---
$\ln\frac1{1-x}=\sum_{k\geqslant1}(k-1)!\frac{x^k}{k!}$ is the exponential generating function of "one cycle": $k$ numbers sit round a circle in $(k-1)!$ ways.
:::

::: exercise c4-06-027 {"tags": ["pure", "research"]}
+++ body
Let $m$ be a fixed natural number. Prove that for $0\leqslant n\leqslant m-1$ the coefficient of $\frac{x^n}{n!}$ in the expansion of $\left(\frac x{\ln(1+x)}\right)^m$ is
$$\frac{{m\brace m-n}}{\binom{m-1}n}.$$
Show also that for $0\leqslant n\leqslant m-1$ the coefficient of $\frac{x^n}{n!}$ in the expansion of $\left(\frac x{1-e^{-x}}\right)^m$ is $\frac{{m\brack m-n}}{\binom{m-1}n}$.
+++ hints
(2026 edition) In the earlier editions these two equalities appeared as a complete expansion $\sum_{n=0}^\infty$. But for $n\geqslant m$ the right-hand side is not defined ($\binom{m-1}n=0$), and the equality holds only for $n<m$. For example, for $m=1$: $\frac x{\ln(1+x)}=1+\frac x2-\frac{x^2}{12}+\cdots$.
---
These identities appear in the book *Concrete Mathematics* by Graham, Knuth and Patashnik, and they are connected with the *Stirling polynomials*.
:::

::: exercise c4-06-028 {"tags": ["pure"]}
+++ body
Prove that
$$\begin{aligned}e^{x(y+1)}&=\sum_{m,n\geqslant0}\binom nm\frac{x^n}{n!}y^m,\\
e^{(e^x-1)y}&=\sum_{m,n\geqslant0}{n\brace m}\frac{x^n}{n!}y^m,\\
\frac1{(1-x)^y}&=\sum_{m,n\geqslant0}{n\brack m}\frac{x^n}{n!}y^m,\\
\frac{1-y}{e^{x(y-1)}-y}&=\sum_{m,n\geqslant0}\genfrac\langle\rangle{0pt}{}{n}{m}\frac{x^n}{n!}y^m.\end{aligned}$$
These functions can be called *two-variable ordinary–exponential generating functions*.
+++ hints
(2026 edition) In the last line of the earlier editions there was $\genfrac\langle\rangle{0pt}{}{m}{n}$; but the upper number must be $n$ (the number of numbers in the permutation) and the lower number $m$ (the number of ascents), as in the three other lines. (For $n=0$ let us agree that $\genfrac\langle\rangle{0pt}{}{0}{0}=1$.)
---
The second line: each block of the partition gives one $e^x-1$ and one $y$. The third line: each cycle gives one $\ln\frac1{1-x}$ and one $y$.
:::

::: aside c4-06-029
+++ body
What happens if you put $x$ or $y$ equal to $1$?
+++ more_label
Answer
+++ more
With $y=1$ the second line gives the exponential generating function of the Bell numbers, $e^{e^x-1}$, and the third line gives $\frac1{1-x}=\sum n!\frac{x^n}{n!}$ (all the permutations). In the fourth line we cannot put $y=1$ directly; its limit as $y\to1$ is $\frac1{1-x}$, that is, $\sum_m\genfrac\langle\rangle{0pt}{}{n}{m}=n!$ (@thm-eulerian-sum).
:::

::: exercise c4-06-030 {"answer": "115975", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $\{B_n\}$ be the sequence of Bell numbers. Find the exponential generating function of this sequence.
+++ hints
Translate @thm-bell-rec into the language of exponential generating functions: $f'(x)=e^xf(x)$. The answer is $e^{e^x-1}$.
+++ prompt
The value of $B_{10}$:
:::

::: exercise c4-06-031 {"answer": "201600", "tol": "0", "tags": ["pure", "code"]}
+++ body
Solve the recurrence relation
$$a_0=0,\quad a_1=1,\qquad a_n=-2na_{n-1}+\sum_{k=0}^n\binom nka_ka_{n-k},\quad n\geqslant2$$
by using the exponential generating function.
+++ hints
If $f$ is the exponential generating function, then $f(x)-x=-2xf(x)+f(x)^2$. So $f(x)=\frac{1+2x-\sqrt{1+4x^2}}2$.
---
$a_1=1$, $a_{2m+1}=0$ for $m\geqslant1$, and $a_{2m}=(-1)^m(2m)!\,C_{m-1}$.
+++ prompt
The value of $a_8$:
:::

::: aside c4-06-032
+++ body
Can you devise problems whose answers are these recurrent sequences?
:::

::: exercise c4-06-033 {"answer": "9496", "tol": "0", "tags": ["pure", "code"]}
+++ body
Solve the recurrence relation
$$a_0=1,\quad a_1=1,\qquad a_n=a_{n-1}+(n-1)a_{n-2},\quad n\geqslant2$$
by using the exponential generating function. Show that $a_n$ is the number of permutations of $\{1,\ldots,n\}$ that return to the original state when they are carried out twice (that is, $\alpha(\alpha(i))=i$ for every $i$).
+++ hints
$f'(x)=(1+x)f(x)$, so $f(x)=e^{x+\frac{x^2}2}$.
---
For the combinatorial interpretation: the number $n$ is either fixed ($a_{n-1}$) or changes places with one of the $n-1$ other numbers.
+++ prompt
The value of $a_{10}$:
:::

::: exercise c4-06-034 {"tags": ["pure"]}
+++ body
Using the recurrence relation
$$D_n=(n-1)(D_{n-1}+D_{n-2})$$
obtain the exponential generating function of the sequence $\{D_n\}$, and determine its explicit solution with the conditions $D_0=1$ and $D_1=0$.
+++ hints
$f'(x)=xf'(x)+xf(x)$, that is, $\frac{f'}f=\frac x{1-x}$.
:::

::: heading c4-06-035
+++ title
Partitions and generating functions
:::

::: exercise c4-06-036 {"answer": "10", "tol": "0", "tags": ["pure", "omath", "code"]}
+++ body
Prove that the number of partitions of $n$ as a sum of distinct numbers is equal to the number of partitions of $n$ as a sum of odd numbers.
+++ hints
$\prod_k(1+x^k)=\prod_k\frac{1-x^{2k}}{1-x^k}$; as in the proof of @thm-at-most-two.
+++ prompt
The number of partitions of $10$ into odd numbers:
:::

::: exercise c4-06-037 {"answer": "55", "tol": "0", "tags": ["pure", "new", "code"]}
+++ body
How many ordered partitions (compositions) of $n$ into odd parts are there? For example, $5=1+1+3=1+3+1=3+1+1=5=1+1+1+1+1$, which makes five compositions.
+++ hints
The generating function is $\sum_k\bigl(\frac x{1-x^2}\bigr)^k=\frac{x}{1-x-x^2}$. The answer is the Fibonacci number $F_n$ (with $F_1=F_2=1$).
+++ prompt
For $n=10$:
:::

::: heading c4-06-038
+++ title
Dirichlet generating functions
:::

::: exercise c4-06-039 {"tags": ["pure"]}
+++ body
Let $\{a_n\}_{n=1,2,\ldots}$ be a sequence. We call the function
$$f(x)=\sum_{n=1}^\infty\frac{a_n}{n^x}$$
the [Dirichlet generating function]{.gls key=dirichlet-series} of the sequence $\{a_n\}$. When the sequence $\{a_n\}$ is multiplicative, that is, when for any two coprime numbers $m$ and $n$ we have $a_{nm}=a_na_m$ (and $a_1=1$), the Dirichlet generating function can be very useful. Prove that in this case we have
$$f(x)=\prod_{p\in\mathbb{P}}\left(1+\frac{a_p}{p^x}+\frac{a_{p^2}}{p^{2x}}+\frac{a_{p^3}}{p^{3x}}+\cdots\right),$$
where $\mathbb{P}$ is the set of prime numbers.
+++ hints
Multiply out the product: take one term from each bracket, and from all but a finite number of the brackets the term $1$. The uniqueness of factorisation into primes (@thm-primes) says that each $n$ appears exactly once.
:::

::: person c4-06-040 {"image": "local:dirichlet.jpg"}
+++ name
Johann Peter Gustav Lejeune Dirichlet
+++ latin
Johann Peter Gustav Lejeune Dirichlet
+++ years
1805–1859
+++ bio
A German mathematician, and Gauss's successor at Göttingen. With these very generating functions (which today are called *Dirichlet series*) Dirichlet proved that there are infinitely many primes in every arithmetic progression $a,a+d,a+2d,\ldots$ with $\gcd(a,d)=1$; this was the beginning of analytic number theory. The *pigeonhole principle*, too, is called "Dirichlet's box principle" after him.
:::

::: exercise c4-06-041 {"tags": ["pure"]}
+++ body
Obtain the Dirichlet generating function of the constant sequence $a_n=1$, and show that
$$\sum_{n=1}^\infty\frac1{n^x}=\prod_p\frac1{1-p^{-x}}.$$
The above equality is called the *Euler product*. The function $\sum_{n=1}^\infty\frac1{n^x}$ is called the [Riemann zeta function]{.gls key=riemann-zeta} and is denoted by $\zeta(x)$.
:::

::: person c4-06-042 {"image": "local:riemann.jpg"}
+++ name
Georg Friedrich Bernhard Riemann
+++ latin
Georg Friedrich Bernhard Riemann
+++ years
1826–1866
+++ bio
A German mathematician, a pupil of Gauss and Dirichlet. In his only paper on number theory (1859) Riemann extended the function $\zeta$ to the complex numbers and showed that the distribution of the primes is bound up with its zeros. His conjecture, that all the "nontrivial" zeros of $\zeta$ lie on the line $\operatorname{Re}x=\frac12$, is still one of the most famous unsolved problems of mathematics.
:::

::: exercise c4-06-043 {"tags": ["pure"]}
+++ body
Let $\mu$ be the Möbius function. Obtain the Dirichlet generating function of the sequence $a_n=\mu(n)$, and show that
$$\sum_{n=1}^\infty\frac{\mu(n)}{n^x}=\prod_p(1-p^{-x})=\frac1{\zeta(x)}.$$
+++ hints
This is just @thm-mu-sum in the language of Dirichlet series: $\bigl(\sum\frac{\mu(n)}{n^x}\bigr)\bigl(\sum\frac1{n^x}\bigr)=\sum_n\frac{\sum_{d\mid n}\mu(d)}{n^x}=1$.
:::

::: exercise c4-06-044 {"tags": ["pure"]}
+++ body
Let $\varphi$ be Euler's function. Obtain the Dirichlet generating function of the sequence $a_n=\varphi(n)$, and show that
$$\sum_{n=1}^\infty\frac{\varphi(n)}{n^x}=\prod_p\frac{1-p^{-x}}{1-p^{1-x}}.$$
Conclude that the Dirichlet generating function of the sequence $a_n=\varphi(n)$ is $\frac{\zeta(x-1)}{\zeta(x)}$.
:::

::: exercise c4-06-045 {"tags": ["pure"]}
+++ body
Find the Dirichlet generating functions of the sequences $\{\sqrt n\}$ and $\{\ln n\}$, and express them in terms of the function $\zeta$.
+++ hints
$\zeta(x-\frac12)$ and $-\zeta'(x)$.
:::

::: exercise c4-06-046 {"tags": ["pure", "research"]}
+++ body
Let
$$f(x)=\prod_{n=1}^\infty(1-x^n)^{-\frac{\mu(n)}n}.$$
Prove that $\ln f(x)=x$, and conclude that $f(x)=e^x$.
+++ hints
$\ln f(x)=\sum_n\frac{\mu(n)}n\sum_{k\geqslant1}\frac{x^{nk}}k=\sum_N\frac{x^N}N\sum_{n\mid N}\mu(n)$, and use @thm-mu-sum.
:::

::: heading c4-06-047
+++ title
New exercises
:::

::: exercise c4-06-048 {"answer": "504", "tol": "0", "tags": ["cs", "oinf", "new", "code"]}
+++ body
How many binary strings of length $n$ are there in which no three consecutive $1$s appear? Find a recurrence relation.
+++ hints
Look at the last $0$: the string ends in $0$, $01$ or $011$ (or the whole string is one of $\varepsilon$, $1$, $11$). $a_n=a_{n-1}+a_{n-2}+a_{n-3}$ with $a_0=1$, $a_1=2$, $a_2=4$.
+++ prompt
For $n=10$:
:::

::: exercise c4-06-049 {"answer": "274", "tol": "0", "tags": ["omath", "new"]}
+++ body
A staircase has $10$ steps. At each stride Ali goes up $1$, $2$ or $3$ steps. In how many ways can he get from the bottom to the top of the staircase?
+++ hints
Consider the size of the last stride: $s_n=s_{n-1}+s_{n-2}+s_{n-3}$ with $s_0=1$.
:::

::: exercise c4-06-050 {"answer": "117074", "tol": "0", "tags": ["pure", "new", "code"]}
+++ body
Solve the recurrence relation $a_n=5a_{n-1}-6a_{n-2}$ with the conditions $a_0=1$ and $a_1=4$.
+++ hints
The characteristic equation $x^2-5x+6=0$ has the roots $2$ and $3$. The solution is $a_n=2\cdot3^n-2^n$.
+++ prompt
The value of $a_{10}$:
:::

::: exercise c4-06-051 {"answer": "365", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many strings of length $n$ with the digits $0$, $1$ and $2$ are there in which the number of $0$s is even? Obtain the answer both by a recurrence relation and by the exponential generating function.
+++ hints
If $e_n$ and $o_n$ are the numbers of strings with an even and with an odd number of zeros, then $e_n=2e_{n-1}+o_{n-1}$ and $e_n+o_n=3^n$.
---
The exponential generating function is $\cosh x\cdot e^{2x}=\frac{e^{3x}+e^x}2$; so the answer is $\frac{3^n+1}2$.
+++ prompt
For $n=6$:
:::

::: exercise c4-06-052 {"answer": "56", "tol": "0", "tags": ["pure", "new"]}
+++ body
We have drawn $n$ lines in the plane so that no two of them are parallel and no three of them pass through one point. Into how many regions is the plane divided?
+++ hints
$a_n=a_{n-1}+n$ (Section 4.4) and $a_0=1$.
+++ prompt
For $n=10$:
:::

::: exercise c4-06-053 {"answer": "132", "tol": "0", "tags": ["cs", "new", "code"]}
+++ body
A *binary search tree* with the keys $1,\ldots,n$ is a tree in which each node has at most one left child and one right child, and all the keys in the left subtree of each node are smaller than it and all the keys in its right subtree are greater than it. How many binary search trees with the keys $1,\ldots,n$ are there?
+++ hints
If the root is $k$, the left subtree has the keys $1,\ldots,k-1$ and the right subtree the keys $k+1,\ldots,n$: $b_n=\sum_{k=1}^nb_{k-1}b_{n-k}$. The answer is $C_n$.
+++ prompt
For $n=6$:
:::

::: exercise c4-06-054 {"answer": "153", "tol": "0", "tags": ["omath", "new", "code"]}
+++ body
In how many ways can a $3\times n$ rectangle be covered with $1\times2$ dominoes? (For odd $n$ the answer is zero; why?)
+++ hints
If $t_m$ is the number of tilings of a $3\times2m$ rectangle, show that $t_m=4t_{m-1}-t_{m-2}$ with $t_0=1$ and $t_1=3$.
---
One way: let $u_m$ be the number of tilings of a $3\times(2m-1)$ rectangle with one extra corner cell, and write down a system of two recurrence relations.
+++ prompt
For $n=8$:
:::

::: exercise c4-06-055 {"answer": "390630", "tol": "0", "tags": ["pure", "new"]}
+++ body
Using @thm-homog, compute the answer to the pizza example (@exm-pizza) with *six* colours and $n=8$ slices, and compare it with the number of colourings of an "open pizza" (in which slices $1$ and $8$ are not neighbours).
+++ prompt
The number of colourings of a pizza of $8$ slices with $6$ colours:
:::

::: exercise c4-06-056 {"answer": "302", "tol": "0", "tags": ["pure", "new", "code"]}
+++ body
How many permutations of $\{1,\ldots,6\}$ have exactly two ascents?
+++ hints
Build the sixth row of the triangle of Eulerian numbers with @thm-eulerian-rec.
:::

::: exercise c4-06-057 {"answer": "50521", "tol": "0", "tags": ["pure", "new", "code"]}
+++ body
Show that the number $A_r$ of increasing alternating permutations satisfies the relation $\sum_{r\geqslant0}A_r\frac{x^r}{r!}=\sec x+\tan x$, and compute $A_{10}$ from it.
+++ hints
Write @thm-alt-rec for $F(x)=\sum A_r\frac{x^r}{r!}$: $2F'(x)=F(x)^2+1$. Then check that $\sec x+\tan x$ satisfies this equation and the condition $F(0)=1$.
+++ prompt
The value of $A_{10}$:
:::

::: paragraph c4-06-058
+++ text
Perhaps the best exercise is to count everything that is countable; if, of course, you have now found in yourself the power to do it! 😉
:::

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

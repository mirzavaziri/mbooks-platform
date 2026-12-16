# Chapter 3 · To Be or Not to Be; That Is the Question

## c3-00 | 3.0 | What You Will Read in This Chapter

::: quote c3-00-000 {"image": "local:ramsey.jpg"}
+++ years
1903–1930
+++ text
Suppose a contradiction were to be found in the axioms of set theory. Do you seriously believe that a bridge would fall down?
+++ author
Frank Plumpton Ramsey
:::

::: paragraph c3-00-001
+++ text
In the last chapter we saw how the rules of sum and product can help in solving counting problems. Among these there are also problems which we may not be able to solve with these two rules alone, so that we may be forced to call in the principle of induction as well. Even so, there are still problems that are not to be solved so simply, and to face them we need to put other tools to work.
+++ voice
The problem of the married couples: why are "and" and "or" not enough this time?
:::

::: paragraph c3-00-002
+++ text
To get an idea of what a hard problem is like, you had better think a little about the [problem of the married couples]{.gls key=menage} (problème des ménages). $n$ women and their husbands enter a dining room in which a round table has been set. These $2n$ people want to sit round the table and have their dinner in such a way that women and men alternate and no woman is *sitting* next to her own husband. In how many ways can this be done?
:::

::: aside c3-00-003
+++ body
If we regard two seatings as the same when one is turned into the other by rotating the table, then for $n$ equal to $2$, $3$, $4$, $5$, $6$ and $7$ the numbers of cases are $0$, $2$, $12$, $312$, $9600$ and $416880$.
:::

::: quote c3-00-004 {"image": "local:littlewood.jpg"}
+++ years
1885–1977
+++ text
Try a hard problem. You may not solve it, but you will prove something else.
+++ author
John Edensor Littlewood
:::

::: paragraph c3-00-005
+++ text
The difficulty of the problem is that the ways people sit affect one another, and the rule of sum or the rule of product cannot simply be used to solve it. If we want to solve the problem by means of these rules, we may say that the first chair can be filled in $2n$ ways, **and** the next chair cannot go to someone of the same sex as the first person, nor to that person's spouse. So the second chair can be filled in $n-1$ ways. But what can be said about the next chair? And if we settle the number of ways of filling the third chair, what can we say about the fourth? How the earlier chairs have been filled, and whether or not the spouse of one of the people now seated is already sitting on a chair, can affect the number of ways of filling the next chair.
:::

::: paragraph c3-00-006
+++ text
So we find ourselves dealing with tasks one of which affects the other, and when we want to do **either** the first task **or** the second, we must pay attention to the cases in which both the first task **and** the second take place. In other words, when we want to compute the number of elements of the union of two sets $A$ and $B$ that are not necessarily disjoint, we must also pay attention to the number of elements that lie in $A\cap B$.
:::

::: paragraph c3-00-007
+++ text
So whether an element is or is not in the intersection of these two sets can affect the number that we are counting, and hence our question in this chapter is this: to be or not to be!
:::

::: paragraph c3-00-008
+++ text
In this edition three labs have been added to this chapter: *Inclusion and Exclusion*, in which you count divisible numbers in a Venn diagram and see the terms of the principle of inclusion and exclusion one by one; *Necklaces*, which really draws all the different necklaces; and *The Eight Questions*, which puts side by side the answers to all the questions about balls and boxes for any numbers you like.
:::

## c3-01 | 3.1 | The Principle of Inclusion and Exclusion

::: quote c3-01-000 {"image": "local:knuth.jpg"}
+++ years
1938–
+++ text
Science is what we understand well enough to explain to a computer. Art is all the rest.
+++ author
Donald Ervin Knuth
:::

::: paragraph c3-01-001
+++ text
As we have seen, what the rule of sum really says is that when $A$ and $B$ are two disjoint sets, we have $|A\cup B|=|A|+|B|$. But what can we say if these two sets have elements in common?
:::

::: paragraph c3-01-002
+++ text
For example, let $A=\{1,2,3,a,b\}$ and $B=\{a,b,\square,\circ,\diamond\}$. When we add the number of elements of $A$ to that of $B$, the elements $a$ and $b$, which occur in both sets, are counted twice. So it seems that if we subtract the number of these twice-counted elements from the sum of the sizes of the two sets, we shall arrive at what we wanted. In other words,
$$|A\cup B|=|A|+|B|-|A\cap B|.$$
:::

::: paragraph c3-01-003
+++ text
To prove this equality we can use the trick of double counting. We want to count the elements of $A\cup B$. This number is equal to $|A\cup B|$. But let us see what happens on the right-hand side of the equality. If $x$ is an element of $A$ that is not in $B$, then on the right-hand side this $x$ is counted once in $|A|$, but it is not counted in $|B|$ or in $|A\cap B|$. Similarly, if $x$ is an element of $B$ that is not in $A$, then on the right-hand side this $x$ is counted once in $|B|$, but it is not counted in $|A|$ or in $|A\cap B|$. Moreover, any $x$ that is both in $A$ and in $B$ is counted on the right-hand side once in $|A|$ and once in $|B|$, and one of these countings is taken away in $-|A\cap B|$; hence it is counted $1+1-1=1$ time.
:::

::: paragraph c3-01-004
+++ text
If we work with three sets, we have
$$\begin{aligned}|A\cup B\cup C|&=|A\cup(B\cup C)|=|A|+|B\cup C|-|A\cap(B\cup C)|\\
&=|A|+|B|+|C|-|B\cap C|-|(A\cap B)\cup(A\cap C)|\\
&=|A|+|B|+|C|-|B\cap C|-\bigl(|A\cap B|+|A\cap C|-|A\cap B\cap C|\bigr)\\
&=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|.\end{aligned}$$
:::

::: figure c3-01-005 {"label": "venn", "image": "local:venn"}
+++ caption
Three sets and seven regions. The number in each region tells how many times an element of that region is counted in each row of the right-hand side of the identity: the first row ($|A|+|B|+|C|$), the second row (the intersections of two sets) and the third row ($|A\cap B\cap C|$). The result is $1$ for every region.
+++ alt
Venn diagram of three sets with the count of each region
:::

::: aside c3-01-006
+++ body
*When your professor leaves something to you as an exercise, you may be sure that to solve it you will have to apply* $3$ *of the principles of counting, use strong induction* $2$ *times with a lengthy argument, and that there will still be* $6$ *other special cases left which you must examine directly!* 😅
:::

::: paragraph c3-01-007
+++ text
This equality, too, can be obtained by double counting. We can continue this process and give an identity in which $n$ sets appear. Its proof by induction is not very hard, but there is a simpler way too. In fact, to count the elements of a union of sets, we *include* the number of elements of every single set in our count, we *exclude* the numbers of elements of the intersections of two sets, we take the triple ones in, we leave the quadruple ones out, and so we go on.
:::

::: theorem c3-01-008 {"label": "pie"}
+++ title
The [principle of inclusion and exclusion]{.gls key=inclusion-exclusion}
+++ body
Let $A_1$, $\ldots$, $A_n$ be finite sets. Then
$$\Bigl|\bigcup_{i=1}^nA_i\Bigr|=\sum_{k=1}^n(-1)^{k+1}\sum_{1\leqslant i_1<\cdots<i_k\leqslant n}|A_{i_1}\cap\cdots\cap A_{i_k}|.$$
+++ voice
The principle of inclusion and exclusion: count everyone, take away the surplus, give back the shortfall
:::

::: proof c3-01-009 {"of": "thm-pie"}
+++ body
We want to count the elements of $\bigcup_{i=1}^nA_i$. This number is equal to the expression written on the left-hand side of the equality. But let us see what happens on the right-hand side.

Let $x$ be an element that occurs in exactly $r\geqslant1$ of the sets $A_1$, $\ldots$, $A_n$. We call these sets $A_{j_1}$, $\ldots$, $A_{j_r}$. So on the right-hand side of the equality this $x$ is counted only when $k\leqslant r$, because in intersections of more than $r$ sets this $x$ cannot appear. And when $k\leqslant r$, this $x$ is counted in $|A_{i_1}\cap\cdots\cap A_{i_k}|$ when $i_1<\cdots<i_k$ have been chosen from among the numbers $j_1$ to $j_r$. Hence we must choose $k$ numbers from among these $r$ numbers. Note that the order of the chosen numbers does not matter, because however they are chosen, they must be put in order from the smallest to the largest in the form $i_1<\cdots<i_k$. So this $x$ appears in $\binom rk$ of the terms of the form $|A_{i_1}\cap\cdots\cap A_{i_k}|$.

Therefore we can say that the number of times $x$ is counted on the right-hand side of the equality is $\sum_{k=1}^r(-1)^{k+1}\binom rk$. But using the binomial expansion (@thm-binomial) we have
$$\sum_{k=1}^r(-1)^{k+1}\binom rk=-\sum_{k=0}^r\binom rk(-1)^k1^{r-k}+1=-(-1+1)^r+1=1.$$
Hence every $x$ that is counted once on the left is also counted once on the right, and so the claim holds.
:::

::: aside c3-01-010
+++ body
If we have a proof of this result, why have we called it a "principle"? (Short answer: out of respect for tradition! Most books call this result the *principle* of inclusion and exclusion, although it is a theorem, and one that is proved.)
:::

::: example c3-01-011 {"label": "pie4"}
+++ body
For the sets
$$A_1=\{1,2,3,4\},\quad A_2=\{1,4,5,6,7,8\},\quad A_3=\{1,2,7,9\},\quad A_4=\{8,10,11\},$$
verify the principle of inclusion and exclusion.
+++ sol
We have
$$\begin{aligned}&A_1\cap A_2=\{1,4\},\ A_1\cap A_3=\{1,2\},\ A_1\cap A_4=\varnothing,\ A_2\cap A_3=\{1,7\},\ A_2\cap A_4=\{8\},\ A_3\cap A_4=\varnothing,\\
&A_1\cap A_2\cap A_3=\{1\},\ A_1\cap A_2\cap A_4=A_1\cap A_3\cap A_4=A_2\cap A_3\cap A_4=\varnothing,\qquad A_1\cap A_2\cap A_3\cap A_4=\varnothing.\end{aligned}$$
And we see that
$$(4+6+4+3)-(2+2+0+2+1+0)+(1+0+0+0)-0=17-7+1-0=11$$
is equal to the number of elements of the union of these four sets, that is, of $\{1,2,\ldots,11\}$.
:::

::: aside c3-01-012
+++ body
Try to prove the principle of inclusion and exclusion by induction.
:::

::: paragraph c3-01-013
+++ text
As can be seen in the above example, there is no need for the intersections of $k$ of the given sets all to have the same number of elements. For instance, the intersection of the first two sets may have $2$ elements and the intersection of two other sets $1$.
:::

::: paragraph c3-01-014
+++ text
On the other hand, as an exceptional case it may happen that *every* $k$ of the $n$ given sets have an intersection with the same number of elements. For example, all the intersections of two of the sets might have $4$ elements, and all the intersections of three of them $2$ elements. When this happens, the principle of inclusion and exclusion takes a simpler form.
:::

::: theorem c3-01-015 {"label": "pie-sym"}
+++ title
The principle of inclusion and exclusion; a special case
+++ body
Let $A_1$, $\ldots$, $A_n$ be finite sets such that, for every $k$ with $1\leqslant k\leqslant n$, the value of $|A_{i_1}\cap\cdots\cap A_{i_k}|$ is independent of the choice of $i_1<\cdots<i_k$ and depends only on $k$. If we call this value $\alpha_k$, then
$$\Bigl|\bigcup_{i=1}^nA_i\Bigr|=\sum_{k=1}^n(-1)^{k+1}\binom nk\alpha_k.$$
:::

::: proof c3-01-016 {"of": "thm-pie-sym"}
+++ body
In the equality given in the principle of inclusion and exclusion, we must put $\alpha_k$ in place of $|A_{i_1}\cap\cdots\cap A_{i_k}|$. But how many times does this term appear in that sum? The number of terms that we must replace by $\alpha_k$ is equal to the number of ways in which $k$ indices can be chosen from among the $n$ indices $1$ to $n$. We note that the order does not matter in this choice, since however we choose the indices, we must write them in order from the smallest to the largest. The number of such choices is $\binom nk$. Hence we have $\alpha_k$ taken $\binom nk$ times, where $k$ runs from $1$ to $n$.
:::

::: aside c3-01-017
+++ body
Use the principle of inclusion and exclusion to find the number of primes less than $1000$.
+++ more_label
Hint and answer
+++ more
A number between $2$ and $1000$ is composite only when it is divisible by one of the primes $2,3,5,\ldots,31$ (the primes less than $\sqrt{1000}$) and is not that prime itself. If $A_p$ is the set of multiples of $p$ in $\{1,\ldots,1000\}$, then $|A_{p_1}\cap\cdots\cap A_{p_k}|=\lfloor1000/(p_1\cdots p_k)\rfloor$. With $11$ primes and $2^{11}=2048$ terms (most of them zero!) you will arrive at the number $168$. This method is called the *sieve of Legendre*; the program of the next section carries it out.
:::

::: paragraph c3-01-018
+++ text
If you read these two forms of the principle of inclusion and exclusion once more, you will see that they really are simple results. The only thing that makes it look hard is the complicated expression we gave for the union of $n$ sets; otherwise the principle itself has a simple wording: to count the ways of doing the first task **or** the second, it is enough to *include* everything in your count once, and then to *exclude* whatever you have counted too often. All the same, until you have seen various examples of the use of this principle, you cannot get a proper feel for it. The following program tests the principle on any sets you like.
:::

::: code c3-01-019 {"lang": "python", "runnable": true}
+++ code
from itertools import combinations
import random

def pie(sets):                        # the right-hand side of the principle of inclusion and exclusion
    total = 0
    for k in range(1, len(sets) + 1):
        for group in combinations(sets, k):
            total += (-1) ** (k + 1) * len(set.intersection(*group))
    return total

A = [{1, 2, 3, 4}, {1, 4, 5, 6, 7, 8}, {1, 2, 7, 9}, {8, 10, 11}]
print(len(set.union(*A)), pie(A))

random.seed(1)                        # a test on 1000 random families
ok = all(len(set.union(*S)) == pie(S)
         for S in ([set(random.sample(range(30), random.randint(0, 12))) for _ in range(5)] for _ in range(1000)))
print("PIE holds on 1000 random families:", ok)
:::

::: lab c3-01-020
+++ title
Inclusion and Exclusion
+++ body
Choose the number $N$ and three numbers $a$, $b$ and $c$. The lab counts, in a Venn diagram, the numbers from $1$ to $N$ that are divisible by $a$, $b$ or $c$, and puts the terms of the principle of inclusion and exclusion side by side, one by one. With $a=2$, $b=3$ and $c=5$, the number of numbers coprime to $30$ appears.
:::

## c3-02 | 3.2 | No Head Is Left Without a Hat

::: paragraph c3-02-000
+++ text
As a first example of the use of the principle of inclusion and exclusion, we take up once again the problem of finding the number of derangements, and this time we find an explicit answer to it. You will remember that in the last chapter (@thm-derangement) we found an inductive answer to this problem, which gave each new value of $D_n$ by means of the previous ones.
:::

::: aside c3-02-001
+++ body
The problem of determining the number of derangements was first posed in 1708 by Pierre Rémond de Montmort, and it was solved in 1713 by him and, at about the same time, by Nicolaus Bernoulli.
:::

::: theorem c3-02-002 {"label": "derange-explicit"}
+++ body
Let $D_n$ be the number of derangements of $n$ letters. Then
$$D_n=\sum_{k=0}^n(-1)^k\cdot\frac{n!}{k!}.$$
+++ voice
Derangements, this time by inclusion and exclusion
:::

::: proof c3-02-003 {"of": "thm-derange-explicit"}
+++ body
Instead of counting the derangements, we count the permutations that are not derangements and subtract their number from the number of all permutations, which is $n!$.

Suppose that we have $n$ people numbered from $1$ to $n$, and $n$ chairs that have been numbered from $1$ to $n$. We want to count the permutations of these people in which at least one person is sitting in their own place. To this end, let $A_i$ be the set of all the permutations in which person number $i$ is sitting in their own place, that is, on chair number $i$. Clearly $\bigcup_{i=1}^nA_i$ is the set of all the permutations that are not derangements.

To count the elements of $\bigcup_{i=1}^nA_i$ we use the principle of inclusion and exclusion. So we must find the number of elements of $A_{i_1}\cap\cdots\cap A_{i_k}$ for an arbitrary choice of $1\leqslant i_1<\cdots<i_k\leqslant n$.

If a permutation belongs to $A_{i_1}\cap\cdots\cap A_{i_k}$, this means that each of the people with numbers $i_1$, $\ldots$, $i_k$ is sitting in their own place. (Note carefully that we know nothing about where the other people have been placed, and there is no condition that these people must *not* be sitting in their own places. In fact the whole value of using the principle of inclusion and exclusion lies in this very subtle point.) As a result, these $k$ people sit on their own chairs in one way (since they have no right to choose) **and** the rest of the people, whose number is $n-k$, will sit as they please on the $n-k$ other chairs (in $(n-k)!$ ways). Hence $|A_{i_1}\cap\cdots\cap A_{i_k}|=(n-k)!$.

We see that this number is independent of the choice of $i_1,\ldots,i_k$ and depends only on $k$ (and on $n$, which has a fixed value). So, putting $\alpha_k=(n-k)!$, we can use the special case of the principle of inclusion and exclusion (@thm-pie-sym):
$$\Bigl|\bigcup_{i=1}^nA_i\Bigr|=\sum_{k=1}^n(-1)^{k+1}\binom nk(n-k)!=\sum_{k=1}^n(-1)^{k+1}\frac{n!}{k!(n-k)!}(n-k)!=\sum_{k=1}^n\frac{(-1)^{k+1}n!}{k!}.$$
Therefore
$$D_n=n!-\Bigl|\bigcup_{i=1}^nA_i\Bigr|=n!+\sum_{k=1}^n\frac{(-1)^kn!}{k!}=\sum_{k=0}^n(-1)^k\cdot\frac{n!}{k!}.$$
:::

::: aside c3-02-004
+++ body
Once again we ask this question: in a horse race the prize is to go to the horse that reaches the finishing line last of all. What can we do to get the race run?
+++ more_label
Answer
+++ more
It is enough to take a derangement of the horses and riders. Then, since rider number $i$ is riding horse $j$ with $i\neq j$, he tries to bring that horse to the finishing line at full speed, so that his own horse will come last!
:::

::: paragraph c3-02-005
+++ text
This shows that $\frac{D_n}{n!}=\sum_{k=0}^n\frac{(-1)^k}{k!}$. So when $n$ tends to infinity, the value of $\frac{D_n}{n!}$ will tend to $\sum_{k=0}^\infty\frac{(-1)^k}{k!}$. It is a well-known result that this last value is equal to $\frac1e$, and hence one can say that for sufficiently large $n$ the probability that a permutation is a derangement is approximately $\frac1e\approx0.3679$. (The convergence is very fast: the error of this approximation is less than $\frac1{(n+1)!}$, and for this very reason $D_n$ is the integer nearest to $n!/e$.)
:::

::: aside c3-02-006
+++ body
We have $n$ people with the numbers $1$ to $n$, and also $n$ hats with the numbers $1$ to $n$. How probable is it that nobody puts their own hat on their head? Don't worry! For $n\geqslant2$ no head is left without a hat. 🎩
:::

::: paragraph c3-02-007
+++ text
Let $X=\{1,2,\ldots,m\}$ and $Y=\{1,2,\ldots,n\}$. It is easily seen that the number of functions $f:X\to Y$ is $n^m$, because to define a function from $X$ to $Y$ we must define $f(1)$ **and** $f(2)$ **and** $\ldots$ **and** $f(m)$. But the number of choices for defining $f(i)$ is $n$, because we can choose any one of the elements of $Y$ as $f(i)$. So, by the rule of product, the number of such functions is $n\times n\times\cdots\times n$, where $n$ is written $m$ times.
:::

::: paragraph c3-02-008
+++ text
In view of these remarks, it is reasonable to denote the set of all functions $f:X\to Y$ by the symbol $Y^X$. In fact, just as the equality $|X\times Y|=|X|\,|Y|$ holds by the rule of product, with this notation of ours the equality $|Y^X|=|Y|^{|X|}$ will hold as well. We accept this definition even when $X$ and $Y$ are not finite.
:::

::: definition c3-02-009 {"label": "power"}
+++ body
Let $X$ and $Y$ be two sets. The set of all functions $f:X\to Y$ is called $Y$ *to the power* $X$ and is denoted by $Y^X$.
:::

::: paragraph c3-02-010
+++ text
As we have just seen (and in a certain sense this result is true for infinite sets too, but that is outside our discussion):
:::

::: theorem c3-02-011 {"label": "functions"}
+++ body
If $X$ and $Y$ are finite, then $|Y^X|=|Y|^{|X|}$.
:::

::: paragraph c3-02-012
+++ text
Now that the number of functions from one set to another has been settled, the question arises how many *one-to-one* functions and how many *onto* functions there are. Fortunately, one of these two is easily computed.
:::

::: theorem c3-02-013 {"label": "injections"}
+++ body
The number of one-to-one functions from the set $X=\{1,2,\ldots,m\}$ to the set $Y=\{1,2,\ldots,n\}$ is $P(n,m)$.
:::

::: proof c3-02-014 {"of": "thm-injections"}
+++ body
Let $f:X\to Y$ be a one-to-one function. Then $(f(1),\ldots,f(m))$ is an ordered $m$-tuple of elements of $Y$, and these $m$ elements are distinct. So defining a one-to-one function from $X$ to $Y$ amounts to specifying an ordered team of $m$ people from among the elements of $Y$. As we saw in the last chapter, the number of such teams is $P(n,m)$. (We note that if $n<m$, then this number is $0$.)
:::

::: paragraph c3-02-015
+++ text
But finding the number of onto functions is a little harder.
:::

::: aside c3-02-016
+++ body
Still, if $n=m$, then being one-to-one and being onto are equivalent. Why?
:::

::: theorem c3-02-017 {"label": "surjections"}
+++ title
[Onto functions]{.gls key=surjection}
+++ body
The number of onto functions from $X=\{1,2,\ldots,m\}$ to $Y=\{1,2,\ldots,n\}$ is
$$\sum_{k=0}^n(-1)^k\binom nk(n-k)^m.$$
:::

::: proof c3-02-018 {"of": "thm-surjections"}
+++ body
Instead, we count the functions that are not onto and subtract their number from the number of all functions, which is $n^m$.

Let $A_i$ be the set of all the functions from $X$ to $Y$ that do not have $i$ in their range. In other words, let $A_i=(Y\setminus\{i\})^X$. So $\bigcup_{i=1}^nA_i$ is the set of all the functions that are not onto.

If a function $f$ belongs to $A_{i_1}\cap\cdots\cap A_{i_k}$, this means that $i_1,\ldots,i_k$ do not occur in the range of $f$, and hence $A_{i_1}\cap\cdots\cap A_{i_k}=(Y\setminus\{i_1,\ldots,i_k\})^X$. But by @thm-functions this number is $(n-k)^m$, which is independent of the choice of $i_1,\ldots,i_k$. So, putting $\alpha_k=(n-k)^m$, we use the special case of the principle of inclusion and exclusion:
$$\text{number of onto functions}=n^m-\sum_{k=1}^n(-1)^{k+1}\binom nk(n-k)^m=\sum_{k=0}^n(-1)^k\binom nk(n-k)^m.$$
:::

::: aside c3-02-019
+++ body
How many functions are there with exactly one element of $Y$ missing from their range? And with exactly $k$ elements missing?
:::

::: corollary c3-02-020 {"label": "surj-nn"}
+++ body
Let $n$ be a natural number. Then
$$\sum_{k=0}^n(-1)^k\binom nk(n-k)^n=n!.$$
:::

::: proof c3-02-021 {"of": "cor-surj-nn"}
+++ body
Let $X=Y=\{1,2,\ldots,n\}$. Then a function $f:X\to Y$ is one-to-one if and only if it is onto. So the number of onto functions is equal to the number of one-to-one functions, that is, $P(n,n)=n!$.
:::

::: corollary c3-02-022 {"label": "surj-zero"}
+++ body
Let $n$ and $m$ be natural numbers with $m<n$. Then
$$\sum_{k=0}^n(-1)^k\binom nk(n-k)^m=0.$$
:::

::: proof c3-02-023 {"of": "cor-surj-zero"}
+++ body
Let $X=\{1,2,\ldots,m\}$ and $Y=\{1,2,\ldots,n\}$. Then there is no onto function from $X$ to $Y$ at all, and hence the number of onto functions is zero.
:::

::: aside c3-02-024
+++ body
Prove the same result by induction on $n$. (Which proof do you find more natural?)
:::

::: paragraph c3-02-025
+++ text
If we use the trick of double counting, and compute the number of elements of a set both directly and by the principle of inclusion and exclusion, interesting identities come out.
:::

::: theorem c3-02-026 {"label": "ieiden"}
+++ body
Let $n$, $m$ and $r$ be natural numbers. Then
$$\sum_{k=0}^n(-1)^k\binom nk\binom{m+n-k}{r-k}=\binom mr.$$
(In particular, if $m<r$, then this sum will be zero.)
:::

::: proof c3-02-027 {"of": "thm-ieiden"}
+++ body
Suppose that we have $n$ boys and $m$ girls, and we want to choose a subset of $r$ people from among the girls. Trivially, this can be done in $\binom mr$ ways.

On the other hand, we can find this number by means of the principle of inclusion and exclusion. Instead, we find the number of cases in which there is at least one boy in the chosen subset of $r$ people (out of all the $m+n$ people) and subtract it from the total number, which is $\binom{m+n}r$.

Let $A_i$ be the set of all the subsets of the people with $r$ elements in which the $i$th boy occurs. If a subset $E$ belongs to $A_{i_1}\cap\cdots\cap A_{i_k}$, this means that the boys $i_1,\ldots,i_k$ are in $E$. So we must choose the remaining elements of $E$, whose number is $r-k$, from among the remaining people, whose number is $m+n-k$, and since the order does not matter, this number is $\binom{m+n-k}{r-k}$. This number depends only on $k$, and hence, putting $\alpha_k=\binom{m+n-k}{r-k}$, we have
$$\binom mr=\binom{m+n}r-\sum_{k=1}^n(-1)^{k+1}\binom nk\binom{m+n-k}{r-k}=\sum_{k=0}^n(-1)^k\binom nk\binom{m+n-k}{r-k}.$$
:::

::: aside c3-02-028
+++ body
What happens if we want to choose a subset of $r$ people from among the girls and a subset of $s$ people from among the boys? State and prove the identity that you will obtain.
:::

::: paragraph c3-02-029
+++ text
The following program tests the main results of this section up to this point by really building the permutations, the functions and the subsets.
:::

::: code c3-02-030 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations, product, combinations
from math import comb, factorial

n = 6                                        # change n
D = sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))
print("derangements", D, sum((-1)**k * factorial(n) // factorial(k) for k in range(n + 1)))

m, n = 6, 3                                  # functions from m elements to n elements
onto = sum(len(set(f)) == n for f in product(range(n), repeat=m))
print("onto", onto, sum((-1)**k * comb(n, k) * (n - k)**m for k in range(n + 1)))

n, m, r = 3, 4, 3                            # n boys, m girls, a team of r people
girls_only = sum(all(x >= n for x in c) for c in combinations(range(n + m), r))
print("girls only", girls_only, sum((-1)**k * comb(n, k) * comb(m + n - k, r - k) for k in range(n + 1)))
:::

::: paragraph c3-02-031
+++ text
Now we can turn to the solution of the problem of the married couples. Before that, it would not be a bad idea to solve a few simple problems.
:::

::: example c3-02-032 {"label": "alt-line"}
+++ body
$n$ boys and $n$ girls want to stand in a queue in such a way that boys and girls alternate. In how many ways can this be done?
+++ sol
First we put the $n$ boys in a queue (in $n!$ ways) **and** then we put the $n$ girls in a queue (in $n!$ ways). Now we slip these two queues into each other, taking one from each in turn. **Either** the queue begins with a boy (in $n!\times n!$ ways) **or** it begins with a girl (in $n!\times n!$ ways). So the answer to the problem is $(n!)^2+(n!)^2=2(n!)^2$.
:::

::: example c3-02-033 {"label": "circle"}
+++ body
In how many ways can $n$ people be placed round a circle? (We regard two seatings as the same when one is turned into the other by a rotation.)
+++ sol
Let us first examine the problem for $n=4$. With the four people $1$, $2$, $3$ and $4$ we can make $24$ queues. If we turn the queue $1234$ into a circle, the cycle $(1~2~3~4)$ arises. But we have
$$(1~2~3~4)=(2~3~4~1)=(3~4~1~2)=(4~1~2~3),$$
that is, there are four different queues that turn into one and the same circle. In the same way, the other queues too make one circle for every four of them, and hence we have $24/4=6$ different circles:
$$(1~2~3~4),\ (1~2~4~3),\ (1~3~2~4),\ (1~3~4~2),\ (1~4~2~3),\ (1~4~3~2).$$
In general we can say that if we have $n$ people, then $n$ different queues turn into one circle, and hence the number of queues is $n$ times the number of circles. As a result, the number of circles will be $\frac{n!}n=(n-1)!$. (Another way: it makes no difference where we seat person $1$; the others sit on the chairs that follow in $(n-1)!$ ways.)
:::

::: aside c3-02-034
+++ body
If these girls and boys are married to one another in pairs, and each husband and wife are to be next to each other, how many cases are there?
:::

::: example c3-02-035 {"label": "alt-circle"}
+++ body
In how many ways can $n$ boys and $n$ girls be placed round a circle in such a way that boys and girls alternate?
+++ sol
As we have seen, the number of queues is $2(n!)^2$. But $2n$ different queues form the same circle. So the number of circles is $\frac{2(n!)^2}{2n}=n!\,(n-1)!$.
:::

::: theorem c3-02-036 {"label": "menage"}
+++ title
The [problem of the married couples]{.gls key=menage}
+++ body
The number of ways in which $n\geqslant2$ married couples can be placed on $2n$ chairs round a circular table so that women and men alternate but no woman is sitting next to her own husband (two seatings that are turned into each other by rotating the table being regarded as the same) is
$$2\cdot n!\sum_{k=0}^n(-1)^k\frac{(n-k)!}{2n-k}\binom{2n-k}k.$$
+++ voice
Adam and Eve at the table: solving the problem of the couples
:::

::: quote c3-02-037 {"image": "local:fontenelle.jpg"}
+++ years
1657–1757
+++ text
Leibniz never married; he had considered it at the age of fifty; but the person he had in mind asked for time to reflect. This gave Leibniz time to reflect, too, and so he never married.
+++ author
Bernard le Bouyer de Fontenelle
:::

::: proof c3-02-038 {"of": "thm-menage"}
+++ body
We count the cases in which women and men alternate and at least one woman is sitting next to her own husband, and then we subtract this number from the total number, which by @exm-alt-circle is $n!(n-1)!$.

Let $A_i$ be the set of all the cases in which the people are sitting round the table alternately and the $i$th husband and wife are next to each other. To compute the number of elements of $\bigcup_{i=1}^nA_i$ we use the principle of inclusion and exclusion. For this purpose we must compute the number of elements of $A_{i_1}\cap\cdots\cap A_{i_k}$ for any $k$ with $1\leqslant k\leqslant n$.

Suppose that the $i_1$th wife and husband are *Eve* and *Adam*. Since we regard seatings as the same up to rotation, we put Adam and Eve next to each other in any place we like. This can be done in $2$ ways (going clockwise, first Adam sits and then Eve, **or** first Eve and then Adam). Now there remain the $k-1$ couples $i_2$, $\ldots$, $i_k$, and $n-k$ other men and $n-k$ other women.

We put the $n-k$ men in a queue (in $(n-k)!$ ways) **and** we put the $n-k$ women in a queue too (in $(n-k)!$ ways) **and** we seat these two queues alternately round the table after Adam and Eve (clockwise; if Adam was sitting first and then Eve, we must first place a man and then a woman). Now Adam and Eve and $n-k$ men and $n-k$ women have been placed round the table, and there remain $k-1$ other couples, and the two members of each of these couples must sit next to each other. So we can count each of the couples $i_2$, $\ldots$, $i_k$ as one block, which must be placed in one of the gaps between the people who are seated; once the place of a block is known, the order of the woman and the man in it is determined automatically (so that the alternation is preserved).

Since Adam and Eve too count as one block, and no gap must come between them, we can say that $2(n-k)+1$ "people" are sitting round the table, and the blocks sit only in the $2(n-k)+1$ gaps after them (until we reach Adam again). We think of these $2(n-k)+1$ people as identical balls, after which $k-1$ walls (belonging to the $k-1$ other couples) are to be placed (for the moment we suppose that the $k-1$ couples are identical and play the part of identical walls). The walls may stand next to one another, and all of them must come after Eve and before the return to Adam. So we have $(2(n-k)+1)+(k-1)-1=2n-k-1$ positions in all, from among which we want to choose $k-1$ positions for the walls. This can be done in $\binom{2n-k-1}{k-1}$ ways.

But we had supposed that the $k-1$ other couples were identical, whereas they are not. So, since the $k-1$ couples are different, we must multiply the number obtained by $(k-1)!$. In short,
$$\alpha_k=|A_{i_1}\cap\cdots\cap A_{i_k}|=2\cdot(n-k)!^2\cdot\binom{2n-k-1}{k-1}(k-1)!=2\cdot(n-k)!^2\cdot\frac{(2n-k-1)!}{(2n-2k)!},$$
which is independent of the choice of $i_1,\ldots,i_k$. By the special case of the principle of inclusion and exclusion we have
$$\Bigl|\bigcup_{i=1}^nA_i\Bigr|=\sum_{k=1}^n(-1)^{k+1}\binom nk\alpha_k=2\cdot n!\sum_{k=1}^n(-1)^{k+1}\frac{(n-k)!}{k!}\cdot\frac{(2n-k-1)!}{(2n-2k)!}.$$
Therefore the number of cases we want is
$$n!(n-1)!+2\cdot n!\sum_{k=1}^n(-1)^k\frac{(n-k)!}{k!}\cdot\frac{(2n-k-1)!}{(2n-2k)!}=2\cdot n!\sum_{k=0}^n(-1)^k\frac{(n-k)!}{2n-k}\binom{2n-k}k,$$
where in the last equality we have used $\frac{(2n-k-1)!}{k!\,(2n-2k)!}=\frac1{2n-k}\binom{2n-k}k$ and, for $k=0$, $2\cdot n!\cdot\frac{n!}{2n}=n!(n-1)!$.
:::

::: figure c3-02-039 {"label": "menage", "image": "local:menage"}
+++ caption
One of the two possible seatings for $n=3$ couples ($A$ and $a$ are husband and wife, and so are $B,b$ and $C,c$). No woman is next to her own husband; the other seating is the mirror image of this one.
+++ alt
A round table with six chairs and three couples
:::

::: aside c3-02-040
+++ body
In the problem of the married couples, if the chairs are numbered (that is, if we regard seatings that are turned into each other by rotating the table as different), the answer becomes $2n$ times as large; for example, for $5$ couples there are $3120$ cases.
:::

::: history c3-02-041
+++ body
This problem was posed in 1891 by Édouard Lucas (the same man who made the Tower of Hanoi; Section 1.2). Peter Guthrie Tait had earlier asked a version of it in connection with knots, and in 1934 Jacques Touchard gave the explicit formula that we saw above.
:::

::: aside c3-02-042
+++ body
How many permutations of the numbers $1$ to $n$ do we have in which $1$ is not in the first or the second place, $2$ is not in the second or the third place, $\ldots$ and $n$ is not in the $n$th or the first place? (This is just the problem of the couples, after we have seated the women!)
:::

::: code c3-02-043 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations
from math import comb, factorial
from fractions import Fraction

def menage_brute(n):
    # man 0 on chair 0 (rotations are the same); men on the even chairs, women on the odd chairs
    count = 0
    for rest in permutations(range(1, n)):
        men = (0,) + rest
        for women in permutations(range(n)):      # women[i] sits between men[i] and men[i+1]
            if all(women[i] not in (men[i], men[(i + 1) % n]) for i in range(n)):
                count += 1
    return count

def menage(n):
    return 2 * factorial(n) * sum(Fraction((-1)**k * factorial(n - k), 2*n - k) * comb(2*n - k, k) for k in range(n + 1))

for n in range(2, 7):
    print(n, menage_brute(n), menage(n))
:::

::: paragraph c3-02-044
+++ text
In all the examples we have seen so far, we used the special case of the principle of inclusion and exclusion. In other words, the good thing that happened in the above results was that the value of $|A_{i_1}\cap\cdots\cap A_{i_k}|$ always turned out to be independent of the choice of $i_1,\ldots,i_k$ and to depend only on $k$ (and possibly on some constants). Now we want to examine an example in which nothing of the kind happens. Before that we must solve a few simple problems.
:::

::: example c3-02-045 {"label": "multiples"}
+++ body
Let $m$ and $r$ be natural numbers. How many multiples of $r$ are there that are less than or equal to $m$?
+++ sol
If $\ell r$ is the largest multiple of $r$ that is less than or equal to $m$, then $m<(\ell+1)r$. So $\ell r\leqslant m<(\ell+1)r$, and hence $\ell\leqslant\frac mr<\ell+1$. As a result, $\ell$ is the largest integer less than or equal to $\frac mr$, and hence the number of multiples of $r$ that are less than or equal to $m$ is $\lfloor\frac mr\rfloor$.

(The largest integer less than or equal to $x$ is denoted by $\lfloor x\rfloor$ and is called the *integer part* or the *floor* of $x$. Similarly, the smallest integer greater than or equal to $x$ is denoted by $\lceil x\rceil$ and is called the *ceiling* of $x$.)
:::

::: aside c3-02-046
+++ body
How many multiples of $r$ are there between $n$ and $m$?
+++ more_label
Answer
+++ more
$\lfloor\frac mr\rfloor-\lfloor\frac{n-1}r\rfloor$ (if we count $n$ and $m$ themselves as part of the interval).
:::

::: example c3-02-047 {"label": "elementary"}
+++ body
Let $b_1$, $\ldots$, $b_n$ be any numbers. Prove that
$$(x+b_1)(x+b_2)\cdots(x+b_n)=x^n+B_1x^{n-1}+B_2x^{n-2}+\cdots+B_{n-1}x+B_n,$$
where $B_k$ is the sum of all the products of $k$ members, with different indices, of the family $\{b_1,b_2,\ldots,b_n\}$. Deduce that if $c_1$, $\ldots$, $c_n$ are any numbers and $C_k$ is the sum of all the products of $k$ of the $c_i$ in the same sense, then
$$\sum_{k=0}^n(-1)^kC_k=(1-c_1)(1-c_2)\cdots(1-c_n),$$
where $C_0=1$ (the empty product).
+++ sol
To multiply the $n$ brackets $(x+b_1)$, $\ldots$, $(x+b_n)$ we must take one term from each bracket. If we choose the term $x$ from $n-k$ of the brackets, so that the expression $x^{n-k}$ results, then we must choose the constant terms from the $k$ other brackets. So the coefficient of $x^{n-k}$ (that is, $B_k$) is obtained by multiplying together the constant terms of $k$ different brackets and adding up these products. Now if we put $-c_i$ in place of $b_i$, the coefficient of $x^{n-k}$ becomes $(-1)^kC_k$, and finally, if we put $x$ equal to $1$, the last claim follows.
:::

::: aside c3-02-048
+++ body
If $b_i=i$, then what is $B_k$ equal to? (You will see the answer in Section 3.5: the Stirling numbers of the first kind!)
:::

::: paragraph c3-02-049
+++ text
The result that we want to prove by means of the principle of inclusion and exclusion is about a well-known *arithmetic function*. Allow us first to see what an arithmetic function is and to get to know a few examples.
:::

::: definition c3-02-050 {"label": "arith"}
+++ body
We call any function $f:\mathbb{N}\to\mathbb{Z}$ an *arithmetic function*. The arithmetic function $f$ is called [multiplicative]{.gls key=multiplicative} if $f(nm)=f(n)f(m)$ for any two coprime numbers $n$ and $m$. We call this function *completely multiplicative* if $f(nm)=f(n)f(m)$ holds for all natural numbers $n$ and $m$.
:::

::: paragraph c3-02-051
+++ text
Among the well-known arithmetic functions we may name $\tau$, $\sigma$, $\sigma_k$, $\varphi$ and $\mu$, which we define below.
:::

::: definition c3-02-052 {"label": "functions-list"}
+++ body
Let $m$ be a natural number. We denote the number of divisors of $m$ by $\tau(m)$, the sum of its divisors by $\sigma(m)$ and the sum of the $k$th powers of its divisors by $\sigma_k(m)$. We also define $\varphi(m)$ to be the number of natural numbers less than or equal to $m$ that are coprime to $m$, and we call this function [Euler's function]{.gls key=euler-phi} $\varphi$. The [Möbius function]{.gls key=mobius} is defined by
$$\mu(m)=\begin{cases}1 & m=1,\\ 0 & \text{if } m \text{ is divisible by the square of a prime},\\ (-1)^r & \text{if } m=p_1\cdots p_r \text{ where the } p_i\text{ are distinct primes.}\end{cases}$$
:::

::: aside c3-02-053
+++ body
Euler's famous theorem states that if $a$ and $m$ are coprime, then $a^{\varphi(m)}\equiv1\pmod m$.
:::

::: paragraph c3-02-054
+++ text
What we intend to present is the proof of a formula for $\varphi(m)$ with the help of the principle of inclusion and exclusion.
:::

::: theorem c3-02-055 {"label": "phi"}
+++ body
Let $m=p_1^{t_1}\cdots p_n^{t_n}$ be the factorisation of $m$ into distinct primes. Then
$$\varphi(m)=m\Bigl(1-\frac1{p_1}\Bigr)\cdots\Bigl(1-\frac1{p_n}\Bigr).$$
:::

::: quote c3-02-056 {"image": "local:euler.jpg"}
+++ years
1707–1783
+++ text
Mathematicians have tried in vain to this day to discover some order in the sequence of prime numbers, and we have reason to believe that it is a mystery into which the human mind will never penetrate.
+++ author
Leonhard Euler
:::

::: proof c3-02-057 {"of": "thm-phi"}
+++ body
To compute $\varphi(m)$, we count the numbers less than or equal to $m$ that are *not* coprime to $m$ and subtract their number from the number of all the numbers, which is $m$.

Let $A_i$ be the set of all the numbers less than or equal to $m$ that are divisible by $p_i$. A number that is not coprime to $m$ has a prime factor in common with $m$, which must be one of the $p_i$; so $\bigcup_{i=1}^nA_i$ is the set of all the numbers less than or equal to $m$ that are not coprime to $m$.

The number $s$ is an element of $A_{i_1}\cap\cdots\cap A_{i_k}$ if and only if it is divisible by $p_{i_1}$, by $p_{i_2}$, $\ldots$ and by $p_{i_k}$. Since the $p_i$ are prime and distinct, this means that $s$ is a multiple of $p_{i_1}p_{i_2}\cdots p_{i_k}$. By @exm-multiples the number of these multiples is $\lfloor\frac m{p_{i_1}\cdots p_{i_k}}\rfloor$, which is equal to $\frac m{p_{i_1}\cdots p_{i_k}}$ itself, since $p_{i_1}\cdots p_{i_k}$ is a divisor of $m$. Therefore
$$|A_{i_1}\cap\cdots\cap A_{i_k}|=\frac m{p_{i_1}p_{i_2}\cdots p_{i_k}}.$$
We note that here the number of elements of $A_{i_1}\cap\cdots\cap A_{i_k}$ depends on the choice of $i_1,\ldots,i_k$, and hence we *cannot* use the special case of the principle of inclusion and exclusion. Now by @thm-pie we have
$$\varphi(m)=m-\Bigl|\bigcup_{i=1}^nA_i\Bigr|=m+m\sum_{k=1}^n(-1)^k\sum_{i_1<\cdots<i_k}\frac1{p_{i_1}\cdots p_{i_k}}=m\sum_{k=0}^n(-1)^kC_k,$$
where $C_k$ is the sum of all the products of $k$ distinct elements of the set $\{\frac1{p_1},\ldots,\frac1{p_n}\}$. So, in view of what was proved in @exm-elementary, we have
$$\varphi(m)=m\Bigl(1-\frac1{p_1}\Bigr)\cdots\Bigl(1-\frac1{p_n}\Bigr).$$
:::

::: aside c3-02-058
+++ body
It is not a bad idea to write out this theorem for yourself for a number such as $60$. ($\varphi(60)=60\cdot\frac12\cdot\frac23\cdot\frac45=16$.) The lab "Inclusion and Exclusion" in Section 3.1 shows this same calculation with $N=60$ and $a,b,c=2,3,5$.
:::

::: paragraph c3-02-059
+++ text
The formula proved in the above theorem for Euler's function $\varphi$ shows that this function is multiplicative. Although the discussion of multiplicative arithmetic functions lies apart from the topics of this chapter, multiplicative functions are a suitable tool for solving some counting problems, and so in the next, short section we shall take a brief look at this subject. The following program computes $\varphi$ by two methods and counts the primes up to $1000$ by means of the principle of inclusion and exclusion.
:::

::: code c3-02-060 {"lang": "python", "runnable": true}
+++ code
from itertools import combinations
from math import gcd, prod

def phi_count(m):                     # the definition: direct counting
    return sum(gcd(k, m) == 1 for k in range(1, m + 1))

def prime_factors(m):
    ps, p = [], 2
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            while m % p == 0: m //= p
        p += 1
    return ps + ([m] if m > 1 else [])

def phi_pie(m):                       # the principle of inclusion and exclusion
    ps = prime_factors(m)
    return sum((-1)**k * (m // prod(c)) for k in range(len(ps) + 1) for c in combinations(ps, k))

m = 60                                # change m
print(phi_count(m), phi_pie(m))
print(all(phi_count(m) == phi_pie(m) for m in range(1, 2000)))

N = 1000                              # the sieve of Legendre
small = [p for p in range(2, int(N ** 0.5) + 1) if all(p % q for q in range(2, p))]
not_divisible = sum((-1)**k * (N // prod(c)) for k in range(len(small) + 1) for c in combinations(small, k))
print("primes up to", N, ":", not_divisible - 1 + len(small))
:::

## c3-03 | 3.3 | Multiplicative Arithmetic Functions

::: paragraph c3-03-000
+++ text
If we show that an arithmetic function $f$ is multiplicative, then in order to find its value at any point $m$ it is enough to know what its value is at $p^t$ for a prime number $p$ and a natural number $t$. In other words, every multiplicative function (other than the function that is zero everywhere) is determined by its values on the set $\{p^t:p\in\mathbb{P},t\in\mathbb{N}\}$. In this section we prove that the functions introduced in the last section are multiplicative.
:::

::: theorem c3-03-001 {"label": "tau"}
+++ body
The arithmetic function $\tau:\mathbb{N}\to\mathbb{N}$ that assigns to each $m\in\mathbb{N}$ the number of its divisors is multiplicative.
:::

::: proof c3-03-002 {"of": "thm-tau"}
+++ body
Let $m$ and $n$ be two coprime numbers. Then a natural number $d$ is a divisor of $mn$ if and only if $d=d_1d_2$, where $d_1$ is a divisor of $m$ **and** $d_2$ is a divisor of $n$, and this representation is unique ($d_1=\gcd(d,m)$ and $d_2=\gcd(d,n)$). So by the rule of product we conclude that the number of divisors of $mn$ is equal to the number of divisors of $m$ **multiplied by** the number of divisors of $n$.
:::

::: aside c3-03-003
+++ body
Give an example of an arithmetic function $f$ for which $f(nm)=f(n)+f(m)$ for any two coprime numbers $n$ and $m$. Can you describe all such functions exactly?
:::

::: corollary c3-03-004 {"label": "tau-formula"}
+++ body
Let $m=p_1^{t_1}\cdots p_r^{t_r}$ be the factorisation of $m$ into distinct primes. Then
$$\tau(m)=(t_1+1)\cdots(t_r+1).$$
:::

::: proof c3-03-005 {"of": "cor-tau-formula"}
+++ body
First we find $\tau(p^t)$ for a prime number $p$ and a natural number $t$. A natural number $d$ is a divisor of $p^t$ if and only if it is of the form $p^s$ with $s=0,1,\ldots,t$. So $d$ can be equal to $p^0$ **or** $p^1$ **or** $\ldots$ **or** $p^t$, and hence the number of divisors of $p^t$ is $t+1$. Now, since $\tau$ is multiplicative, we have $\tau(m)=\tau(p_1^{t_1})\cdots\tau(p_r^{t_r})=(t_1+1)\cdots(t_r+1)$.
:::

::: paragraph c3-03-006
+++ text
Another way to prove this is to say that a natural number $d$ is a divisor of $m=p_1^{t_1}\cdots p_r^{t_r}$ if and only if it is of the form $p_1^{s_1}\cdots p_r^{s_r}$ with $s_i=0,1,\ldots,t_i$. Now, since each $s_i$ can be chosen in $t_i+1$ ways, the claim follows by the rule of product.
:::

::: theorem c3-03-007 {"label": "sigma"}
+++ body
The arithmetic function $\sigma:\mathbb{N}\to\mathbb{N}$ that assigns to each $m\in\mathbb{N}$ the sum of its divisors is multiplicative.
:::

::: proof c3-03-008 {"of": "thm-sigma"}
+++ body
Let $m$ and $n$ be two coprime numbers. As we saw in the proof about the number of divisors, the divisors of $mn$ are exactly the numbers $d_1d_2$ with $d_1|m$ and $d_2|n$. Therefore
$$\sigma(mn)=\sum_{d|mn}d=\sum_{d_1|m}\sum_{d_2|n}d_1d_2=\sum_{d_1|m}d_1\Bigl(\sum_{d_2|n}d_2\Bigr)=\Bigl(\sum_{d_1|m}d_1\Bigr)\sigma(n)=\sigma(m)\sigma(n).$$
:::

::: aside c3-03-009
+++ body
We call a natural number $n$ [perfect]{.gls key=perfect-number} if $\sigma(n)=2n$. An even number $n$ is perfect if and only if it is of the form $2^{p-1}(2^p-1)$ with $2^p-1$ prime (and then $p$ too is inevitably prime). Whether or not there is an odd perfect number remains an unsolved problem.
:::

::: corollary c3-03-010 {"label": "sigma-formula"}
+++ body
Let $m=p_1^{t_1}\cdots p_r^{t_r}$ be the factorisation of $m$ into distinct primes. Then
$$\sigma(m)=\frac{p_1^{t_1+1}-1}{p_1-1}\cdots\frac{p_r^{t_r+1}-1}{p_r-1}.$$
:::

::: proof c3-03-011 {"of": "cor-sigma-formula"}
+++ body
The divisors of $p^t$ are the numbers $p^0$, $p^1$, $\ldots$, $p^t$, and hence $\sigma(p^t)=\sum_{s=0}^tp^s=\frac{p^{t+1}-1}{p-1}$. Now the claim follows, since $\sigma$ is multiplicative.
:::

::: aside c3-03-012
+++ body
We call two different natural numbers $n$ and $m$ *amicable* if $\sigma(n)=\sigma(m)=n+m$; that is, if the sum of the proper divisors of each is equal to the other. For example, $220$ and $284$ are amicable. Whether there are an odd number and an even number that are amicable is an unsolved problem.
:::

::: theorem c3-03-013 {"label": "sigma-k"}
+++ body
The arithmetic function $\sigma_k:\mathbb{N}\to\mathbb{N}$ that assigns to each $m\in\mathbb{N}$ the sum of the $k$th powers of its divisors is multiplicative.
:::

::: proof c3-03-014 {"of": "thm-sigma-k"}
+++ body
As in the previous proof, if $m$ and $n$ are coprime, we have
$$\sigma_k(mn)=\sum_{d|mn}d^k=\sum_{d_1|m}\sum_{d_2|n}d_1^kd_2^k=\Bigl(\sum_{d_1|m}d_1^k\Bigr)\Bigl(\sum_{d_2|n}d_2^k\Bigr)=\sigma_k(m)\sigma_k(n).$$
:::

::: corollary c3-03-015 {"label": "sigma-k-formula"}
+++ body
Let $m=p_1^{t_1}\cdots p_r^{t_r}$ be the factorisation of $m$ into distinct primes. Then
$$\sigma_k(m)=\frac{p_1^{k(t_1+1)}-1}{p_1^k-1}\cdots\frac{p_r^{k(t_r+1)}-1}{p_r^k-1}.$$
:::

::: proof c3-03-016 {"of": "cor-sigma-k-formula"}
+++ body
We have
$$\sigma_k(p^t)=\sum_{s=0}^t(p^s)^k=\sum_{s=0}^t(p^k)^s=\frac{(p^k)^{t+1}-1}{p^k-1}=\frac{p^{k(t+1)}-1}{p^k-1}.$$
Now the claim follows, since $\sigma_k$ is multiplicative.
:::

::: aside c3-03-017
+++ body
(2026 edition) In the earlier editions the denominators of the fractions in this formula were wrongly written as $p_i-1$. For $m=2$ and $k=2$ we have $\sigma_2(2)=1+4=5$, which agrees with $\frac{2^4-1}{2^2-1}=5$ but not with $\frac{2^4-1}{2-1}=15$.
:::

::: person c3-03-018 {"image": "local:mobius.jpg"}
+++ name
August Ferdinand Möbius
+++ latin
August Ferdinand Möbius
+++ years
1790–1868
+++ bio
A German mathematician and astronomer, a pupil of Gauss. Möbius is known in mathematics not only for the arithmetic function $\mu$ but also for his *strip*. The Möbius strip is an example of a non-orientable surface: give a belt half a twist and then join its two ends together.
:::

::: theorem c3-03-019 {"label": "mu"}
+++ body
The Möbius function $\mu:\mathbb{N}\to\mathbb{Z}$ is multiplicative.
:::

::: proof c3-03-020 {"of": "thm-mu"}
+++ body
When $m$ or $n$ is equal to $1$ or is divisible by the square of a prime, it is obvious that $\mu(mn)=\mu(m)\mu(n)$ (in the second case $mn$ is divisible by the same square too, and both sides are zero). So let $m=p_1\cdots p_r$ and $n=q_1\cdots q_s$, where the $p_i$ are prime and distinct and the $q_j$ too are prime and distinct. If $m$ and $n$ are coprime, the $p_i$ and the $q_j$ are different from one another, and hence $p_1\cdots p_rq_1\cdots q_s$ is the factorisation of $mn$ into *distinct* primes. As a result, $\mu(mn)=(-1)^{r+s}=(-1)^r(-1)^s=\mu(m)\mu(n)$.
:::

::: paragraph c3-03-021
+++ text
Summing over the divisors of a number $m$ opens up a field for obtaining identities of an almost combinatorial kind. In combinatorial identities we usually deal with a sum of the form $\sum_{k=1}^na_k$, and to prove it we use double counting, the rule of sum and the fact that $k$ can be equal to $1$ **or** $2$ **or** $\ldots$ **or** $n$. Now if we apply the same trick of double counting and the rule of sum to the numbers $d$ that can be $1$ **or** any other divisor of $m$, we shall obtain interesting identities. Allow us first to prove one interesting result.
:::

::: aside c3-03-022
+++ body
Can you find the value of $\sum_{d|m}\varphi(d)$? First compute it for a few different values of $m$.
:::

::: theorem c3-03-023 {"label": "summatory"}
+++ body
Let $f$ be a multiplicative function and let $F:\mathbb{N}\to\mathbb{Z}$ be defined by $F(m)=\sum_{d|m}f(d)$. Then $F$ is multiplicative too.
:::

::: proof c3-03-024 {"of": "thm-summatory"}
+++ body
Let $m$ and $n$ be two coprime numbers. The divisors of $mn$ are exactly the numbers $d_1d_2$ with $d_1|m$ and $d_2|n$, and in this case $d_1$ and $d_2$ are coprime. Therefore
$$F(mn)=\sum_{d_1|m}\sum_{d_2|n}f(d_1d_2)=\sum_{d_1|m}\sum_{d_2|n}f(d_1)f(d_2)=\Bigl(\sum_{d_1|m}f(d_1)\Bigr)\Bigl(\sum_{d_2|n}f(d_2)\Bigr)=F(m)F(n).$$
:::

::: paragraph c3-03-025
+++ text
Now we can prove once again that the arithmetic functions mentioned above are multiplicative.
:::

::: corollary c3-03-026 {"label": "tau-sigma-again"}
+++ body
The functions $\tau$, $\sigma$ and $\sigma_k$ are multiplicative.
:::

::: proof c3-03-027 {"of": "cor-tau-sigma-again"}
+++ body
We have $\tau(m)=\sum_{d|m}1$, and since the function $f(d)=1$ is multiplicative, $\tau$ is multiplicative too. Similarly $\sigma(m)=\sum_{d|m}d$, and since the function $f(d)=d$ is multiplicative, $\sigma$ is multiplicative too. In the same way, since $f(d)=d^k$ is multiplicative, $\sigma_k(m)=\sum_{d|m}d^k$ is multiplicative.
:::

::: theorem c3-03-028 {"label": "gauss-phi"}
+++ body
Let $m$ be a natural number. Then
$$\sum_{d|m}\varphi(d)=m.$$
:::

::: aside c3-03-029
+++ body
*If I had only one day left to live, I would spend it in a mathematics class, because it seems longer than a hundred centuries!* 😴
:::

::: proof c3-03-030 {"of": "thm-gauss-phi"}
+++ body
Let $F(m)=\sum_{d|m}\varphi(d)$. Since $\varphi$ is multiplicative, $F$ is multiplicative too. First we find the value of $F(p^t)$ for $p$ prime and $t$ natural:
$$F(p^t)=\sum_{s=0}^t\varphi(p^s)=1+\sum_{s=1}^tp^s\Bigl(1-\frac1p\Bigr)=1+\Bigl(1-\frac1p\Bigr)\frac{p^{t+1}-p}{p-1}=1+p^t-1=p^t.$$
Now, since $F$ is multiplicative, for every $m=p_1^{t_1}\cdots p_r^{t_r}$ we have $F(m)=F(p_1^{t_1})\cdots F(p_r^{t_r})=p_1^{t_1}\cdots p_r^{t_r}=m$.
:::

::: paragraph c3-03-031
+++ text
But there is another way to prove the above theorem as well.
:::

::: proof c3-03-032 {"of": "thm-gauss-phi"}
+++ heading
Second proof
+++ body
Consider the set $X=\{1,2,\ldots,m\}$. For each $n\in X$ we know that $\gcd(m,n)=d$ if and only if $d|n$ and $\gcd(\frac md,\frac nd)=1$. So the number of those $n$ for which $\gcd(m,n)=d$ is equal to the number of those $d'=\frac nd$ that are less than or equal to $\frac md$ and coprime to it. We know that this number is $\varphi(\frac md)$.

So instead of counting the numbers $n$ that are elements of $X$ (we know that there are $m$ of them), we can sort them according to $\gcd(m,n)$: **either** $\gcd(m,n)=d_1$ **or** $\gcd(m,n)=d_2$ **or** $\ldots$, where the $d_i$ are the divisors of $m$. That is, $m=\sum_{d|m}\varphi(\frac md)$. But when $d$ runs through all the divisors of $m$, $e=\frac md$ runs through all the divisors too; so $\sum_{d|m}\varphi(\frac md)=\sum_{e|m}\varphi(e)$.
:::

::: aside c3-03-033
+++ body
This proof is an example of using the trick of double counting to compute a sum over the divisors of a number. Keep this trick in mind.
:::

::: paragraph c3-03-034
+++ text
This time we put the Möbius function in place of $\varphi$.
:::

::: theorem c3-03-035 {"label": "mu-sum"}
+++ body
Let $m$ be a natural number. Then
$$\sum_{d|m}\mu(d)=\begin{cases}1 & m=1,\\ 0 & m>1.\end{cases}$$
:::

::: proof c3-03-036 {"of": "thm-mu-sum"}
+++ body
$F(m)=\sum_{d|m}\mu(d)$ is a multiplicative function. For $p$ prime and $t$ natural we have
$$F(p^t)=\sum_{s=0}^t\mu(p^s)=\mu(1)+\mu(p)+0+\cdots+0=1-1=0.$$
So, since $F$ is multiplicative, for every $m=p_1^{t_1}\cdots p_r^{t_r}>1$ we have $F(m)=F(p_1^{t_1})\cdots F(p_r^{t_r})=0$. It is also obvious that $F(1)=1$.
:::

::: quote c3-03-037 {"image": "local:wiles.jpg"}
+++ years
1953–
+++ text
... Mathematics ... is a bit like discovering oil. ... But mathematics has one great advantage over oil, in that no one has yet ... found a way that you can keep using the same oil forever.
+++ author
Andrew John Wiles
:::

::: paragraph c3-03-038
+++ text
This result can also be proved combinatorially.
:::

::: proof c3-03-039 {"of": "thm-mu-sum"}
+++ heading
Second proof
+++ body
Let $m=p_1^{t_1}\cdots p_r^{t_r}>1$. The divisors of $m$ that are divisible by the square of a prime have no effect on the sum. The other divisors are products of $k$ distinct primes from among $p_1$ to $p_r$ ($0\leqslant k\leqslant r$), and for them $\mu(d)=(-1)^k$. The number of such $d$ is equal to the number of ways in which $k$ of the $r$ primes can be chosen, that is, $\binom rk$. Therefore
$$\sum_{d|m}\mu(d)=\sum_{k=0}^r\binom rk(-1)^k=(1-1)^r=0.$$
:::

::: paragraph c3-03-040
+++ text
Compare this second proof with the proof of @thm-pie: both rest on the same equality $\sum_k(-1)^k\binom rk=0$. In fact the Möbius function is the arithmetical form of the principle of inclusion and exclusion! The above theorem helps us to prove the following famous result, which has a great many uses.
:::

::: theorem c3-03-041 {"label": "mobius-inversion"}
+++ title
The [Möbius inversion formula]{.gls key=mobius-inversion}
+++ body
Let $f$ be any arithmetic function ($f$ need not be multiplicative) and let $F(m)=\sum_{d|m}f(d)$. Then
$$f(m)=\sum_{d|m}\mu(d)F\Bigl(\frac md\Bigr)=\sum_{d|m}\mu\Bigl(\frac md\Bigr)F(d).$$
:::

::: aside c3-03-042
+++ body
In such a situation we call $f$ and $F$ the *Möbius transforms* of each other.
:::

::: proof c3-03-043 {"of": "thm-mobius-inversion"}
+++ body
It is enough to prove the second equality (the first is obtained by the change of variable $d\mapsto\frac md$). We have
$$\sum_{d|m}\mu\Bigl(\frac md\Bigr)F(d)=\sum_{d|m}\mu\Bigl(\frac md\Bigr)\sum_{d'|d}f(d')=\sum_{d'|m}f(d')\sum_{d:\;d'|d|m}\mu\Bigl(\frac md\Bigr)=\sum_{d'|m}f(d')\sum_{e|\frac m{d'}}\mu(e),$$
where $e=\frac md$; when $d$ runs through the multiples of $d'$ that are divisors of $m$, $e$ runs through all the divisors of $\frac m{d'}$. But by @thm-mu-sum the value of $\sum_{e|\frac m{d'}}\mu(e)$ is different from zero (and equal to $1$) only if $\frac m{d'}=1$, that is, $d'=m$. So the sum is equal to $f(m)$.
:::

::: paragraph c3-03-044
+++ text
This theorem is known as an inversion formula because what it really does is to *solve* the equation $F(m)=\sum_{d|m}f(d)$ for $f$: working in the inverse direction, with $F$ known, it gives us the unknown $f$. See the following result.
:::

::: theorem c3-03-045 {"label": "mu-over-d"}
+++ body
Let $m$ be a natural number. Then
$$\sum_{d|m}\frac{\mu(d)}d=\frac{\varphi(m)}m.$$
:::

::: proof c3-03-046 {"of": "thm-mu-over-d"}
+++ body
As we saw in @thm-gauss-phi, $m=\sum_{d|m}\varphi(d)$. If we apply the Möbius inversion formula with $F(m)=m$ and $f=\varphi$, we have
$$\varphi(m)=\sum_{d|m}\mu(d)\cdot\frac md=m\sum_{d|m}\frac{\mu(d)}d,$$
and hence the claim holds.
:::

::: paragraph c3-03-047
+++ text
As an application of the Möbius inversion formula we solve a counting problem.
:::

::: example c3-03-048 {"label": "necklace"}
+++ body
We want to make a [necklace]{.gls key=necklace} of $m$ beads out of black and white beads. We regard two necklaces as the same if one is turned into the other by *rotating* it (and not by turning it over). How many necklaces of $m$ beads can be made?
+++ sol
First let us make the problem clearer. Consider a necklace in which, going clockwise, we see the beads black, black, white, white, black and white. If we denote black by $0$ and white by $1$, this necklace can be shown as $(0~0~1~1~0~1)$. If we rotate this necklace about its centre, the other necklaces that are regarded as the same as this one are $(0~1~1~0~1~0)$, $(1~1~0~1~0~0)$, $(1~0~1~0~0~1)$, $(0~1~0~0~1~1)$ and $(1~0~0~1~1~0)$. But if we turn this necklace over (flip it about a diameter), other shapes will arise as well. For example, $(1~0~1~1~0~0)$ is a necklace that results from turning the original necklace over, and it is the same as none of the above six necklaces (@fig-necklace). The problem of counting the necklaces that are regarded as the same under both rotating and turning over is harder and needs matters of a higher level.

We denote the answer to the problem by $a_m$. We call a string of $m$ digits $0$ and $1$ *aperiodic* if no nontrivial rotation turns it into itself, and we let $M(d)$ be the number of necklaces of $d$ beads that are aperiodic (we regard necklaces as the same under rotation). Then $a_m=\sum_{d|m}M(d)$, because any necklace $C$ that we consider is **either** aperiodic (and the number of such necklaces is $M(m)$) **or** its smallest period is some $d<m$; that is, $C$ is made by repeating an aperiodic necklace of $d$ beads $\frac md$ times. So in this case $d|m$ and the number of such necklaces is $M(d)$.

On the other hand, if we number the beads (that is, if we count the strings and do not regard rotations as the same), the total number will be $2^m$, since each bead is **either** black **or** white. This value is equal to $\sum_{d|m}dM(d)$, because every necklace with smallest period $d$ makes exactly $d$ different strings (we can take the first, the second, $\ldots$ or the $d$th bead of the repeated part to be bead number $1$).

As a result $2^m=\sum_{d|m}dM(d)$, and if we use the Möbius inversion formula, we have $mM(m)=\sum_{d|m}\mu(\frac md)2^d$. Therefore, with the help of @thm-mu-over-d,
$$\begin{aligned}a_m&=\sum_{d|m}M(d)=\sum_{d|m}\frac1d\sum_{d'|d}\mu\Bigl(\frac d{d'}\Bigr)2^{d'}=\sum_{d'|m}\frac{2^{d'}}{d'}\sum_{k|\frac m{d'}}\frac{\mu(k)}k\\
&=\sum_{d'|m}\frac{2^{d'}}{d'}\cdot\frac{\varphi(\frac m{d'})}{\frac m{d'}}=\frac1m\sum_{d'|m}\varphi\Bigl(\frac m{d'}\Bigr)2^{d'}.\end{aligned}$$
For example, for $m=6$ we have $a_6=\frac16(\varphi(6)\cdot2+\varphi(3)\cdot4+\varphi(2)\cdot8+\varphi(1)\cdot64)=\frac16(4+8+8+64)=14$.
:::

::: figure c3-03-049 {"label": "necklace", "image": "local:necklace"}
+++ caption
The necklace $(0~0~1~1~0~1)$ and its five rotations, which are all one and the same necklace. What we get by turning it over, $(1~0~1~1~0~0)$, is a different necklace.
+++ alt
The six rotations of a necklace of six beads, and its mirror image
:::

::: aside c3-03-050
+++ body
As an example, find all the $14$ possible necklaces for $m=6$. The lab below does just this.
:::

::: aside c3-03-051
+++ body
Don't worry about the complexity of the solution of this problem. Perhaps, with a bit of luck, your professor will leave this example out of the course; but don't forget that the problem exists all the same, and it is not a bad idea to know its solution! 😉
:::

::: paragraph c3-03-052
+++ text
Try to write out the argument of this example for yourself with a numerical example. The program and the lab below will help you too.
:::

::: code c3-03-053 {"lang": "python", "runnable": true}
+++ code
from itertools import product
from math import gcd

def phi(m): return sum(gcd(k, m) == 1 for k in range(1, m + 1))
def mu(m):
    r, p = 1, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0: return 0
            r = -r
        p += 1
    return -r if m > 1 else r

def necklaces_brute(m, colours=2):           # the representative of each necklace: its smallest rotation
    return len({min(w[i:] + w[:i] for i in range(m)) for w in product(range(colours), repeat=m)})

def necklaces(m, colours=2):
    return sum(phi(m // d) * colours ** d for d in range(1, m + 1) if m % d == 0) // m

print([necklaces_brute(m) for m in range(1, 13)])
print([necklaces(m) for m in range(1, 13)])
print("sum mu(d) over d|m:", [sum(mu(d) for d in range(1, m + 1) if m % d == 0) for m in range(1, 13)])
print("three colours, m=6:", necklaces_brute(6, 3), necklaces(6, 3))
:::

::: lab c3-03-054
+++ title
Necklaces
+++ body
Choose the number of beads $m$ and the number of colours. The lab draws all the different necklaces (under rotation), writes beside each of them the number of strings that turn into it, and at the end compares their number with the formula $\frac1m\sum_{d|m}\varphi(\frac md)k^d$.
:::

## c3-04 | 3.4 | Balls and Boxes

::: quote c3-04-000 {"image": "local:bacon.jpg"}
+++ years
c. 1219–1292
+++ text
Half of science is asking the right questions.
+++ author
Roger Bacon
+++ source
attributed
:::

::: paragraph c3-04-001
+++ text
In this section we examine eight important questions in combinatorics. These eight questions are stated in much the same way, and many very important problems of combinatorics turn into one of them. So perhaps one can say that these eight questions have a special importance among counting problems.
+++ voice
Eight questions about balls and boxes, and why they matter so much
:::

::: paragraph c3-04-002
+++ text
All eight questions are stated in terms of putting a number of balls into a number of boxes. One of these problems gives rise to a new problem, and so one can say that our main aim, in this section and the next, is to answer these *nine* important counting problems.
:::

::: paragraph c3-04-003
+++ text
Suppose that we have $r$ balls and $n$ boxes, and that we want to put these balls into the boxes. The balls and the boxes may be distinct or identical. Then the following four cases arise:

- we have $r$ distinct balls and $n$ distinct boxes;
- we have $r$ distinct balls and $n$ identical boxes;
- we have $r$ identical balls and $n$ distinct boxes;
- we have $r$ identical balls and $n$ identical boxes.

Now two groups of problems can be posed. In the first four problems we add the condition that the boxes must not be left empty, and in the second four we may have empty boxes as well.
:::

::: paragraph c3-04-004
+++ text
To make these eight problems clear, allow us to examine them for $r=8$ and $n=4$. For each case we give three arrangements as examples (in all four cases, the boxes must not be empty).

- **Distinct balls, distinct boxes.** We denote the balls by the numbers $1$ to $8$ and the boxes by $B_1$ to $B_4$. Three examples:
$$\begin{aligned}&B_1=\{1,2,4\},\ B_2=\{3,8\},\ B_3=\{5,7\},\ B_4=\{6\};\\&B_1=\{5,6,7,8\},\ B_2=\{1\},\ B_3=\{3\},\ B_4=\{2,4\};\\&B_1=\{1\},\ B_2=\{5,6,7,8\},\ B_3=\{3\},\ B_4=\{2,4\}.\end{aligned}$$
Note that the second and the third examples are regarded as *different*.
- **Distinct balls, identical boxes.** Three examples:
$$\{1,2,4\},\{3,8\},\{5,7\},\{6\};\qquad \{5,6,7,8\},\{1\},\{3\},\{2,4\};\qquad \{1,3\},\{2,6,7,8\},\{4\},\{5\}.$$
We have not numbered the boxes, and so the order in which the sets are written does not matter.
- **Identical balls, distinct boxes.** Only the number of balls in each box matters: $8=3+2+1+2$, $8=2+3+1+2$ and $8=2+2+2+2$. The order in which the numbers are written matters, because the boxes have been numbered; so the first two examples are *different*.
- **Identical balls, identical boxes.** Three examples: $8=3+2+2+1$, $8=3+3+1+1$ and $8=2+2+2+2$. This time the order in which the numbers are written does not matter.
:::

::: aside c3-04-005
+++ body
For each of the questions, find out what the possible examples look like if we are to put at least two balls in each box.
:::

::: paragraph c3-04-006
+++ text
With these explanations we can settle the answers to the first four questions, in the form that will come in the next four theorems.
:::

::: theorem c3-04-007 {"label": "bb1"}
+++ body
Suppose that we have $r$ distinct balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes so that no box is empty is
$$\sum_{k=0}^n(-1)^k\binom nk(n-k)^r,$$
which is the number of onto functions from a set with $r$ elements to a set with $n$ elements.
:::

::: proof c3-04-008 {"of": "thm-bb1"}
+++ body
Each way of putting the balls into the boxes corresponds to a function from the set of balls to the set of boxes, because in putting the balls into the boxes we are really settling into which box ball number $i$ must go. Of course such a function will not necessarily be one-to-one, since several balls may go into one box. On the other hand, since no box is to be left empty, the function in question must be onto. Now the result follows from @thm-surjections.
:::

::: aside c3-04-009
+++ body
We saw earlier that for the number of derangements there is both a recurrence relation and an explicit one. Can you find a recurrence relation for the number of onto functions?
:::

::: theorem c3-04-010 {"label": "bb2"}
+++ body
Suppose that we have $r$ distinct balls and $n$ identical boxes. The number of ways in which these balls can be put into the boxes so that no box is empty is
$$\frac1{n!}\sum_{k=0}^n(-1)^k\binom nk(n-k)^r.$$
:::

::: proof c3-04-011 {"of": "thm-bb2"}
+++ body
Since the boxes are regarded as identical and no box is empty, the boxes are told apart by their contents, and each arrangement in the case of identical boxes results from exactly $n!$ arrangements in the case of distinct boxes (as many as there are ways of labelling the boxes). So the number we want is $\frac1{n!}$ times the previous number.
:::

::: paragraph c3-04-012
+++ text
Putting $r$ distinct balls into $n$ identical boxes can be seen as the same problem as *partitioning* a set with $r$ elements into a union of $n$ sets, and since the boxes must not be empty, one can say that the number we want is the number of partitions of a set with $r$ elements into a union of $n$ *nonempty* sets. This may be some justification for the following definition.
:::

::: definition c3-04-013 {"label": "stirling2"}
+++ body
Let $r$ and $n$ be natural numbers. We denote the number of partitions of a set with $r$ elements into a union of $n$ nonempty sets by ${r\brace n}$, and we read it "$r$ subset $n$". We call these numbers the [Stirling numbers of the second kind]{.gls key=stirling2}.
:::

::: aside c3-04-014
+++ body
Don't be in such a hurry! We shall soon define the Stirling numbers of the first kind too.
:::

::: paragraph c3-04-015
+++ text
By what we proved in the above theorem, we have
$${r\brace n}=\frac1{n!}\sum_{k=0}^n(-1)^k\binom nk(n-k)^r.$$
Later on we shall give a recurrence relation for determining the Stirling numbers of the second kind.
:::

::: theorem c3-04-016 {"label": "bb3"}
+++ body
Suppose that we have $r$ identical balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes so that no box is empty is $\binom{r-1}{n-1}$.
:::

::: proof c3-04-017 {"of": "thm-bb3"}
+++ body
If we denote the boxes by $B_1$ to $B_n$, and the number of balls in box $B_j$ is $x_j$, then the number we want is the number of solutions of the equation $r=x_1+\cdots+x_n$ in natural numbers. But by @thm-natural this number is $\binom{r-1}{n-1}$.
:::

::: aside c3-04-018
+++ body
If the number of boxes may be anything from one to $n$, how many cases are there? Doesn't this problem look familiar to you? (See @thm-compositions.)
:::

::: paragraph c3-04-019
+++ text
Before we set about solving the fourth question, allow us to examine it with a numerical example. This time, for $r=8$ and $n=4$, we find *all* the possible arrangements.
:::

::: example c3-04-020 {"label": "pi84"}
+++ body
We want to put $8$ identical balls into $4$ identical boxes so that no box is empty. List all the possible cases.
+++ sol
To be sure that no box is left empty, we first put one ball into each box. Now we must put the four remaining balls into *at most* four boxes. We note that after one ball has been put into each box, the boxes are still identical. These four remaining balls can be put into *exactly* $1$ box **or** $2$ boxes **or** $3$ boxes **or** $4$ boxes.

- If we put all $4$ balls into $1$ box, we arrive at the case $8=5+1+1+1$. It makes no difference which of the boxes has the $5$ balls.
- If we put the $4$ balls into exactly $2$ boxes: $8=4+2+1+1$ and $8=3+3+1+1$.
- If we put the $4$ balls into exactly $3$ boxes, we must first put one ball into each of the $3$ boxes and then put the fourth ball into one of those three boxes: $8=3+2+2+1$.
- And finally, if we put the $4$ balls into $4$ boxes: $8=2+2+2+2$.

So there are $5$ possible ways of putting the balls into the boxes.
:::

::: aside c3-04-021
+++ body
And what if, for $r$ balls and $n$ boxes, we are to put *at most* $k$ balls into each box?
:::

::: paragraph c3-04-022
+++ text
If we denote the number of ways of putting $r$ identical balls into $n$ identical boxes (with no box empty) by $\Pi(r,n)$, then from what was said in the above example we see that
$$\Pi(8,4)=\Pi(4,1)+\Pi(4,2)+\Pi(4,3)+\Pi(4,4),$$
because at first we must put one ball into each box, and after that we must put the $4$ remaining balls into $1$ **or** $2$ **or** $3$ **or** $4$ boxes. So the following general result can be proved.
:::

::: theorem c3-04-023 {"label": "partition-rec"}
+++ body
Suppose that we have $r$ identical balls and $n$ identical boxes, and let $\Pi(r,n)$ be the number of possible ways of putting these balls into the boxes so that no box is empty. Then for $r\geqslant n\geqslant1$
$$\Pi(r,n)=\sum_{k=0}^n\Pi(r-n,k),$$
where $\Pi(r,n)=0$ for $n>r$, $\Pi(0,0)=1$ and $\Pi(r,0)=0$ for $r\geqslant1$.
:::

::: aside c3-04-024
+++ body
To see why we have let $k=0$ into this sum as well, examine the case $r=n$.
:::

::: proof c3-04-025 {"of": "thm-partition-rec"}
+++ body
First we put one ball into each box, and then we put the $r-n$ remaining balls into exactly $0$ **or** $1$ **or** $\ldots$ **or** $n$ boxes (the other boxes have just that one ball). We note that if $r=n$, then after one ball has been put into each box no ball remains, and the $0$ remaining balls can be put into $0$ boxes in $1$ way.
:::

::: example c3-04-026 {"label": "pi103"}
+++ body
Find the value of $\Pi(10,3)$.
+++ sol
We have
$$\begin{aligned}\Pi(10,3)&=\Pi(7,1)+\Pi(7,2)+\Pi(7,3)=1+\bigl[\Pi(5,1)+\Pi(5,2)\bigr]+\bigl[\Pi(4,1)+\Pi(4,2)+\Pi(4,3)\bigr]\\
&=1+\bigl[1+\Pi(3,1)+\Pi(3,2)\bigr]+\bigl[1+\Pi(2,1)+\Pi(2,2)+\Pi(1,1)\bigr]\\
&=1+[1+1+1]+[1+1+1+1]=8.\end{aligned}$$
These eight cases are $8+1+1$, $7+2+1$, $6+3+1$, $6+2+2$, $5+4+1$, $5+3+2$, $4+4+2$ and $4+3+3$.
:::

::: paragraph c3-04-027
+++ text
Since $\Pi(r,n)$ is the number of different ways of writing $r$ as a sum of exactly $n$ natural numbers, where the order of writing does not matter, we have the following definition.
:::

::: definition c3-04-028 {"label": "integer-partition"}
+++ body
Let $r$ and $n$ be natural numbers. Then we call $\Pi(r,n)$ the number of [unordered partitions]{.gls key=integer-partition} of the number $r$ into $n$ numbers.
:::

::: paragraph c3-04-029
+++ text
Now that we have found the answers to the first four questions, we can easily obtain the answers to the second four as well. This time the boxes may be empty.
:::

::: theorem c3-04-030 {"label": "bb5"}
+++ body
Suppose that we have $r$ distinct balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes is $n^r$, which is the number of functions from a set with $r$ elements to a set with $n$ elements.
:::

::: proof c3-04-031 {"of": "thm-bb5"}
+++ body
Each way of putting the balls into the boxes corresponds to a function from the set of balls to the set of boxes. By @thm-functions we know that this number is $n^r$.
:::

::: theorem c3-04-032 {"label": "bb6"}
+++ body
Suppose that we have $r$ distinct balls and $n$ identical boxes. The number of ways in which these balls can be put into the boxes is
$$\sum_{k=1}^n{r\brace k}.$$
:::

::: proof c3-04-033 {"of": "thm-bb6"}
+++ body
Since the boxes may be empty, the number we want is the number of ways in which $r$ distinct balls can be put into *exactly* $1$ **or** $2$ **or** $\ldots$ **or** $n$ identical nonempty boxes. By @thm-bb2 the number of ways of putting $r$ distinct balls into $k$ identical nonempty boxes is ${r\brace k}$, and so the result holds by the rule of sum.
:::

::: theorem c3-04-034 {"label": "bb7"}
+++ body
Suppose that we have $r$ identical balls and $n$ distinct boxes. The number of ways in which these balls can be put into the boxes is $\binom{r+n-1}r$.
:::

::: aside c3-04-035
+++ body
And what if we have set an upper bound on the number of balls in each box? (By the principle of inclusion and exclusion! See the exercises.)
:::

::: proof c3-04-036 {"of": "thm-bb7"}
+++ body
If the number of balls in box $B_j$ is $x_j$, then the number we want is the number of solutions of the equation $r=x_1+\cdots+x_n$ in whole numbers. But by @thm-arith this number is $\binom{r+n-1}r$.
:::

::: theorem c3-04-037 {"label": "bb8"}
+++ body
Suppose that we have $r$ identical balls and $n$ identical boxes. The number of possible ways of putting these balls into the boxes is $\Pi(r+n,n)$.
:::

::: proof c3-04-038 {"of": "thm-bb8"}
+++ body
For the time being we add $n$ new balls to the balls, and we put the $r+n$ balls into the boxes so that no box is left empty. Now if we take one ball out of each box, we have in effect set aside the $n$ new balls that we had added for the time being, and in this way an empty box, or several, may come about. This makes a one-to-one correspondence between the two kinds of arrangement (to go back, put one ball into each box). But the number of ways in which $r+n$ balls can be put into $n$ identical boxes so that no box is empty is $\Pi(r+n,n)$.
:::

::: aside c3-04-039
+++ body
Go through this proof for $r=8$ and $n=3$.
:::

::: paragraph c3-04-040
+++ text
The above results on these eight questions can be summed up in the following table. (The numbers in square brackets are the answers for $r=8$ balls and $n=4$ boxes.)

| | no box is empty | boxes may be empty |
|:--|:--:|:--:|
| distinct balls, distinct boxes | $n!{r\brace n}$<br>[$40824$] | $n^r$<br>[$65536$] |
| distinct balls, identical boxes | ${r\brace n}$<br>[$1701$] | $\sum_{k=1}^n{r\brace k}$<br>[$2795$] |
| identical balls, distinct boxes | $\binom{r-1}{n-1}$<br>[$35$] | $\binom{r+n-1}r$<br>[$165$] |
| identical balls, identical boxes | $\Pi(r,n)$<br>[$5$] | $\Pi(r+n,n)$<br>[$15$] |

Don't forget that we have not yet defined the Stirling numbers of the first kind. We turn to this matter in the next section.
:::

::: code c3-04-041 {"lang": "python", "runnable": true}
+++ code
from itertools import product
from math import comb, factorial

r, n = 6, 3                                     # r balls and n boxes

def canon(f, balls_same, boxes_same):           # an arrangement with whatever is identical made to look the same
    boxes = [tuple(i for i in range(r) if f[i] == b) for b in range(n)]
    if balls_same: boxes = [len(B) for B in boxes]
    return tuple(sorted(boxes)) if boxes_same else tuple(boxes)

for balls_same in (False, True):
    for boxes_same in (False, True):
        for empty_ok in (False, True):
            seen = {canon(f, balls_same, boxes_same) for f in product(range(n), repeat=r)
                    if empty_ok or len(set(f)) == n}
            print("balls", "same" if balls_same else "distinct", "| boxes", "same" if boxes_same else "distinct",
                  "| empty ok" if empty_ok else "| no empty", "->", len(seen))
:::

::: lab c3-04-042
+++ title
The Eight Questions
+++ body
Choose $r$ and $n$. The lab fills in the above table for your numbers, and for small numbers it also counts every cell by really building all the arrangements. Below the table, a few of the partitions of $r$ into $n$ numbers are written out.
:::

## c3-05 | 3.5 | The Ninth Problem

::: paragraph c3-05-000
+++ text
Now the time has come to introduce the ninth problem. This problem is like the second of the eight questions above:

*In how many ways can* $r$ *distinct balls be put into* $n$ *identical boxes so that no box is empty and the balls inside each box are arranged round a circle?*
:::

::: person c3-05-001
+++ name
James Stirling
+++ latin
James Stirling
+++ years
1692–1770
+++ bio
A Scottish mathematician. Stirling is famous not only for the Stirling numbers of the first and second kinds but also for *his formula*. This formula says that for large $n$ the value of $\bigl(\frac ne\bigr)^n\sqrt{2\pi n}$ is an approximation to $n!$; for example, for $n=10$ its error is less than one per cent.
:::

::: paragraph c3-05-002
+++ text
Allow us to examine a special case as an example.
:::

::: example c3-05-003 {"label": "cycles42"}
+++ body
Write down all the possible ways of putting $4$ distinct balls into $2$ identical boxes so that no box is empty and the balls in each box are arranged round a circle.
+++ sol
We denote the balls by $1$ to $4$, and to show the balls inside a box round a circle we use the notation with brackets that was explained for permutations in Chapter 2. For example, $(1~2~4)$ means that the three balls with numbers $1$, $2$ and $4$ are arranged round a circle in this order, clockwise. In this way the possible cases are:
$$\begin{aligned}&(1)(2~3~4),\quad (2)(1~3~4),\quad (3)(1~2~4),\quad (4)(1~2~3),\\
&(1)(2~4~3),\quad (2)(1~4~3),\quad (3)(1~4~2),\quad (4)(1~3~2),\\
&(1~2)(3~4),\quad (1~3)(2~4),\quad (1~4)(2~3).\end{aligned}$$
So we have $11$ cases. You may have noticed that these are just the permutations of $\{1,2,3,4\}$ which have exactly two cycles in their cycle notation (counting the one-element cycles too)!
:::

::: paragraph c3-05-004
+++ text
First of all, allow us to settle on a notation for the answer to this question.
:::

::: definition c3-05-005 {"label": "stirling1"}
+++ body
Let $r$ and $n$ be natural numbers. We denote the number of partitions of a set with $r$ elements into a union of $n$ nonempty cycles by ${r\brack n}$, and we read it "$r$ cycle $n$". We call these numbers the [Stirling numbers of the first kind]{.gls key=stirling1}. In other words, ${r\brack n}$ is the number of permutations of $r$ numbers that have exactly $n$ cycles.
:::

::: paragraph c3-05-006
+++ text
To determine the value of ${r\brack n}$ we use a recurrence. As we saw earlier, the following two identities can be proved by a simple combinatorial argument:
$$P(r,n)=nP(r-1,n-1)+P(r-1,n),\qquad \binom rn=\binom{r-1}{n-1}+\binom{r-1}n.$$
In a similar way, recurrence relations can be proved that determine ${r\brace n}$ and ${r\brack n}$.
:::

::: theorem c3-05-007 {"label": "stirling2-rec"}
+++ body
Let $r$ and $n$ be natural numbers greater than or equal to $2$. Then
$${r\brace n}={r-1\brace n-1}+n{r-1\brace n}.$$
:::

::: proof c3-05-008 {"of": "thm-stirling2-rec"}
+++ body
We want to put $r$ distinct balls into $n$ identical boxes so that no box is empty. This can be done in ${r\brace n}$ ways. Consider ball number $1$. **Either** this ball has come into a box all alone **or** there is another ball, too, in the box that contains this one. If this ball has come into a box all alone, we must put the rest of the balls into the rest of the boxes so that no box is empty. This can be done in ${r-1\brace n-1}$ ways. And if this ball is not alone in a box, then we must put the rest of the balls into all the boxes (in ${r-1\brace n}$ ways) **and** then put this ball into one of the boxes (in $n$ ways, since by now the boxes are told apart by their contents).
:::

::: aside c3-05-009
+++ body
If, of these $r$ balls, $s$ are distinct and $t$ are identical, how many cases arise?
:::

::: theorem c3-05-010 {"label": "stirling1-rec"}
+++ body
Let $r$ and $n$ be natural numbers greater than or equal to $2$. Then
$${r\brack n}={r-1\brack n-1}+(r-1){r-1\brack n}.$$
:::

::: proof c3-05-011 {"of": "thm-stirling1-rec"}
+++ body
We want to put $r$ distinct balls into $n$ identical boxes so that no box is empty and the balls inside each box are arranged round a circle. This can be done in ${r\brack n}$ ways. Consider ball number $1$. **Either** this ball has come into a box all alone (in ${r-1\brack n-1}$ ways for the rest) **or** there is another ball, too, in the box that contains this one. In the second case we must arrange the rest of the balls round circles in all the boxes (in ${r-1\brack n}$ ways) **and** then place this ball immediately after one of the balls $2$ to $r$, going clockwise (in $r-1$ ways).
:::

::: aside c3-05-012
+++ body
If we are to have at least two balls in each box, how many cases are there? (For arbitrary $n$, this is just the question of the derangements with $n$ cycles; see the exercises of Section 2.5.)
:::

::: paragraph c3-05-013
+++ text
As we saw earlier, the recurrence relation for the $\binom rn$ gives rise to Khayyam's triangle. If we use this same process to build similar triangles by means of other recurrence relations, we can obtain the $P(r,n)$, the ${r\brace n}$ and the ${r\brack n}$. Rows $r=1$ to $6$ of the last two triangles are as follows (the $n$th number of the $r$th row, $1\leqslant n\leqslant r$):

| $r$ | ${r\brace n}$ | ${r\brack n}$ |
|:-:|:--|:--|
| 1 | 1 | 1 |
| 2 | 1, 1 | 1, 1 |
| 3 | 1, 3, 1 | 2, 3, 1 |
| 4 | 1, 7, 6, 1 | 6, 11, 6, 1 |
| 5 | 1, 15, 25, 10, 1 | 24, 50, 35, 10, 1 |
| 6 | 1, 31, 90, 65, 15, 1 | 120, 274, 225, 85, 15, 1 |

To obtain the $n$th number in the $r$th row of the first triangle, we must add the $(n-1)$th number in the $(r-1)$th row to $n$ times the $n$th number in the $(r-1)$th row, and in the second triangle to $r-1$ times it.
:::

::: paragraph c3-05-014
+++ text
With these numbers before us, we can guess some of the values of the ${r\brace n}$. For example, look at the second column: $1, 3, 7, 15, 31$.
:::

::: theorem c3-05-015 {"label": "s2-2"}
+++ body
For every natural number $r\geqslant2$,
$${r\brace 2}=2^{r-1}-1.$$
:::

::: proof c3-05-016 {"of": "thm-s2-2"}
+++ body
We prove the claim by induction on $r$. For $r=2$ the claim holds trivially. Suppose that the claim holds for $r-1$. By @thm-stirling2-rec we have
$${r\brace 2}={r-1\brace 1}+2{r-1\brace 2}=1+2(2^{r-2}-1)=2^{r-1}-1.$$
:::

::: aside c3-05-017
+++ body
Can you determine the value of ${r\brace 3}$ explicitly?
:::

::: paragraph c3-05-018
+++ text
But there is another way, too, of proving this result.
:::

::: proof c3-05-019 {"of": "thm-s2-2"}
+++ heading
Second proof
+++ body
We want to partition the set $X=\{1,\ldots,r\}$ into two nonempty sets. First we choose a nonempty proper subset $A$ (in $2^r-2$ ways, since $A$ must be neither empty nor $X$ itself), and then we partition $X$ as $A\cup A^c$, where $A^c$ is the complement of $A$. Now since the order in which the subsets are written in a partition does not matter (in other words, since the boxes are identical), each partition has been counted twice ($A$ and $A^c$); that is, the number we want is $\frac{2^r-2}2=2^{r-1}-1$.
:::

::: theorem c3-05-020 {"label": "s2-r1"}
+++ body
Let $r$ be a natural number greater than $1$. Then
$${r\brace r-1}=\binom r2.$$
:::

::: proof c3-05-021 {"of": "thm-s2-r1"}
+++ body
We prove the claim by induction on $r$. For $r=2$ the claim holds trivially. Suppose that the claim holds for $r-1$. By @thm-stirling2-rec we have
$${r\brace r-1}={r-1\brace r-2}+(r-1){r-1\brace r-1}=\binom{r-1}2+r-1=\binom r2.$$
:::

::: proof c3-05-022 {"of": "thm-s2-r1"}
+++ heading
Second proof
+++ body
We want to put $r$ distinct balls into $r-1$ identical boxes so that no box is empty. So one of the boxes has two balls and each of the other boxes has one ball. Therefore it is enough to choose the two balls that are together in one box (in $\binom r2$ ways) and to put each of the remaining balls into a box of its own.
:::

::: aside c3-05-023
+++ body
What is ${r\brace r-2}$ equal to? (The answer is in the exercises.)
:::

::: paragraph c3-05-024
+++ text
From the numbers of the second triangle the following three results can be guessed.
:::

::: theorem c3-05-025 {"label": "s1-rr"}
+++ body
Let $r$ be a natural number. Then ${r\brack r}=1$.
:::

::: proof c3-05-026 {"of": "thm-s1-rr"}
+++ body
We want to put $r$ balls into $r$ boxes so that no box is empty. So one ball goes into each box, and as a result it makes no difference whether or not the balls inside a box are arranged round a circle. Hence ${r\brack r}={r\brace r}=1$.
:::

::: theorem c3-05-027 {"label": "s1-r1"}
+++ body
Let $r$ be a natural number. Then ${r\brack 1}=(r-1)!$.
:::

::: proof c3-05-028 {"of": "thm-s1-r1"}
+++ body
We want to arrange $r$ distinct balls round a circle in one box. By @exm-circle this can be done in $(r-1)!$ ways.
:::

::: aside c3-05-029
+++ body
Determine the value of ${r\brack 2}$ explicitly.
:::

::: theorem c3-05-030 {"label": "s1-rr1"}
+++ body
Let $r\geqslant2$ be a natural number. Then
$${r\brack r-1}={r\brace r-1}=\binom r2.$$
:::

::: proof c3-05-031 {"of": "thm-s1-rr1"}
+++ body
We want to put $r$ distinct balls into $r-1$ identical boxes. So one of the boxes contains $2$ balls and each of the others has one ball. In the boxes that contain one ball it makes no difference whether or not the ball inside the box is placed round a circle. On the other hand, by the previous theorem, $2$ balls can be put round a circle in only ${2\brack 1}=1$ way. Therefore ${r\brack r-1}$ is just ${r\brace r-1}$, whose value, as we saw earlier, is $\binom r2$.
:::

::: aside c3-05-032
+++ body
Prove this result by induction.
:::

::: paragraph c3-05-033
+++ text
The Stirling numbers turn up in many counting problems, and, just as with the binomial coefficients, a variety of identities can be proved about them. Here we mention a few of them. Before that, allow us to look at a simple definition together.
:::

::: definition c3-05-034 {"label": "factorial-power"}
+++ body
Let $r$ be a natural number. We call the polynomial $x(x-1)\cdots(x-(r-1))$ the [falling factorial power]{.gls key=falling-factorial} of the variable $x$ and denote it by $x^{\underline r}$. We also call $x(x+1)\cdots(x+(r-1))$ the *rising factorial power* of the variable $x$ and denote it by $x^{\overline r}$.
:::

::: paragraph c3-05-035
+++ text
Note that for a natural number $x=n$ we have $n^{\underline r}=P(n,r)$. The notation $x^{\underline r}$ was made popular by Donald Knuth; in other books the notations $(x)_r$ and $x^{(r)}$ are also seen.
:::

::: example c3-05-036 {"label": "factorial-powers"}
+++ body
Write down the first six falling and rising factorial powers of the variable $x$.
+++ sol
For the falling factorial powers we have
$$\begin{aligned}x^{\underline 1}&=x,\qquad x^{\underline 2}=x^2-x,\qquad x^{\underline 3}=x^3-3x^2+2x,\qquad x^{\underline 4}=x^4-6x^3+11x^2-6x,\\
x^{\underline 5}&=x^5-10x^4+35x^3-50x^2+24x,\\
x^{\underline 6}&=x^6-15x^5+85x^4-225x^3+274x^2-120x.\end{aligned}$$
Likewise, for the rising factorial powers we have
$$\begin{aligned}x^{\overline 1}&=x,\qquad x^{\overline 2}=x^2+x,\qquad x^{\overline 3}=x^3+3x^2+2x,\qquad x^{\overline 4}=x^4+6x^3+11x^2+6x,\\
x^{\overline 5}&=x^5+10x^4+35x^3+50x^2+24x,\\
x^{\overline 6}&=x^6+15x^5+85x^4+225x^3+274x^2+120x.\end{aligned}$$
:::

::: aside c3-05-037
+++ body
Before you read on, try to guess a result! (Compare the coefficients with the second triangle.)
:::

::: paragraph c3-05-038
+++ text
The results you have guessed are perfectly right! We prove them this very moment.
:::

::: theorem c3-05-039 {"label": "neg-power"}
+++ body
Let $r$ be a natural number. Then
$$(-x)^{\underline r}=(-1)^rx^{\overline r},\qquad (-x)^{\overline r}=(-1)^rx^{\underline r}.$$
:::

::: proof c3-05-040 {"of": "thm-neg-power"}
+++ body
We have
$$(-x)^{\underline r}=(-x)(-x-1)\cdots(-x-(r-1))=(-1)^rx(x+1)\cdots(x+(r-1))=(-1)^rx^{\overline r}.$$
The second equality is obtained in just the same way (or by putting $-x$ in place of $x$ in the first equality).
:::

::: theorem c3-05-041 {"label": "rising"}
+++ body
Let $r$ be a natural number. Then
$$x^{\overline r}=\sum_{k=1}^r{r\brack k}x^k,\qquad x^{\underline r}=\sum_{k=1}^r(-1)^{r-k}{r\brack k}x^k.$$
:::

::: proof c3-05-042 {"of": "thm-rising"}
+++ body
It is enough to prove the first claim; the second follows on putting $-x$ in place of $x$ and using the previous theorem. We proceed by induction on $r$. Clearly the claim holds for $r=1$. Suppose that the claim holds for $r-1$. We have
$$\begin{aligned}x^{\overline r}&=x^{\overline{r-1}}\bigl(x+(r-1)\bigr)=\sum_{k=1}^{r-1}{r-1\brack k}x^{k+1}+\sum_{k=1}^{r-1}(r-1){r-1\brack k}x^k\\
&=\sum_{k=2}^{r}{r-1\brack k-1}x^k+\sum_{k=1}^{r-1}(r-1){r-1\brack k}x^k=\sum_{k=1}^r\Bigl({r-1\brack k-1}+(r-1){r-1\brack k}\Bigr)x^k=\sum_{k=1}^r{r\brack k}x^k,\end{aligned}$$
where we have agreed that ${r-1\brack 0}={r-1\brack r}=0$, and in the last equality we have used @thm-stirling1-rec (for $k=1$ and $k=r$ the two sides are $(r-1)!$ and $1$ respectively).
:::

::: aside c3-05-043
+++ body
There must be another way, so that one can escape from this long proof. Do you know a combinatorial trick for proving this result?
+++ more_label
A combinatorial proof
+++ more
For a natural number $x=n$, consider the permutations of $\{1,\ldots,r\}$ in which each cycle has been painted in one of $n$ colours. Their number is $\sum_k{r\brack k}n^k$. On the other hand, such a permutation can be built by adding the numbers $1$, $2$, $\ldots$, $r$ one at a time: the number $i$ **either** starts a new cycle in one of the $n$ colours **or** sits immediately after one of the $i-1$ earlier numbers in its cycle; so it has $n+i-1$ choices, and the total number is $n(n+1)\cdots(n+r-1)=n^{\overline r}$. Two polynomials that are equal at infinitely many points are equal.
:::

::: paragraph c3-05-044
+++ text
The question arises what part the Stirling numbers of the second kind play in all this. See the following example.
:::

::: example c3-05-045 {"label": "powers-falling"}
+++ body
Write the first six ordinary powers of the variable $x$ in terms of its falling factorial powers.
+++ sol
We have $x=x^{\underline 1}$, $x^2=x^{\underline 2}+x=x^{\underline 2}+x^{\underline 1}$ and
$$\begin{aligned}x^3&=x^{\underline 3}+3x^2-2x=x^{\underline 3}+3(x^{\underline 2}+x^{\underline 1})-2x^{\underline 1}=x^{\underline 3}+3x^{\underline 2}+x^{\underline 1},\\
x^4&=x^{\underline 4}+6x^3-11x^2+6x=x^{\underline 4}+6x^{\underline 3}+7x^{\underline 2}+x^{\underline 1},\\
x^5&=x^{\underline 5}+10x^{\underline 4}+25x^{\underline 3}+15x^{\underline 2}+x^{\underline 1},\\
x^6&=x^{\underline 6}+15x^{\underline 5}+65x^{\underline 4}+90x^{\underline 3}+31x^{\underline 2}+x^{\underline 1}.\end{aligned}$$
(In each line we have replaced the lower powers from the previous lines.)
:::

::: aside c3-05-046
+++ body
The examples we give are there so that you can guess the results that come after them. Be sure to do so.
:::

::: paragraph c3-05-047
+++ text
Right again! See the next result.
:::

::: theorem c3-05-048 {"label": "stir"}
+++ body
Let $r$ be a natural number. Then
$$x^r=\sum_{k=1}^r{r\brace k}x^{\underline k}.$$
:::

::: proof c3-05-049 {"of": "thm-stir"}
+++ body
We proceed by induction on $r$. Clearly the claim holds for $r=1$. Suppose that the claim holds for $r-1$. We have $x^{\underline k}(x-k)=x^{\underline{k+1}}$, and therefore $x^{\underline k}\,x=x^{\underline{k+1}}+kx^{\underline k}$. Hence
$$\begin{aligned}x^r&=x^{r-1}x=\sum_{k=1}^{r-1}{r-1\brace k}\bigl(x^{\underline{k+1}}+kx^{\underline k}\bigr)=\sum_{k=2}^{r}{r-1\brace k-1}x^{\underline k}+\sum_{k=1}^{r-1}k{r-1\brace k}x^{\underline k}\\
&=\sum_{k=1}^r\Bigl({r-1\brace k-1}+k{r-1\brace k}\Bigr)x^{\underline k}=\sum_{k=1}^r{r\brace k}x^{\underline k},\end{aligned}$$
where ${r-1\brace 0}={r-1\brace r}=0$, and in the last equality we have used @thm-stirling2-rec.
:::

::: aside c3-05-050
+++ body
Hands up, everyone who knows the combinatorial proof of this theorem! ✋ (Hint: for a natural number $x=n$, $n^r$ is the number of functions from a set with $r$ elements to a set with $n$ elements. Sort the functions by the size of their range; the last exercise but one of this chapter is just this.)
:::

::: paragraph c3-05-051
+++ text
Other identities, too, can be obtained in which the Stirling numbers appear. We have left you a few things in the exercises. The following program builds both triangles and tests the theorem on the rising factorial powers by really multiplying polynomials.
:::

::: code c3-05-052 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations

N = 8
S2 = [[0] * (N + 1) for _ in range(N + 1)]; S2[0][0] = 1
S1 = [[0] * (N + 1) for _ in range(N + 1)]; S1[0][0] = 1
for r in range(1, N + 1):
    for n in range(1, r + 1):
        S2[r][n] = S2[r-1][n-1] + n * S2[r-1][n]
        S1[r][n] = S1[r-1][n-1] + (r - 1) * S1[r-1][n]
for r in range(1, 7):
    print(r, S2[r][1:r+1], S1[r][1:r+1])

def poly_mul(a, b):                      # the product of two polynomials (lists of coefficients from the power 0 up)
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

rising = [1]
for r in range(1, N + 1):
    rising = poly_mul(rising, [r - 1, 1])        # multiply by (x + r - 1)
    assert rising[1:] == S1[r][1:r+1]
print("x^(rising r) = sum [r k] x^k  checked up to r =", N)

def cycles(p):
    seen, c = set(), 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
            while i not in seen: seen.add(i); i = p[i]
    return c
r = 6
print("permutations of 6 by number of cycles:", [sum(cycles(p) == k for p in permutations(range(r))) for k in range(1, r + 1)])
:::

## c3-06 | 3.6 | Exercises

::: paragraph c3-06-000
+++ text
The exercises of this chapter come in five groups. The exercises that carry the label *new* were added in the 2026 edition, and wherever the statement of an exercise was wrong in the earlier editions, we have mentioned its correction in the hints to that exercise. For the exercises that have a numerical answer we have asked for a numerical instance, so that you can test your answer; but find the general formula too!
:::

::: heading c3-06-001
+++ title
The principle of inclusion and exclusion
:::

::: exercise c3-06-002 {"tags": ["pure"]}
+++ body
Prove the principle of inclusion and exclusion by using induction.
+++ hints
Assuming that the claim is true for $n-1$ sets, write $\bigcup_{i=1}^nA_i=\bigl(\bigcup_{i=1}^{n-1}A_i\bigr)\cup A_n$ by means of the case of two sets, and note that $\bigl(\bigcup_{i=1}^{n-1}A_i\bigr)\cap A_n=\bigcup_{i=1}^{n-1}(A_i\cap A_n)$.
:::

::: exercise c3-06-003 {"tags": ["pure"]}
+++ body
Let $A_1$, $\ldots$, $A_n$ be arbitrary finite sets and $S_k=\sum_{i_1<\cdots<i_k}|A_{i_1}\cap\cdots\cap A_{i_k}|$. Using the principle of inclusion and exclusion, prove that the number of elements of $\bigcup_{i=1}^nA_i$ that belong to *exactly* $m$ of the sets $A_1$, $\ldots$, $A_n$ is
$$\sum_{k=m}^n(-1)^{k-m}\binom kmS_k.$$
+++ hints
As in the proof of @thm-pie: how many times is an element that lies in exactly $r$ of the sets counted on the right-hand side? Show that $\sum_{k=m}^r(-1)^{k-m}\binom km\binom rk$ is $1$ for $r=m$ and $0$ for $r>m$ (use @thm-trinomial).
:::

::: exercise c3-06-004 {"answer": "1484", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $n$ and $k$ be natural numbers. How many solutions does the equation $n=x_1+\cdots+x_k$ have in natural numbers with $x_1\leqslant6$, $x_2\leqslant7$ and $x_3\geqslant4$? What about the solutions in whole numbers?
+++ hints
First get rid of the condition $x_3\geqslant4$ by putting $y_3=x_3-3$. Then let $A_1$ be the set of the solutions with $x_1\geqslant7$, and $A_2$ the set of those with $x_2\geqslant8$.
+++ prompt
The number of solutions in natural numbers for $n=20$ and $k=5$:
:::

::: exercise c3-06-005 {"answer": "617", "tol": "0", "tags": ["pure", "code"]}
+++ body
We have an $n\times m$ rectangle made up of $nm$ squares, and we have placed it in the coordinate plane so that its bottom left corner is at the origin. We call this point $A$, and the point at the top right corner of the rectangle $B$. Suppose that, of the line segments joining the points with integer coordinates, three have been rubbed out: the one that joins $(1,1)$ to $(1,2)$, the one that joins $(1,4)$ to $(2,4)$ and the one that joins $(2,5)$ to $(2,6)$. How many paths are there now from $A$ to $B$ that have the shortest possible length?
+++ hints
Let $A_i$ be the set of the shortest paths that pass along the $i$th segment. A path that passes along the segment $(1,1)\to(1,2)$ is made of two parts: a path from $(0,0)$ to $(1,1)$ **and** a path from $(1,2)$ to $B$. Which two or three of the segments can one path run along?
---
For a $6\times6$ rectangle (that is, $B=(6,6)$) the total number of paths is $\binom{12}6=924$.
+++ prompt
The number of paths when $B=(6,6)$:
:::

::: aside c3-06-006
+++ body
If we remove a few points instead of removing segments, what is the number we want?
:::

::: exercise c3-06-007 {"answer": "228571", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many natural numbers less than or equal to $10^6$ are divisible by none of the numbers $2$, $3$, $5$ and $7$? Compare the answer with $10^6\cdot\frac12\cdot\frac23\cdot\frac45\cdot\frac67$, and explain why these two are nearly equal but not exactly equal.
:::

::: exercise c3-06-008 {"answer": "1806", "tol": "0", "tags": ["omath", "new"]}
+++ body
In how many ways can $7$ different presents be shared out among $3$ children so that each child gets at least one present?
+++ hints
See @thm-surjections.
:::

::: exercise c3-06-009 {"answer": "74460", "tol": "0", "tags": ["cs", "code", "new"]}
+++ body
How many strings of $6$ digits are there (with the digits $0$ to $9$, zero being allowed at the beginning) in which each of the digits $1$, $2$ and $3$ appears at least once? (Questions of this sort come up in counting the passwords that "must contain a capital letter, a digit and a symbol".)
+++ hints
$A_i$: the strings that do not have the digit $i$. $|A_i|=9^6$, $|A_i\cap A_j|=8^6$ and $|A_1\cap A_2\cap A_3|=7^6$.
:::

::: heading c3-06-010
+++ title
Permutations and couples
:::

::: exercise c3-06-011 {"answer": "32", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $n\geqslant r\geqslant k\geqslant0$ and $r\geqslant1$. An $r$-*permutation* of $\{1,\ldots,n\}$ is a sequence $a_1a_2\ldots a_r$ of distinct numbers from this set, and we say that the number $a_i$ is in its own place if $a_i=i$. We denote the number of $r$-permutations in which exactly $k$ numbers are in their own places by $D(n,r,k)$. Prove that
$$D(n,r,k)=\frac{\binom rk}{(n-r)!}\sum_{i=0}^{r-k}(-1)^i\binom{r-k}i(n-k-i)!.$$
Find the value of $D(5,3,k)$ for $k=0,1,2,3$.
+++ hints
First choose the $k$ numbers that are in their own places. Then, by the principle of inclusion and exclusion, count the $(r-k)$-permutations of the rest in which no number is in its own place; the number of $(r-k)$-permutations of $n-k$ numbers in which $i$ given places are fixed is $\frac{(n-k-i)!}{(n-r)!}$.
---
For $k=0,1,2,3$ the value of $D(5,3,k)$ is $32$, $21$, $6$ and $1$. (Their sum is $60=P(5,3)$.)
+++ prompt
The value of $D(5,3,0)$:
:::

::: exercise c3-06-012 {"tags": ["pure"]}
+++ body
If $D(n,r,k)$ is as defined in the previous exercise, prove that
$$\begin{aligned}D(n,r,k)&=\binom rkD(n-k,r-k,0),\\
D(n,r,k)&=D(n-1,r-1,k-1)+(n-1)D(n-1,r-1,k)+(r-1)\bigl(D(n-2,r-2,k)-D(n-2,r-2,k-1)\bigr),\end{aligned}$$
where we define $D(n,r,-1)$ to be $0$.
:::

::: exercise c3-06-013 {"tags": ["pure", "code"]}
+++ body
With the same assumptions, prove that
$$D(n,n,k)=nD(n-1,n-1,k)+(-1)^{n-k}\binom nk,\qquad \binom ktD(n,r,k)=\binom rtD(n-t,r-t,k-t)$$
where $t\geqslant0$. Show also that if $r<n$, then $D(n,r,k)=rD(n-1,r-1,k)+D(n-1,r,k)$. Prove, moreover, that
$$D(n,n-r,0)=\frac1{r!}\sum_{i=0}^r\binom riD_{n-i},$$
where $D_m=D(m,m,0)$ is the number of derangements and $D_0=1$.
+++ hints
(2026 edition) In the earlier editions the last identity appeared without the coefficient $\frac1{r!}$. For $n=3$ and $r=2$ the left-hand side is $D(3,1,0)=2$, whereas $\sum_i\binom2iD_{3-i}=2+2+0=4$.
---
For the last identity: turn an $(n-r)$-permutation without fixed points into a full permutation by arranging the $r$ remaining numbers in the $r$ empty places ($r!$ ways), and count the resulting permutations by the number of their fixed points in those last $r$ places.
:::

::: exercise c3-06-014 {"answer": "25", "tol": "0", "tags": ["pure", "omath"]}
+++ body
We write the numbers $1$, $\ldots$, $m$ in order round a circle, clockwise. For $0<k\leqslant\lfloor\frac m2\rfloor$ let $\alpha(k)$ be the number of $k$-element subsets of $\{1,\ldots,m\}$ no two elements of which stand next to each other round the circle. For example, if $m=10$ and $k=4$, then $\{1,3,6,9\}$ and $\{3,5,8,10\}$ are taken into account in our counting, whereas $\{1,6,8,10\}$ and $\{2,6,7,9\}$ must not be counted. Prove that
$$\alpha(k)=\frac mk\binom{m-k-1}{k-1}.$$
(We saw this same question in the exercises of Chapter 2, for the case in which the numbers stand in a row.)
+++ hints
Count the pairs (a subset, one of its elements) twice. If the marked element is $j$, "open up" the circle at $j$.
+++ prompt
The value of $\alpha(4)$ for $m=10$:
:::

::: exercise c3-06-015 {"answer": "240", "tol": "0", "tags": ["pure", "code"]}
+++ body
In how many ways can $n$ married couples be put in a queue so that no husband and wife are next to each other? (This time we do not have the condition that women and men alternate.)
+++ hints
$A_i$: the queues in which the $i$th couple are side by side. If $k$ given couples are side by side, each of them is a block that can be arranged in $2$ ways: $|A_{i_1}\cap\cdots\cap A_{i_k}|=2^k(2n-k)!$.
+++ prompt
For $3$ couples:
:::

::: exercise c3-06-016 {"answer": "15744", "tol": "0", "tags": ["pure", "code"]}
+++ body
In how many ways can $n$ married couples be put in a queue so that *exactly* $k$ husbands and wives are next to each other?
+++ hints
Use the previous exercise and the exercise about "exactly $m$ sets": the answer is $\sum_{j=k}^n(-1)^{j-k}\binom jk\binom nj2^j(2n-j)!$.
+++ prompt
For $4$ couples and $k=1$:
:::

::: exercise c3-06-017 {"answer": "1920", "tol": "0", "tags": ["pure", "code"]}
+++ body
In how many ways can $n\geqslant2$ married couples be seated round a circular table (without the condition of alternating) so that exactly $k$ husbands and wives are next to each other? (Regard seatings that are turned into each other by rotating the table as the same.)
+++ hints
As in the case of the queue, with the difference that $2n-j$ "people" have $(2n-j-1)!$ arrangements round the table.
+++ prompt
For $4$ couples and $k=1$:
:::

::: exercise c3-06-018 {"answer": "81", "tol": "0", "tags": ["pure", "omath"]}
+++ body
$n$ boys and their fathers and mothers are present in a company. In how many ways can these $3n$ people be divided into $n$ groups of $3$ so that in each group we have one boy, one man and one woman, but no boy is in the same group as his own father or his own mother?
+++ hints
Each group is determined by its boy. To each boy assign a man and a woman: two permutations, neither of which has a fixed point.
+++ prompt
For $n=4$:
:::

::: exercise c3-06-019 {"answer": "25762", "tol": "0", "tags": ["pure", "omath", "code"]}
+++ body
We have three black balls, four red balls and five white balls (balls of the same colour are identical). In how many ways can they be put side by side in a row so that there is no colour whose balls all come one after another? (So, for example, we may have two or three red balls next to one another, but all four must not be consecutive.)
+++ hints
$A_B$: the rows in which the black balls all come one after another; take them as one "big ball": $|A_B|=\frac{10!}{1!\,4!\,5!}$.
:::

::: aside c3-06-020
+++ body
Generalise this problem.
:::

::: exercise c3-06-021 {"answer": "2119", "tol": "0", "tags": ["pure"]}
+++ body
Let $T_n$ be the number of permutations of the numbers $1$, $\ldots$, $n$ in which, for no $k=1,\ldots,n-1$, the number $k+1$ comes immediately after $k$. Prove that $T_n=D_n+D_{n-1}$.
+++ hints
By the principle of inclusion and exclusion: if $j$ given pairs "$k$ and immediately $k+1$" are respected, the numbers are divided into $n-j$ blocks; so $T_n=\sum_j(-1)^j\binom{n-1}j(n-j)!$. Compare this with @thm-derange-explicit.
+++ prompt
The value of $T_7$:
:::

::: exercise c3-06-022 {"answer": "426", "tol": "0", "tags": ["pure"]}
+++ body
Let $n$ and $m$ be natural numbers with $m<n$. Find the number of permutations $a_1\ldots a_n$ of the numbers $1$, $\ldots$, $n$ with $\{a_1,\ldots,a_m\}=\{1,\ldots,m\}$. Find also the number of permutations in which $a_i\neq i$ for all $i\leqslant m$.
+++ hints
(2026 edition) The first part is simple: $m!\,(n-m)!$. In the earlier editions this exercise appeared with the hint "use the number of derangements", which belongs to the second part, and we have added that part: $\sum_{i=0}^m(-1)^i\binom mi(n-i)!$.
+++ prompt
The answer to the second part for $n=6$ and $m=3$:
:::

::: exercise c3-06-023 {"tags": ["omath"]}
+++ body
We call a permutation $a_1\ldots a_{2n}$ of the numbers $1$, $\ldots$, $2n$ *good* if for at least one $i\in\{1,2,\ldots,2n-1\}$ we have $|a_i-a_{i+1}|=n$. Show that for every $n$ there are more good permutations than permutations that are not good. (International Mathematical Olympiad, 1989)
+++ hints
Take the numbers $k$ and $k+n$ as a "couple". $A_k$: the permutations in which the $k$th couple are side by side. Show that $|\bigcup A_k|\geqslant\sum|A_k|-\sum|A_k\cap A_j|$ (Bonferroni's inequality) and that this number is greater than $\frac{(2n)!}2$.
:::

::: exercise c3-06-024 {"answer": "135", "tol": "0", "tags": ["omath", "new"]}
+++ body
We put $6$ letters at random into $6$ addressed envelopes. In how many ways can it happen that *exactly* $2$ letters go into the right envelopes?
+++ hints
Choose the two letters that are right **and** arrange the rest in a derangement.
:::

::: heading c3-06-025
+++ title
Arithmetic functions
:::

::: exercise c3-06-026 {"answer": "265", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $T_n$ be the number of $n\times n$ matrices with entries $0$ and $1$ in which $1$ appears at least once in each row and each column. Prove that
$$T_n=\sum_{k=0}^n(-1)^k\binom nk(2^{n-k}-1)^n.$$
+++ hints
First satisfy only the condition on the rows: each row has $2^n-1$ cases. Then apply the principle of inclusion and exclusion with $A_j$: "column $j$ is all zero".
+++ prompt
The value of $T_3$:
:::

::: exercise c3-06-027 {"tags": ["pure"]}
+++ body
Let $m$ and $n$ be natural numbers and $d=\gcd(m,n)$. Prove that $\varphi(mn)\varphi(d)=\varphi(m)\varphi(n)d$.
+++ hints
Use @thm-phi: the prime factors of $mn$ are exactly the prime factors of $m$ or of $n$, and those that belong to both are just the prime factors of $d$.
:::

::: exercise c3-06-028 {"tags": ["pure"]}
+++ body
Prove that $\varphi(m)$ is even for every $m\geqslant3$.
+++ hints
Pair off the numbers coprime to $m$: $k\leftrightarrow m-k$. Is it possible that $k=m-k$?
:::

::: exercise c3-06-029 {"answer": "6", "tol": "0", "tags": ["pure", "code"]}
+++ body
Show that there is no number $m$ with $\varphi(m)=14$. Find all the solutions of the equation $\varphi(x)=12$.
+++ hints
(2026 edition) In the earlier editions we had asked for "a necessary and sufficient condition for the equation $\varphi(x)=k$ to have a solution" to be stated and proved. No such simple condition is known, and in its place we have put the above question.
---
If $p$ is a prime number and $p|x$, then $(p-1)|\varphi(x)$. So if $\varphi(x)=14$, then $p-1\in\{1,2,7,14\}$, that is, $p\in\{2,3\}$ (since $8$ and $15$ are not prime). But $\varphi(2^a3^b)$ is not divisible by $7$. For $12$, the solutions are six numbers.
+++ prompt
The number of solutions of $\varphi(x)=12$:
:::

::: exercise c3-06-030 {"answer": "4020", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let the sequence $\{a_n\}$ be determined by the relation $\sum_{d|n}a_d=2^n$. Prove that $n|a_n$.
+++ hints
By the Möbius inversion formula $a_n=\sum_{d|n}\mu(\frac nd)2^d$. In @exm-necklace we saw that this number is equal to $nM(n)$.
+++ prompt
The value of $a_{12}$ (the number of aperiodic binary strings of 12 digits):
:::

::: exercise c3-06-031 {"answer": "400", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many natural numbers less than or equal to $1000$ are coprime to $1000$?
:::

::: exercise c3-06-032 {"answer": "3044", "tol": "0", "tags": ["research", "code", "new"]}
+++ body
Compute the value of $\Phi(N)=\sum_{k=1}^N\varphi(k)$ for $N=100$. Prove that $2\Phi(N)-1$ is the number of pairs $(a,b)$ with $1\leqslant a,b\leqslant N$ and $\gcd(a,b)=1$, and show by the Möbius inversion formula that this number is equal to $\sum_{d=1}^N\mu(d)\lfloor\frac Nd\rfloor^2$. Conclude that the probability that two random numbers are coprime tends to $\frac6{\pi^2}\approx0.608$. (For the last part you need Euler's result that $\sum_{d\geqslant1}\frac1{d^2}=\frac{\pi^2}6$.)
+++ prompt
The value of $\Phi(100)$:
:::

::: exercise c3-06-033 {"answer": "130", "tol": "0", "tags": ["pure", "code", "new"]}
+++ body
By the argument of @exm-necklace, prove that the number of necklaces of $m$ beads with $k$ colours (up to rotation) is $\frac1m\sum_{d|m}\varphi(\frac md)k^d$.
+++ prompt
The number of necklaces of 6 beads with 3 colours:
:::

::: heading c3-06-034
+++ title
Balls, boxes and bounds
:::

::: exercise c3-06-035 {"answer": "27", "tol": "0", "tags": ["pure", "code"]}
+++ body
Let $k$, $n$ and $r$ be natural numbers. Prove that the number of solutions of the equation $x_1+\cdots+x_n=r$ in whole numbers in which the $x_i$ are at most $k$ is
$$\sum_{i\geqslant0}(-1)^i\binom ni\binom{r-(k+1)i+n-1}{n-1}.$$
Prove also that the number of solutions in natural numbers with the same condition is $\sum_{i\geqslant0}(-1)^i\binom ni\binom{r-ki-1}{n-1}$. (The sums are over those $i$ for which the top of the binomial coefficient is nonnegative.) This is the answer to the very question we raised in Section 2.4 about the florist's shop and "at most three flowers".
+++ hints
$A_j$: the solutions with $x_j\geqslant k+1$. With $y_j=x_j-(k+1)$, find the value of $|A_{j_1}\cap\cdots\cap A_{j_i}|$ from @thm-arith.
+++ prompt
The number of ways of getting the sum $10$ by throwing three dice (the dice are distinct):
:::

::: exercise c3-06-036 {"answer": "203", "tol": "0", "tags": ["pure", "new"]}
+++ body
The *Bell number* $B_n$ is the total number of partitions of a set with $n$ elements: $B_n=\sum_{k=0}^n{n\brace k}$. Prove that $B_{n+1}=\sum_{k=0}^n\binom nkB_k$.
+++ hints
Consider the element $n+1$. How many other elements are in the same block with it?
+++ prompt
The value of $B_6$:
:::

::: exercise c3-06-037 {"answer": "204226", "tol": "0", "tags": ["algorithm", "oinf", "code", "new"]}
+++ body
The *number of partitions* $p(r)$ of the natural number $r$ is the number of ways of writing $r$ as a sum of natural numbers in which the order does not matter; that is, $p(r)=\sum_{n=1}^r\Pi(r,n)$. Using @thm-partition-rec and dynamic programming (keeping the earlier values in a table), write an algorithm that computes $p(r)$. How does the running time of your algorithm grow in terms of $r$?
+++ hints
Build an $(r+1)\times(r+1)$ table of the values $\Pi(i,j)$. To compute each cell you need to add up $O(r)$ earlier cells; by keeping the partial sums $\sum_{k\leqslant j}\Pi(i,k)$ you can bring this down to $O(1)$.
+++ prompt
The value of $p(50)$:
:::

::: heading c3-06-038
+++ title
The Stirling numbers
:::

::: exercise c3-06-039 {"tags": ["pure"]}
+++ body
Prove that ${r\brace 3}=\frac12(3^{r-1}+1)-2^{r-1}$.
:::

::: exercise c3-06-040 {"tags": ["pure"]}
+++ body
Prove that ${r\brace r-2}=\binom r3+3\binom r4$.
+++ hints
In a partition of $r$ elements into $r-2$ blocks we have either one block of three or two blocks of two.
:::

::: exercise c3-06-041 {"tags": ["pure"]}
+++ body
Prove that $\sum_{k=0}^{n-1}(-1)^k\binom{n-1}k(n-1-k)^n=(n-1)!\binom n2$.
+++ hints
The left-hand side is the number of onto functions from a set with $n$ elements to an $(n-1)$-element set. Solve this problem by two methods: by using induction and by using a combinatorial argument.
:::

::: exercise c3-06-042 {"tags": ["pure"]}
+++ body
Prove that
$$\sum_{k=0}^{n-2}(-1)^k\binom{n-2}k(n-2-k)^n=(n-2)!\left(\binom n3+3\binom n4\right).$$
Can you give a similar identity for $n-3$?
:::

::: exercise c3-06-043 {"tags": ["pure"]}
+++ body
Prove that ${r\brack 2}=(r-1)!\left(1+\frac12+\cdots+\frac1{r-1}\right)$.
+++ hints
Use @thm-stirling1-rec and induction, or: in a permutation with two cycles, how many elements does the cycle that contains $r$ have?
:::

::: exercise c3-06-044 {"tags": ["pure"]}
+++ body
Prove that ${r\brack r-2}=\frac1{24}r(r-1)(r-2)(3r-1)$.
:::

::: exercise c3-06-045 {"tags": ["pure"]}
+++ body
Prove that $\sum_{n=0}^r{r\brack n}=r!$.
+++ hints
Put $x=1$ in @thm-rising. Or without any computation: how many cycles does each permutation have?
:::

::: exercise c3-06-046 {"tags": ["pure", "code"]}
+++ body
Prove that
$$\sum_{i=1}^m i^r=\sum_{n=1}^r{r\brace n}\binom{m+1}{n+1}n!$$
and write out the identities that result for $r=4,5$.
+++ hints
Write @thm-stir with $x=i$, and use @thm-hockey for $\sum_i i^{\underline n}=n!\sum_i\binom in$.
:::

::: exercise c3-06-047 {"tags": ["pure"]}
+++ body
Find the value of $\sum_{n=0}^r(-1)^n{r\brack n}$.
+++ hints
Put $x=-1$ in @thm-rising.
---
For $r\geqslant2$ the answer is $0$ (and for $r=1$ it is $-1$).
:::

::: exercise c3-06-048 {"tags": ["pure", "research"]}
+++ body
Prove that
$$F(r)=\sum_{n=0}^r(-1)^n{r\brack n}f(n)\quad\text{for every } r$$
if and only if
$$f(r)=\sum_{n=0}^r(-1)^n{r\brace n}F(n)\quad\text{for every } r.$$
(This result can be regarded as a kind of inversion formula.)
+++ hints
You must show that the matrices $\bigl((-1)^n{r\brack n}\bigr)$ and $\bigl((-1)^n{r\brace n}\bigr)$ are inverses of each other. Combine @thm-rising and @thm-stir: $x^r=\sum_k{r\brace k}x^{\underline k}=\sum_k{r\brace k}\sum_j(-1)^{k-j}{k\brack j}x^j$.
:::

::: exercise c3-06-049 {"tags": ["pure"]}
+++ body
Let $p$ be a prime number. Prove that ${p\brace k}\equiv{p\brack k}\equiv0\pmod p$ for every $1<k<p$.
+++ hints
For ${p\brace k}$: the group of rotations of $\{1,\ldots,p\}$ acts on the partitions. For ${p\brack k}$: compare @thm-rising with $x^{\overline p}\equiv x^p-x\pmod p$ (why is this congruence true?).
:::

::: exercise c3-06-050 {"tags": ["pure"]}
+++ body
Let $p$ be a prime number. Prove that ${p-1\brack k}\equiv1\pmod p$ for every $1\leqslant k\leqslant p-1$.
+++ hints
(2026 edition) In the earlier editions the range of $k$ was written up to $p$; but ${p-1\brack p}=0$.
---
$x^{\overline{p-1}}=\frac{x^{\overline p}}{x+p-1}\equiv\frac{x^p-x}{x-1}=x+x^2+\cdots+x^{p-1}\pmod p$.
:::

::: exercise c3-06-051 {"tags": ["pure"]}
+++ body
Let $p$ be an odd prime number. Prove that ${2p-2\brace p}\equiv{2p-2\brack p}\equiv0\pmod p$. Prove also that if $p>3$, then ${p\brack 2}\equiv0\pmod{p^2}$.
+++ hints
(2026 edition) We have added the condition that $p$ is odd: for $p=2$ both numbers are equal to $1$.
---
For the second part use the exercise on ${r\brack 2}$; the claim is equivalent to *Wolstenholme's theorem*: the numerator of the fraction $1+\frac12+\cdots+\frac1{p-1}$ is divisible by $p^2$.
:::

::: exercise c3-06-052 {"tags": ["pure"]}
+++ body
Let $r$ and $n$ be natural numbers and $X=\{1,\ldots,n\}$. Prove that
$$n^r=\sum_{\varnothing\neq A\subseteq X}|A|!{r\brace |A|}=\sum_{k=1}^r\binom nkk!{r\brace k}=\sum_{k=1}^r{r\brace k}n^{\underline k}$$
and deduce @thm-stir from it.
+++ hints
Consider the set of all functions from a set with $r$ elements to $X$, and call the range of such a function $A$. For the final conclusion: two polynomials in $x$ that are equal at all natural numbers are equal.
:::

::: exercise c3-06-053 {"tags": ["pure"]}
+++ body
Prove that
$${r+1\brace n}=\sum_{k=0}^r\binom rk{k\brace n-1}.$$
+++ hints
Consider the element $r+1$. If the block that contains it has $r-k$ other elements, the $k$ remaining elements must be partitioned into $n-1$ blocks.
:::

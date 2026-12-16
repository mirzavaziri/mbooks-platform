# Chapter 2 · Or, And

## c2-04 | 2.4 | Nobody Sits in Their Own Place

::: quote c2-04-000
+++ years
1916–2006
+++ text
Don't just read it; fight it! Ask your own questions, look for your own examples, discover your own proofs. Is the hypothesis necessary? Is the converse true? What happens in the classical special case? What about the degenerate cases? Where does the proof use the hypothesis?
+++ author
Paul Richard Halmos
:::

::: paragraph c2-04-001
+++ text
In this section we try out various examples that are solved with the help of the principle of induction, the rule of sum and the rule of product. We intend to throw all the provisions we have gathered into the battle with a problem at one go. We begin with simpler examples and gradually put more complicated ones to the test.
:::

::: example c2-04-002 {"label": "no-two-heads"}
+++ body
We have $n$ identical coins. Each coin has a head and a tail. We want to put these $n$ coins side by side in a row in such a way that no two heads are next to each other. In how many ways can this be done?
+++ sol
If we denote tails by $0$ and heads by $1$, then we want to find the number of $n$-digit codes with the digits $0$ and $1$ in which no two neighbouring digits are both $1$. For the first $4$ values of $n$ the possibilities are
$$\begin{aligned}&0,\ 1\\&00,\ 01,\ 10\\&000,\ 001,\ 010,\ 100,\ 101\\&0000,\ 0001,\ 0010,\ 0100,\ 0101,\ 1000,\ 1001,\ 1010.\end{aligned}$$
If we denote the answer to the problem by $a_n$, a little investigation shows that the first values of $a_n$ are
$$a_1=2,\ a_2=3,\ a_3=5,\ a_4=8,\ a_5=13,\ a_6=21,\ a_7=34,\ \ldots$$
This sequence seems to behave like the Fibonacci sequence, but how can we prove this conjecture of ours? To put it more precisely, if $\{F_n\}$ is the Fibonacci sequence beginning with $F_0=1$ and $F_1=1$ (Section 1.4), we conjecture that $a_n=F_{n+1}$. We prove this conjecture by induction.

The claim is obvious for $n=1$ and $n=2$. Suppose that the claim holds for $n$ and $n-1$, and that we have $n+1$ coins. We place the leftmost coin **either** tails up **or** heads up. If the leftmost coin shows tails, then by the induction hypothesis the other $n$ coins can be placed in $a_n=F_{n+1}$ ways. But if the leftmost coin shows heads, then the second coin from the left *must* show tails, and by the induction hypothesis the other $n-1$ coins will be placed in $a_{n-1}=F_n$ ways. So by the rule of sum we have
$$a_{n+1}=a_n+a_{n-1}=F_{n+1}+F_n=F_{n+2}.$$
Hence the claim holds.
+++ voice
From counting a few cases to a conjecture, and from the conjecture to a proof
:::

::: aside c2-04-003
+++ body
*There are* $10$ *kinds of people in the world: those who know numbers in base* $3$*, those who don't, and those who think that* $10$ *must mean either the number ten or the number* $2=(10)_2$*!* 😜
:::

::: example c2-04-004 {"label": "digits134"}
+++ body
Using the digits $1$, $3$ and $4$, we want to make numbers whose digits add up to $n$. We may repeat digits, and we may also leave some digit out altogether. In how many ways can this be done?
+++ sol
For the first $6$ values of $n$ the possibilities are
$$\begin{aligned}&1\\&11\\&111,\ 3\\&1111,\ 13,\ 31,\ 4\\&11111,\ 113,\ 131,\ 311,\ 14,\ 41\\&111111,\ 1113,\ 1131,\ 1311,\ 3111,\ 33,\ 114,\ 141,\ 411.\end{aligned}$$
If we call the answer to the problem $a_n$, a little investigation gives us the first few values of $a_n$:
$$a_1=1,\ a_2=1,\ a_3=2,\ a_4=4,\ a_5=6,\ a_6=9,\ a_7=15,\ a_8=25,\ a_9=40,\ a_{10}=64,\ a_{11}=104,\ a_{12}=169,\ \ldots$$
Can you make a conjecture? Let us see whether the rule of sum can be of any help.

When we write a number whose digits add up to $n$, its leftmost digit is **either** $1$ **or** $3$ **or** $4$.

- If the leftmost digit is $1$, the sum of the remaining digits must be $n-1$. This can be done in $a_{n-1}$ ways;
- if the leftmost digit is $3$, the sum of the remaining digits must be $n-3$. This can be done in $a_{n-3}$ ways;
- and finally, if the leftmost digit is $4$, the sum of the remaining digits must be $n-4$. This can be done in $a_{n-4}$ ways.

So by the rule of sum we conclude that $a_n=a_{n-1}+a_{n-3}+a_{n-4}$ (with the convention that $a_0=1$, for the "number with no digits", and $a_{-1}=a_{-2}=a_{-3}=0$).

But the first few values of $a_n$ may have led you to other conjectures. For example, one can say that
$$\begin{aligned}a_{2n+1}&=a_{2n}+a_{2n-1},\\a_{2n+2}&=a_{2n+1}+a_{2n}+(-1)^{n+1},\\a_{2n}&=F_n^2,\\a_{2n+1}&=F_{n+1}^2-F_n^2+(-1)^n,\end{aligned}$$
where $F_n$ is the $n$th term of the Fibonacci sequence. (Look at $a_{12}=169=13^2$!)

We prove the first two claims by induction. For $n=1$ the claim is obvious. Suppose that the claim holds for $n$. Using the relation $a_n=a_{n-1}+a_{n-3}+a_{n-4}$, which has been proved, we have
$$a_{2(n+1)+1}=a_{2n+3}=a_{2n+2}+(a_{2n}+a_{2n-1})=a_{2n+2}+a_{2n+1}.$$
So the induction claim holds. For the second claim too the case $n=1$ is obvious, and if the claim holds for $n$, then we have
$$a_{2(n+1)+2}=a_{2n+4}=a_{2n+3}+(a_{2n+1}+a_{2n})=a_{2n+3}+a_{2n+2}-(-1)^{n+1}=a_{2n+3}+a_{2n+2}+(-1)^{(n+1)+1}.$$
So this claim holds as well.

To prove the other two claims, however, we need some properties of the Fibonacci sequence. Note that once the third claim has been proved, the fourth can easily be deduced from it with the help of the second.
:::

::: aside c2-04-005
+++ body
Can you write down the explicit value of $a_n$ directly, without using its earlier values? Also, if the fourth claim is proved, we can easily deduce the third from it.
:::

::: code c2-04-006 {"lang": "python", "runnable": true}
+++ code
from itertools import product

def count_strings(n, digits=(1, 3, 4), prefix=""):
    # really builds all the strings, digit by digit
    if n == 0:
        return 1
    return sum(count_strings(n - d, digits, prefix + str(d)) for d in digits if d <= n)

def fib(n):                                  # F_0 = F_1 = 1
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a

a = [count_strings(n) for n in range(1, 21)]
print("a_1..a_20:", a)
print("coins (no two heads) :", [sum("11" not in "".join(w) for w in product("01", repeat=n)) for n in range(1, 11)])
print("F_2..F_11            :", [fib(n + 1) for n in range(1, 11)])
print("a_2n = F_n^2 ?", all(a[2*n - 1] == fib(n) ** 2 for n in range(1, 11)))
:::

::: paragraph c2-04-007
+++ text
We shall come back to this example. For the moment we turn to a few results about the Fibonacci sequence.
:::

::: paragraph c2-04-008
+++ text
Consider the matrix $F=\begin{bmatrix}1&1\\1&0\end{bmatrix}$. We have
$$F^2=\begin{bmatrix}1&1\\1&0\end{bmatrix}\begin{bmatrix}1&1\\1&0\end{bmatrix}=\begin{bmatrix}2&1\\1&1\end{bmatrix},\qquad F^3=\begin{bmatrix}3&2\\2&1\end{bmatrix},\qquad F^4=\begin{bmatrix}5&3\\3&2\end{bmatrix}.$$
We conjecture that $F^n=\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}$, and we prove this conjecture by induction.
:::

::: aside c2-04-009
+++ body
If you have not met matrices before, don't worry too much. It is enough to know that we call every $n\times m$ table of numbers an $n\times m$ *matrix*. Here we have to do only with $2\times 2$ matrices. The product of two $2\times2$ matrices is defined by
$$\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}a'&b'\\c'&d'\end{bmatrix}=\begin{bmatrix}aa'+bc'&ab'+bd'\\ca'+dc'&cb'+dd'\end{bmatrix}$$
Also, the *determinant* of the matrix $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$, denoted by $\det(A)$, is defined to be $ad-bc$. We know that $\det(AB)=\det(A)\det(B)$.
:::

::: theorem c2-04-010 {"label": "fib-matrix"}
+++ body
Let $F=\begin{bmatrix}1&1\\1&0\end{bmatrix}$. Then
$$F^n=\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}$$
where $F_n$ is the $n$th term of the Fibonacci sequence and $F_{-1}=0$.
:::

::: proof c2-04-011 {"of": "thm-fib-matrix"}
+++ body
For $n=1$ the claim is obvious. Suppose that the claim holds for $n-1$. We have
$$F^n=F^{n-1}F=\begin{bmatrix}F_{n-1}&F_{n-2}\\F_{n-2}&F_{n-3}\end{bmatrix}\begin{bmatrix}1&1\\1&0\end{bmatrix}=\begin{bmatrix}F_{n-1}+F_{n-2}&F_{n-1}\\F_{n-2}+F_{n-3}&F_{n-2}\end{bmatrix}=\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}$$
and so the claim holds.
:::

::: aside c2-04-012
+++ body
Do the same thing with other matrices, and try out other recurrence relations.
:::

::: paragraph c2-04-013
+++ text
This result brings the following interesting consequences with it.
:::

::: theorem c2-04-014 {"label": "fib-add"}
+++ body
Let $F_n$ be the $n$th term of the Fibonacci sequence. Then for all $n$ and $m$ we have
$$F_nF_m+F_{n-1}F_{m-1}=F_{n+m}.$$
:::

::: proof c2-04-015 {"of": "thm-fib-add"}
+++ body
Since $F^nF^m=F^{n+m}$, we have
$$\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}\begin{bmatrix}F_m&F_{m-1}\\F_{m-1}&F_{m-2}\end{bmatrix}=\begin{bmatrix}F_{n+m}&F_{n+m-1}\\F_{n+m-1}&F_{n+m-2}\end{bmatrix}.$$
Now if we look at the entry in the first row and the first column on the two sides of the equality, there is the claim before our eyes.
:::

::: paragraph c2-04-016
+++ text
We can also prove the above result by induction on $n$.
:::

::: proof c2-04-017 {"of": "thm-fib-add"}
+++ heading
An inductive proof
+++ body
For $n=1$ we have $F_1F_m+F_0F_{m-1}=F_m+F_{m-1}=F_{m+1}$. Now suppose that the claim holds for $n-1$ and *every* $m$. We have
$$F_nF_m+F_{n-1}F_{m-1}=(F_{n-1}+F_{n-2})F_m+F_{n-1}F_{m-1}=F_{n-1}F_{m+1}+F_{n-2}F_m=F_{(n-1)+(m+1)}=F_{n+m}.$$
:::

::: aside c2-04-018
+++ body
We recall that by doing this the claim has been completely proved, and there is no need to prove it once more, for arbitrary $n$, by induction on $m$. Notice that we applied the induction hypothesis to $m+1$; that is why the induction hypothesis has to be "for every $m$".
:::

::: paragraph c2-04-019
+++ text
The matrix trick yields another result as well. It is enough to take the determinant of the expression obtained for $F^n$. The advantage of this way of working is that the results show themselves to us, and we need not know them beforehand; whereas if we want to give an inductive proof of a result, we must know the statement that we wish to prove.
:::

::: theorem c2-04-020 {"label": "cassini"}
+++ title
[Cassini's identity]{.gls key=cassini}
+++ body
If $F_n$ is the $n$th term of the Fibonacci sequence, then
$$F_nF_{n-2}-F_{n-1}^2=(-1)^n.$$
:::

::: proof c2-04-021 {"of": "thm-cassini"}
+++ body
We have
$$F_nF_{n-2}-F_{n-1}^2=\det\begin{bmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{bmatrix}=\det(F^n)=\det(F)^n=(-1)^n.$$
:::

::: aside c2-04-022
+++ body
In algebra, *Brahmagupta's identity* (Brahmagupta, 598–670), which is sometimes also called Fibonacci's identity, states that
$$(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2=(ac+bd)^2+(ad-bc)^2.$$
By this identity, the set of numbers that can be expressed as a sum of two squares is closed under multiplication. This identity too comes from a determinant: the determinant of $\begin{bmatrix}a&-b\\b&a\end{bmatrix}$ is $a^2+b^2$!
:::

::: history c2-04-023
+++ body
This identity was found in 1680 by Giovanni Domenico Cassini, the Italian-born astronomer of the Paris Observatory. It is famous for the part it plays in the "puzzle of the missing square": an $8\times8$ square is cut into four pieces, and these are put together in such a way that they seem to form a $13\times5$ rectangle; $64$ squares apparently turn into $65$ squares, because $13\cdot5-8^2=1$.
:::

::: paragraph c2-04-024
+++ text
These results have interesting consequences which, although they lie off our main road (that is, the proof of the third claim in @exm-digits134), are remarkable enough for us to mention them here.
:::

::: theorem c2-04-025 {"label": "fib-coprime"}
+++ body
Consecutive terms of the Fibonacci sequence are coprime.
:::

::: proof c2-04-026 {"of": "thm-fib-coprime"}
+++ body
Let $d$ be a common divisor of $F_{n-1}$ and $F_n$. Then $d$ is a divisor of $F_nF_{n-2}-F_{n-1}^2$, and since by the previous theorem this value is $(-1)^n$, $d$ is a divisor of $1$. Hence $d=1$.
:::

::: paragraph c2-04-027
+++ text
One can even prove the following more general result.
:::

::: theorem c2-04-028 {"label": "fib-gcd"}
+++ body
Let $u_n=F_{n-1}$ for every $n\in\mathbb{N}$ (that is, $u_1=u_2=1$, $u_3=2$, $\ldots$). Then for all $n$ and $m$ we have
$$\gcd(u_n,u_m)=u_{\gcd(n,m)},$$
where $\gcd$ means the greatest common divisor.
:::

::: aside c2-04-029
+++ body
By definition, the greatest common divisor of two natural numbers $a$ and $b$ is $d$ if and only if $d$ is a divisor of $a$ and $b$ and, for every other natural number $e$ with $e|a$ and $e|b$, we have $e\leqslant d$. But it is equivalent to say that $d$ is the greatest common divisor of $a$ and $b$ if $d|a$ and $d|b$ and, for every other $e$ with this property, we have $e|d$.
:::

::: proof c2-04-030 {"of": "thm-fib-gcd"}
+++ body
By @thm-fib-add we have $u_{n+1}u_{m+1}+u_nu_m=u_{n+m+1}$, and changing $m$ to $m-1$ in this expression we get
$$u_{n+1}u_{m}+u_nu_{m-1}=u_{n+m}.\qquad(*)$$
In the statement of the theorem we may assume that $m\leqslant n$, and since the claim is obvious for $m=n$, we assume that $m<n$. We prove the claim by strong induction on $n$. For $n=2$ the claim is obvious. Suppose that the claim holds for every number smaller than $n$. By $(*)$ we can write
$$u_{n-m+1}u_m+u_{n-m}u_{m-1}=u_n.\qquad(**)$$
So $\gcd(u_{n-m},u_m)\,|\,u_n$. On the other hand, $\gcd(u_{n-m},u_m)\,|\,u_m$. Hence
$$\gcd(u_{n-m},u_m)\ \big|\ \gcd(u_n,u_m).\qquad(\dagger)$$
Again, by $(**)$ we have $u_n-u_{n-m+1}u_m=u_{n-m}u_{m-1}$. So $\gcd(u_n,u_m)\,|\,u_{n-m}u_{m-1}$. But $\gcd(u_n,u_m)$ is a factor of $u_m$, and since by the above theorem $u_m$ and $u_{m-1}$ are coprime, $\gcd(u_n,u_m)$ is coprime to $u_{m-1}$ too, and so $\gcd(u_n,u_m)\,|\,u_{n-m}$. Hence
$$\gcd(u_n,u_m)\ \big|\ \gcd(u_{n-m},u_m).\qquad(\ddagger)$$
Now from $(\dagger)$ and $(\ddagger)$ it follows that $\gcd(u_{n-m},u_m)=\gcd(u_n,u_m)$. But $\max\{n-m,m\}<n$, and so by the strong induction hypothesis we conclude that $\gcd(u_{n-m},u_m)=u_{\gcd(n-m,m)}$. Consequently
$$\gcd(u_n,u_m)=\gcd(u_{n-m},u_m)=u_{\gcd(n-m,m)}=u_{\gcd(n,m)}.$$
:::

::: paragraph c2-04-031
+++ text
If you compare this proof with the Euclidean algorithm for finding the greatest common divisor, you will see the resemblance: the step $\gcd(n,m)=\gcd(n-m,m)$ in the indices is the very step $\gcd(u_n,u_m)=\gcd(u_{n-m},u_m)$ in the values. The program below tests this theorem and the earlier identities for large values.
:::

::: code c2-04-032 {"lang": "python", "runnable": true}
+++ code
from math import gcd

def mat_mul(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def mat_pow(A, n):                 # fast powers: about log n multiplications
    R = [[1, 0], [0, 1]]
    while n:
        if n & 1: R = mat_mul(R, A)
        A = mat_mul(A, A); n >>= 1
    return R

F = {-1: 0, 0: 1, 1: 1}
for i in range(2, 200): F[i] = F[i-1] + F[i-2]

print(mat_pow([[1, 1], [1, 0]], 10), "=", [[F[10], F[9]], [F[9], F[8]]])
print("F_n F_m + F_n-1 F_m-1 = F_n+m :", all(F[n]*F[m] + F[n-1]*F[m-1] == F[n+m] for n in range(1, 90) for m in range(1, 90)))
print("Cassini                      :", all(F[n]*F[n-2] - F[n-1]**2 == (-1)**n for n in range(1, 199)))
u = lambda n: F[n - 1]
print("gcd(u_n, u_m) = u_gcd(n,m)   :", all(gcd(u(n), u(m)) == u(gcd(n, m)) for n in range(1, 150) for m in range(1, 150)))
print("F_1000 has", len(str(mat_pow([[1, 1], [1, 0]], 1000)[0][0])), "digits")
:::

::: paragraph c2-04-033
+++ text
But the result that we need in order to continue the argument of @exm-digits134 is the following.
:::

::: theorem c2-04-034 {"label": "fib-3"}
+++ body
Let $F_n$ be the $n$th term of the Fibonacci sequence. Then
$$3F_{n+1}^2=F_{n+2}^2+F_n^2+2\cdot(-1)^{n+1}.$$
:::

::: proof c2-04-035 {"of": "thm-fib-3"}
+++ body
By @thm-cassini we have
$$\begin{aligned}F_{n+2}^2+F_n^2-3F_{n+1}^2&=(F_{n+1}+F_n)^2+F_n^2-3F_{n+1}^2=2F_n^2+2F_{n+1}F_n-2F_{n+1}^2\\&=2F_n(F_{n+1}+F_n)-2F_{n+1}^2=2(F_nF_{n+2}-F_{n+1}^2)=2\cdot(-1)^{n+2}=2\cdot(-1)^n.\end{aligned}$$
:::

::: paragraph c2-04-036
+++ text
Now we turn to the proof of the third claim of @exm-digits134. The interesting thing is that, although the proof of the third claim will yield the fourth, we are nevertheless obliged to prove the third and the fourth claims of that example together, so that our induction step may go through. In other words, to make the argument *easier* we had better make the claim of the problem *harder*! This may seem strange, but in inductive proofs such a situation does sometimes arise. Since in an inductive argument the claim of the problem turns into the induction hypothesis, it sometimes pays to make the claim harder, because by doing so we have in fact made our hypothesis stronger. Look at the proof below, and remember it as a stratagem for solving inductive problems.
+++ voice
Make the claim harder, and the proof becomes easier
:::

::: aside c2-04-037
+++ body
The trick that is used in proving the next theorem is very important. Do not forget it. (Pólya called it the *inventor's paradox*: the more ambitious plan may have more chances of success.)
:::

::: theorem c2-04-038 {"label": "digits134"}
+++ body
Let $a_n$ be the number of numbers that are made with all or some of the digits $1$, $3$ and $4$ and whose digits add up to $n$. Then $a_{2n}=F_n^2$, where $F_n$ is the $n$th term of the Fibonacci sequence.
:::

::: aside c2-04-039
+++ body
Can you generalise the statement of the theorem? If we had used other digits instead of $1$, $3$ and $4$, what results could we have proved? (The function `count_strings` in the above program has a parameter `digits`!)
:::

::: proof c2-04-040 {"of": "thm-digits134"}
+++ body
Instead, we take the following two claims together as the $P(n)$ of our inductive proof:
$$a_{2n}=F_n^2,\qquad a_{2n+1}=F_{n+1}^2-F_n^2+(-1)^n.$$
$P(1)$ holds, because $a_2=1=F_1^2$ and $a_3=2=F_2^2-F_1^2+(-1)^1$. Suppose that $P(n)$ holds. By what was proved in @exm-digits134 we have
$$a_{2(n+1)}=a_{2n+1}+a_{2n}+(-1)^{n+1}=F_{n+1}^2-F_n^2+(-1)^n+F_n^2+(-1)^{n+1}=F_{n+1}^2.$$
Notice that it was by assuming the truth of the second claim of $P(n)$ that we were able to prove the first claim of $P(n+1)$. Also, by @thm-fib-3 we have
$$\begin{aligned}a_{2(n+1)+1}&=a_{2n+2}+a_{2n+1}=F_{n+1}^2+F_{n+1}^2-F_n^2+(-1)^n\\&=F_{n+2}^2-F_{n+1}^2+2\cdot(-1)^{n+1}-(-1)^{n+1}=F_{(n+1)+1}^2-F_{n+1}^2+(-1)^{n+1}.\end{aligned}$$
Notice once more that it was by using the first claim of $P(n+1)$, which we had just proved, that we were able to prove the second claim of $P(n+1)$.
:::

::: paragraph c2-04-041
+++ text
Read this argument several times, and see how the claims contained in $P(n)$ come to each other's aid to yield $P(n+1)$. We cannot prove each of the claims contained in $P(n)$ separately by an inductive process.
:::

::: aside c2-04-042
+++ body
In a horse race it has been announced that the prize goes to the horse that reaches the finishing line last of all! What can we do to get the race run? On these terms everyone may well stand still where they are, so as to be last and collect the prize.
+++ more_label
One way
+++ more
Swap the riders round! Let each rider mount someone else's horse; now everyone wants the *others'* horse to get there sooner. 😉
:::

::: paragraph c2-04-043
+++ text
We still believe that it is seeing different examples that gives skill in solving problems; otherwise, learning proof by contradiction, induction and the rules of sum and product is not at all hard. So let us try our hand at more problems. As the most beautiful specimen of all, we solve the problem of *derangements*.
:::

::: definition c2-04-044 {"label": "derangement"}
+++ body
Consider the people $1$ to $n$ and chairs that are numbered from $1$ to $n$. If the people sit on the chairs in such a way that nobody is sitting in their own place, then we say that we have a [derangement]{.gls key=derangement} of these people. (To derange is to throw into disorder, and derangement stands opposite arrangement.)
:::

::: paragraph c2-04-045
+++ text
In other words, a permutation is a derangement if all the numbers have appeared in its cycle notation. We recall that in cycle notation the numbers that were mapped to themselves did not appear; that is, if a number was going to stand all alone in a pair of brackets, we left it out. So, for example, for $n=7$ the permutation $(1~3~6)(2~5)(4~7)$ is a derangement, whereas the permutation $(1~4~2~5)(3~7)$ is not, because $6$ is sitting in its own place.
:::

::: aside c2-04-046
+++ body
In the problem of the number of derangements we want to write $n$ numbers in the form of several cycles, with at least two numbers in each cycle. If we were to write $n$ numbers as a union of several *sets*, with at least two numbers in each set, how many ways would there be?
:::

::: paragraph c2-04-047
+++ text
The problem of finding the number of derangements of $n$ letters is another interesting problem in whose solution the principle of induction and the rules of sum and product are used.
:::

::: theorem c2-04-048 {"label": "derangement"}
+++ body
Let $D_n$ be the number of derangements of $n$ letters. Then
$$D_n=(n-1)(D_{n-1}+D_{n-2}).$$
+++ voice
Derangements: a friend who swaps places
:::

::: proof c2-04-049 {"of": "thm-derangement"}
+++ body
Suppose that we have $n$ people with the numbers $1$ to $n$, and $n$ chairs with the numbers $1$ to $n$. Consider person number $1$. This person chooses a friend from among the other $n-1$ people (in $n-1$ ways) and sits on the friend's chair, **and** one of the following two things happens (we call the friend of $1$ by the name $i$):

- $1$ says to $i$: I am sitting in your place, **and** you sit in mine, **and** let the others, $n-2$ people in number, sit in a deranged way (in $D_{n-2}$ ways);
- **or** $1$ says to $i$: I am sitting in your place, but don't you sit in mine! In this case we leave $1$ and chair number $i$ out of the discussion, take the label off chair $1$, and stick the label $i$ on it (we can do such a thing, because chair $i$ is no longer in the discussion). Now $n-1$ people are left, and *nobody must sit in their own place*: for $i$ was not to sit on chair number $1$, and since the number of this chair is now $i$, we may say that $i$ must not sit on his *own* chair. So the $n-1$ people that we have must sit in a deranged way (in $D_{n-1}$ ways).

So by the rule of product and the rule of sum we can say that $D_n$ is equal to $n-1$ (the number of ways of choosing $i$) **multiplied by** the sum of $D_{n-2}$ (the number of cases in which $1$ and $i$ swap places with each other) **and** $D_{n-1}$ (the number of cases that arise after person $1$ and chair $i$ have been put aside and the label $i$ has been stuck on chair $1$).
:::

::: corollary c2-04-050 {"label": "derangement2"}
+++ body
Let $D_n$ be the number of derangements of $n$ letters. Then
$$D_n=nD_{n-1}+(-1)^n.$$
:::

::: aside c2-04-051
+++ body
Notice that the number of all permutations, that is, $n!$, satisfies the relation $n!=n\cdot(n-1)!$. Isn't this similarity between $n!$ and $D_n$ interesting? Does this similarity imply that $D_n$ is only one unit less or more than $n!$?
+++ more_label
Answer
+++ more
No! The error of $\pm1$ at each step is multiplied by $n$ and piles up. In fact $D_n/n!$ tends to $1/e\approx0.3679$: about $37$ per cent of permutations are derangements, and $D_n$ is the integer nearest to $n!/e$.
:::

::: proof c2-04-052 {"of": "cor-derangement2"}
+++ body
We prove the claim by induction. For $n=2$ it is obvious ($D_1=0$ and $D_2=1$). Suppose that the claim holds for $n-1$, that is, $D_{n-1}=(n-1)D_{n-2}+(-1)^{n-1}$. By the above theorem we have
$$D_n=(n-1)D_{n-1}+(n-1)D_{n-2}=(n-1)D_{n-1}+D_{n-1}-(-1)^{n-1}=nD_{n-1}+(-1)^n.$$
:::

::: history c2-04-053
+++ body
This problem was posed by Pierre Rémond de Montmort in his book *Essay d'analyse sur les jeux de hazard* (1708) under the name "problème des rencontres", the problem of coincidences: we turn up two packs of cards face to face, card by card; what is the probability that no two identical cards are turned up at the same time? Montmort and Nicolaus Bernoulli solved it about the year 1713, and Euler took it up again later.
:::

::: lab c2-04-054
+++ title
Deranged Chairs
+++ body
Choose the number of people. Every time you press "New permutation", the people sit down at random on the chairs, and the cycle notation of the permutation is written out; those who are sitting in their own place are coloured. With "A hundred times" measure the proportion of derangements and compare it with $1/e$.
:::

::: code c2-04-055 {"lang": "python", "runnable": true}
+++ code
from itertools import permutations
from math import factorial, e

def D_brute(n):                       # goes through all n! permutations
    return sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))

D = [1, 0]
for n in range(2, 21):
    D.append((n - 1) * (D[n-1] + D[n-2]))

print("brute force :", [D_brute(n) for n in range(1, 9)])
print("recurrence  :", D[1:9])
print("D_n = n D_n-1 + (-1)^n :", all(D[n] == n * D[n-1] + (-1) ** n for n in range(1, 21)))
for n in (5, 10, 15):
    print(n, D[n], round(factorial(n) / e), D[n] / factorial(n))
:::

::: paragraph c2-04-056
+++ text
In Section 2.2, when we met the $m$-nomial expansion, we raised the question of the number of terms in this expansion. The question that really arises is in how many ways a natural number $n$ can be written as a sum of $k$ numbers. We take up this question and others like it, along with the consequences that can be drawn from their solutions, in the rest of this section. What we learn here is the alphabet of $9$ important counting questions, which we shall examine in the coming chapters.
:::

::: example c2-04-057 {"label": "flowers1"}
+++ body
In a florist's shop there are $5$ different kinds of flowers. We want to buy $13$ flowers from this shop in such a way that we buy at least one flower of each kind. Suppose that there are as many flowers of each kind as we like. In how many ways can this be done?
+++ sol
If we denote the number of flowers of the $i$th kind by $x_i$, then what we really want is to write $13$ in the form $x_1+x_2+x_3+x_4+x_5$, where the $x_i$ are natural numbers. Clearly the two answers $13=2+3+5+2+1$ and $13=2+3+5+1+2$, for example, are considered different, because in the first we buy $2$ flowers of the fourth kind and $1$ of the fifth, whereas in the second we buy $1$ flower of the fourth kind and $2$ of the fifth.

So we must see in how many ways we can write $13$ as a sum of $5$ natural numbers. If we represent the number $13$ by $13$ identical balls, then the first answer above, for example, can be shown as
$$\circ\circ\,|\,\circ\circ\circ\,|\,\circ\circ\circ\circ\circ\,|\,\circ\circ\,|\,\circ$$
while the second answer is given by
$$\circ\circ\,|\,\circ\circ\circ\,|\,\circ\circ\circ\circ\circ\,|\,\circ\,|\,\circ\circ$$
Here the numbers of balls separated by the walls, which have the shape $|$, are equal, from left to right, to $x_1$ to $x_5$ (@fig-stars).

So we can say that the number of ways of choosing the flowers is equal to the number of ways in which $4$ identical walls can be put between $13$ identical balls so that no two walls are side by side (and no wall is at either end). The number of walls is $4$ because the walls have in fact taken the places of the signs $+$ in the expression $x_1+x_2+x_3+x_4+x_5$, and the reason why no two walls are side by side is that no $x_i$ is equal to $0$.

But in how many ways can $4$ walls be put between $13$ balls so that no two walls are side by side? In fact we can say that the number of places where a wall is allowed is $12$ (between $13$ balls we have $12$ gaps), and we want to choose $4$ different places from among them. The order does not matter, because the walls are taken to be identical. So the number of ways is the number of combinations of $12$ things taken $4$ at a time, that is, $\binom{12}4=495$.
:::

::: figure c2-04-058 {"label": "stars", "image": "local:stars"}
+++ caption
Buying $13$ flowers of $5$ kinds: $2+3+5+2+1$. The walls have settled in $4$ of the $12$ gaps between the balls.
+++ alt
Thirteen balls and four walls
:::

::: aside c2-04-059
+++ body
If one of the kinds of flowers has wilted and we do not want to buy any flower of that kind, how many ways are there?
+++ more_label
Answer
+++ more
$\binom{12}3=220$; the same problem with $4$ kinds of flowers.
:::

::: paragraph c2-04-060
+++ text
This can be generalised as follows.
:::

::: theorem c2-04-061 {"label": "natural"}
+++ body
Let $n$ and $k$ be natural numbers. Then the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers is $\binom{n-1}{k-1}$.
:::

::: proof c2-04-062 {"of": "thm-natural"}
+++ body
Suppose that we have $n$ identical balls and want to put $k-1$ walls between them. As we saw in the example above, the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers is exactly the number of ways of putting these $k-1$ walls between these $n$ balls. Between the balls we have $n-1$ places to choose from, out of which we want to choose $k-1$ places for the walls, and we note that the order does not matter. This number is $\binom{n-1}{k-1}$.
:::

::: aside c2-04-063
+++ body
If, under the same condition, we were to put down the walls first and then the balls, would the problem be solved just as easily? We must certainly arrive at the same answer either way.
:::

::: paragraph c2-04-064
+++ text
Now let us see how many ways are possible if we are allowed to choose no flower at all of some kinds.
:::

::: example c2-04-065 {"label": "flowers2"}
+++ body
In a florist's shop there are $5$ different kinds of flowers. We want to buy $13$ flowers from this shop. Suppose that there are as many flowers of each kind as we like. In how many ways can this be done?
+++ sol
If we proceed by the same method of balls and walls (known in other books as "stars and bars"), this time we must count the ways in which $4$ identical walls and $13$ identical balls can stand side by side (without the restriction that no two walls be next to each other).

To count this number we can imagine that we have put $17$ chairs side by side, and that the balls are to choose $13$ places and sit down; the remaining chairs belong to the walls. The order in choosing $13$ places out of $17$ for the balls does not matter, because the balls are identical. So the number we want is $\binom{17}{13}=2380$. (Of course it makes no difference if we imagine that it is the walls that are to choose $4$ places; $\binom{17}4$ is the same $2380$.)
:::

::: theorem c2-04-066 {"label": "arith"}
+++ body
Let $n$ and $k$ be natural numbers. Then the number of solutions of the equation $n=x_1+\cdots+x_k$ in whole numbers (that is, nonnegative integers) is
$$\binom{n+k-1}n=\binom{n+k-1}{k-1}.$$
:::

::: aside c2-04-067
+++ body
If, in this theorem and the previous one, the order of writing the $x_i$ does not matter, how many ways are there? (This is the question of *partitions of integers*, and it has no simple answer. Wait for the coming chapters.)
:::

::: proof c2-04-068 {"of": "thm-arith"}
+++ body
We want to put $n$ identical balls and $k-1$ identical walls side by side, where the walls may stand next to each other. If we take $n+k-1$ places and the balls choose $n$ places for themselves, then, since the balls are identical and the order does not matter, the answer is $\binom{n+k-1}n$.
:::

::: paragraph c2-04-069
+++ text
There is another trick for proving the above result, and it is an instructive one.
:::

::: proof c2-04-070 {"of": "thm-arith"}
+++ heading
Second proof
+++ body
Instead of writing $n$ as a sum of $k$ whole numbers, we can write $n+k$ as a sum of $k$ natural numbers in the form $y_1+\cdots+y_k$, and then take one unit away from each $y_i$, so that $n$ is written in the form $(y_1-1)+\cdots+(y_k-1)$. Now if we take $x_i$ to be $y_i-1$, we have found a solution of $n=x_1+\cdots+x_k$ in whole numbers, and this correspondence is one-to-one. So the number we want is equal to the number of solutions of the equation $n+k=y_1+\cdots+y_k$ in *natural* numbers. By @thm-natural we know that this number is $\binom{n+k-1}{k-1}$.
:::

::: paragraph c2-04-071
+++ text
And now the answer to the question of Section 2.2: the terms of the expansion of $(a_1+\cdots+a_m)^n$ are of the form $a_1^{k_1}\cdots a_m^{k_m}$ with $k_1+\cdots+k_m=n$, so their number is $\binom{n+m-1}{m-1}$. For $m=3$ and $n=4$ this number is $\binom62=15$, just what the program had shown.
:::

::: paragraph c2-04-072
+++ text
The second proof is important in that it gives us a trick for answering the following question.
:::

::: example c2-04-073 {"label": "flowers3"}
+++ body
In a florist's shop there are $5$ different kinds of flowers. We want to buy $13$ flowers from this shop in such a way that we buy at least two flowers of the first kind, at least three of the fourth kind, and at least one of each of the other kinds. Suppose that there are as many flowers of each kind as we like. In how many ways can this be done?
+++ sol
Let $y_1=x_1-1$, $y_2=x_2$, $y_3=x_3$, $y_4=x_4-2$ and $y_5=x_5$. Then the $y_i$ are natural numbers and we can write
$$13=x_1+x_2+x_3+x_4+x_5=(y_1+1)+y_2+y_3+(y_4+2)+y_5.$$
So if we find the number of solutions of $10=y_1+y_2+y_3+y_4+y_5$ in natural numbers, we have found the answer to the problem. This number is $\binom{10-1}{5-1}=\binom94=126$.
:::

::: paragraph c2-04-074
+++ text
But if there is an upper limit on buying flowers of some particular kind (say, if we stipulate that *at most* three flowers of the third kind are to be bought), what must we do?
:::

::: aside c2-04-075
+++ body
Don't be in a hurry. We shall get to the answer to this question too, but not in this chapter. To answer it we need another principle: the principle of inclusion and exclusion, the subject of the next chapter.
:::

::: paragraph c2-04-076
+++ text
What has been examined in these few results is called a [composition]{.gls key=composition} (or ordered partition) of a natural number $n$ into $k$ natural numbers. Two questions naturally arise here: if the order of writing does not matter, what is the answer? And what if the order does matter, but the number of the $x_i$ is not specified? For the moment we take up the second question. This delicious dish is not meant to be swallowed at one gulp!
:::

::: paragraph c2-04-077
+++ text
The question is in how many ways a natural number can be written as a sum of one or more natural numbers, where the order matters. At first you may think that this question is the same as asking for the number of ways of writing $n$ in the form $x_1+\cdots+x_n$ (notice that we have taken the number of variables to be $n$, not $k$), where the $x_i$ may also be zero. There is a subtle point here. Let us compare the two problems for $n=4$.
:::

::: example c2-04-078 {"label": "four"}
+++ body
Write down all the possible compositions of $4$ as a sum of natural numbers, and all the solutions of the equation $4=x_1+x_2+x_3+x_4$ in whole numbers.
+++ sol
The compositions of $4$ are
$$1+1+1+1,\quad 1+1+2,\quad 1+2+1,\quad 2+1+1,\quad 2+2,\quad 1+3,\quad 3+1,\quad 4,$$
whereas the solutions of the equation $4=x_1+x_2+x_3+x_4$ in whole numbers are
$$0+0+0+4,\quad 0+0+1+3,\quad 0+0+2+2,\quad 0+1+1+2,\quad 1+1+1+1$$
and all those obtained by interchanging the terms that appear in these. We know that the total number of these is
$$\binom{4+4-1}4=\frac{7!}{4!\,3!}=35.$$
The composition $1+2+1$ corresponds to all four of the solutions $1+2+1+0$, $1+2+0+1$, $1+0+2+1$ and $0+1+2+1$; the zeros create empty places which have no meaning in a composition. That is why $8\neq35$.
:::

::: paragraph c2-04-079
+++ text
This example shows the difference between the two questions, perhaps more clearly than any argument, and throws light on the subtle point we mentioned. Now we find the number of compositions by three methods.
:::

::: theorem c2-04-080 {"label": "compositions"}
+++ body
The number of ways of writing $n$ as a sum of one or more natural numbers, where the order matters, is $2^{n-1}$.
:::

::: aside c2-04-081
+++ body
And what if the order does not matter?
:::

::: proof c2-04-082 {"of": "thm-compositions"}
+++ body
If we want to write $n$ as a sum of one or more natural numbers, the number of these numbers can be $1$ **or** $2$ **or** $\ldots$ **or** $n$. The number of ways in which $n$ can be written as a sum of $k$ natural numbers is $\binom{n-1}{k-1}$. So by the rule of sum, the number we want is
$$\sum_{k=1}^n\binom{n-1}{k-1}=\sum_{\ell=0}^{n-1}\binom{n-1}\ell=2^{n-1}$$
:::

::: paragraph c2-04-083
+++ text
To be able to understand the above proof one must know the rule of sum, know the number of solutions of the equation $n=x_1+\cdots+x_k$ in natural numbers, be able to change the index of a sigma, and finally be familiar with the binomial expansion. Someone who has all these various facts at their command may well go for such a proof. But look at the second proof.
:::

::: proof c2-04-084 {"of": "thm-compositions"}
+++ heading
Second proof
+++ body
Suppose that we have written $n$ in the form $x_1+\cdots+x_k$. We build an $n$-digit code which, starting from the left, has $x_1$ times $1$, $x_2$ times $0$, $x_3$ times $1$, and goes on in this way as far as $x_k$. (For example, for $13=2+3+5+2+1$ we build the code $1100011111001$.) So the number we want is equal to the number of ways in which we can build $n$-digit codes with the digits $0$ and $1$ whose leftmost digit is always $1$. The number of such codes is equal to the number of codes of length $n-1$ with the digits $0$ and $1$, because the leftmost digit is not for us to choose and is always $1$. But the number of codes of length $n-1$ with the digits $0$ and $1$ is $2^{n-1}$ (@exm-codes).
:::

::: aside c2-04-085
+++ body
Every proof has a beauty of its own. If you are learning or teaching something, try to learn all the ways of tackling it; but if you want to show your superiority over others in a contest, always use the most beautiful and the shortest way you know.
:::

::: paragraph c2-04-086
+++ text
For such a proof to occur to someone, they must be familiar with the problem of the number of $n$-digit codes, and must use the idea of turning a problem into a familiar one. But let us see what the third solution is like.
:::

::: proof c2-04-087 {"of": "thm-compositions"}
+++ heading
Third proof
+++ body
To write $n$ as a sum of several natural numbers, we take $n$ identical balls and put walls between them. The number of walls can be anything from $0$ to $n-1$. So in each of the $n-1$ gaps between the balls we can **either** put a wall **or** not ($2$ cases), and since there are $n-1$ gaps between the balls, the number we want is $2^{n-1}$.
:::

::: paragraph c2-04-088
+++ text
This proof is for people who know nothing at all but the rule of product! Notice that not even the rule of sum has been used in any essential way in it. Do not forget that learning new tricks and new facts must not make you put aside the ways that are simple, short and inventive and that make no appeal to advanced theorems. Every solution has its own beauty. Even long proofs can be instructive, because they show another approach to the solution. What matters is that you learn from every proof a pattern for solving other problems. Whether solutions are short or long is not important. What is important is the golden key that lies hidden in the depths of every argument.
:::

::: lab c2-04-089
+++ title
Balls and Walls
+++ body
Choose $n$ and $k$, and say whether the cells may be left empty or not. The lab shows all the arrangements of balls and walls one by one (or plays them automatically) and writes the corresponding sum beside each of them; at the end compare their number with $\binom{n-1}{k-1}$ or $\binom{n+k-1}{k-1}$.
:::

::: code c2-04-090 {"lang": "python", "runnable": true}
+++ code
from itertools import product
from math import comb

def solutions(n, k, low=1):            # all the solutions of x1+...+xk = n with xi >= low
    if k == 1:
        return [(n,)] if n >= low else []
    return [(x,) + rest for x in range(low, n + 1) for rest in solutions(n - x, k - 1, low)]

n, k = 13, 5                           # change n and k
print("natural   :", len(solutions(n, k, 1)), comb(n - 1, k - 1))
print("arithmetic:", len(solutions(n, k, 0)), comb(n + k - 1, k - 1))
print("flowers3  :", sum(1 for x in solutions(n, k, 1) if x[0] >= 2 and x[3] >= 3), comb(9, 4))

compositions = [sum(len(solutions(m, j, 1)) for j in range(1, m + 1)) for m in range(1, 13)]
print("compositions of 1..12:", compositions)
:::

::: paragraph c2-04-091
+++ text
The next example is about the computation of the Catalan numbers. We recall that *Catalan's problem* (@exm-catalan) asked for the number of ways in which $n$ different variables can be multiplied together and the expression showing their product can be bracketed.
:::

::: example c2-04-092 {"label": "catalan-number"}
+++ title
Computing the Catalan numbers
+++ body
If in Catalan's problem all the variables are equal to one another, what is the number of different bracketings?
+++ sol
When the number of variables is $n$, we denote this number by $C_{n-1}$ and call it a [Catalan number]{.gls key=catalan}. (In fact $C_n$ is the number of different bracketings of identical variables in which multiplication appears $n$ times.)

As we saw in @exm-catalan, if we denote the number of different bracketings for $n$ different variables by $O_n$, then $O_{n+1}=2(2n-1)O_n$. But when the variables are taken to be the same, every $n!$ distinct cases (which differ only in the order in which the variables are written) turn into a single case, and so $C_{n-1}=\frac{O_n}{n!}$. We claim that
$$C_n=\frac1{n+1}\binom{2n}n.$$
We prove this claim by induction. For $n=1$ the claim is obvious. Suppose that the claim holds for $n-1$. We have
$$C_{n}=\frac{O_{n+1}}{(n+1)!}=\frac{2(2n-1)}{n+1}\cdot\frac{O_n}{n!}=\frac{2(2n-1)}{n+1}\cdot\frac1n\binom{2n-2}{n-1}=\frac{2(2n-1)\,(2n-2)!}{(n+1)\,n\,(n-1)!\,(n-1)!}=\frac{(2n)!}{(n+1)\,n!\,n!}=\frac1{n+1}\binom{2n}n.$$
:::

::: aside c2-04-093
+++ body
From this relation it is not so clear that the $C_n$ are natural numbers. Prove that $C_n$ is equal to $\binom{2n}n-\binom{2n}{n-1}$, and conclude that the $C_n$ are natural numbers. Of course, from the definition of $C_n$ we knew beforehand that these numbers must be natural.
:::

::: paragraph c2-04-094
+++ text
The next example is another specimen of turning a problem into a familiar one. This example shows how, by a simple one-to-one correspondence, instead of counting the elements of one set we can find the number of elements of another set, which is easily computed.
:::

::: example c2-04-095 {"label": "grid"}
+++ body
We have an $n\times m$ rectangle made up of $nm$ squares of size $1\times1$ ($n$ rows and $m$ columns). We have put a counter in the bottom left-hand corner square of this rectangle (we call this square $A$). We can move the counter square by square, to the right or upwards, until it reaches the top right-hand corner square of the rectangle (we call this square $B$). How many paths are there for getting to this point?
+++ sol
In every path that we take from $A$ to $B$ there are a number of moves to the right and a number of moves upwards. To be more precise, $m-1$ steps to the right and $n-1$ steps upwards.

If we denote a move to the right by $R$ and a move upwards by $U$, every path can be represented as a word with $m-1$ letters $R$ and $n-1$ letters $U$, where the letters $R$ and $U$ can come side by side in any order (@fig-grid). So we can count the sequences with $(m-1)+(n-1)$ terms that consist of $m-1$ times $R$ and $n-1$ times $U$. If we put out $m+n-2$ chairs and the letters $R$ choose $m-1$ places, without regard to order, this number will be $\binom{m+n-2}{m-1}$.
:::

::: figure c2-04-096 {"label": "grid", "image": "local:grid"}
+++ caption
A path in a $4\times6$ rectangle from $A$ to $B$, and the word corresponding to it, $RRURRUUR$: five $R$s and three $U$s. The number of paths is $\binom85=56$.
+++ alt
A four by six grid with a staircase path
:::

::: aside c2-04-097
+++ body
If moving diagonally, from bottom left to top right, is also allowed, how many ways are there? (These numbers are called the *Delannoy numbers*.)
:::

::: quote c2-04-098 {"image": "local:gauss.jpg"}
+++ years
1777–1855
+++ text
The total number of Dirichlet's publications is not large: jewels are not weighed on a grocery scale.
+++ author
Carl Friedrich Gauss
:::

::: paragraph c2-04-099
+++ text
In @exm-squares we counted the squares inside an $n\times n$ square, and we raised the question of the number of rectangles inside an $n\times m$ rectangle. Now we can answer this question.
:::

::: example c2-04-100 {"label": "rectangles"}
+++ body
We have an $n\times m$ rectangle made up of $nm$ squares of size $1\times1$. How many rectangles are there in this rectangle?
+++ sol
This rectangle is formed by horizontal and vertical lines. If we denote the horizontal lines, from top to bottom, by $0$, $1$, $\ldots$, $n$ and the vertical lines, from left to right, by $0$, $1$, $\ldots$, $m$, then to specify a rectangle it is enough to specify two horizontal lines and two vertical lines (without regard to order) and to thicken these four lines so that they show the border of a rectangle. But out of the $n+1$ horizontal lines two can be chosen in $\binom{n+1}2$ ways, **and** out of the $m+1$ vertical lines two can be chosen in $\binom{m+1}2$ ways. So the number of rectangles is $\binom{n+1}2\binom{m+1}2$. For example, a chessboard has $\binom92^2=1296$ rectangles.
:::

::: code c2-04-101 {"lang": "python", "runnable": true}
+++ code
from math import comb
from functools import lru_cache

@lru_cache(None)
def paths(i, j):                     # the number of paths to the square (i, j)
    if i == 0 or j == 0:
        return 1
    return paths(i - 1, j) + paths(i, j - 1)

n, m = 4, 6                          # change the size of the rectangle
print("paths     :", paths(n - 1, m - 1), comb(n + m - 2, m - 1))
rects = sum(1 for r1 in range(n) for r2 in range(r1, n) for c1 in range(m) for c2 in range(c1, m))
print("rectangles:", rects, comb(n + 1, 2) * comb(m + 1, 2))

def parenthesizations(k):            # all the bracketings of k identical variables
    if k == 1:
        return ["x"]
    return ["(" + a + b + ")" for i in range(1, k) for a in parenthesizations(i) for b in parenthesizations(k - i)]
print("Catalan   :", [len(parenthesizations(k)) for k in range(1, 11)])
print("formula   :", [comb(2 * c, c) // (c + 1) for c in range(10)])
:::

::: paragraph c2-04-102
+++ text
Now see how you can grapple with the exercises.
:::

## c2-05 | 2.5 | Exercises

::: quote c2-05-000
+++ years
1887–1985
+++ text
If there is a problem you can't solve, then there is an easier problem you can solve: find it.
+++ author
George Pólya
:::

::: paragraph c2-05-001
+++ text
You may be able to find a way of answering the questions below. That is not enough. What matters is that you should be able to generalise the results. Always ask yourself whether a more general result can be stated and proved. On the other hand, you may not be able to answer some of the questions. This should not worry you. Although you have learnt good tricks for facing problems, they may not be enough for answering every question in this field. It is no bad idea to look into other books, and after a while to come back to these exercises with your hands full, so that you can get the better of them.
:::

::: paragraph c2-05-002
+++ text
For the exercises that have a numerical answer we have asked for a numerical instance, so that you can test your answer; but find the general answer too! The exercises that carry the label *code* you should also try out with a short program; the programs in the text of this chapter are a good starting point.
:::

::: heading c2-05-003
+++ title
Subsets and codes
:::

::: exercise c2-05-004 {"answer": "243", "tol": "0", "tags": ["pure"]}
+++ body
Let $B$ be a fixed subset of $X=\{1,\ldots,n\}$. How many $A$ are there with $A\subseteq B$? Use this to find the number of pairs $(A,B)$ with $A\subseteq B\subseteq X$. Can you find in the same way the number of $(A_1,\ldots,A_k)$ with $A_1\subseteq\cdots\subseteq A_k\subseteq X$?
+++ hints
If $|B|=j$, then we have $2^j$ choices for $A$. Now $B$ has **either** $0$ elements **or** $1$ element **or** $\ldots$; compute the sum $\sum_j\binom nj2^j$ by the binomial expansion.
+++ prompt
The number of pairs $(A,B)$ for $n=5$:
:::

::: exercise c2-05-005 {"answer": "35", "tol": "0", "tags": ["pure", "omath"]}
+++ body
Let $X=\{1,2,\ldots,n\}$. How many $k$-element subsets of $X$ are there in which the difference of any two elements is at least $2$? We call such sets $2$-*separated*.
+++ hints
If $a_1<a_2<\cdots<a_k$ are the elements of the set, consider $b_i=a_i-(i-1)$.
---
The answer is $\binom{n-k+1}k$. This is the same as counting the coins of @exm-no-two-heads when the number of heads is $k$.
+++ prompt
The number of $2$-separated subsets with $4$ elements for $n=10$:
:::

::: exercise c2-05-006 {"answer": "1001", "tol": "0", "tags": ["pure", "omath"]}
+++ body
Let $X=\{1,2,\ldots,n\}$. How many $k$-element subsets of $X$ are there in which the difference of any two elements is at least $m$? We call such sets $m$-*separated*.
+++ hints
This time consider $b_i=a_i-(m-1)(i-1)$. The answer is $\binom{n-(m-1)(k-1)}k$.
+++ prompt
For $n=20$, $k=4$ and $m=3$:
:::

::: exercise c2-05-007 {"tags": ["pure"]}
+++ body
Let $X=\{1,2,\ldots,n\}$. Prove that the number of subsets of $X$ that contain $k$ is equal to the number of those that do not contain $k$.
+++ hints
Find a function that takes each subset containing $k$ to a subset without $k$ and is one-to-one and onto.
:::

::: exercise c2-05-008 {"tags": ["pure"]}
+++ body
Prove that the number of subsets of $X=\{1,\ldots,n\}$ whose greatest element is $k$ is $2^{k-1}$, and conclude that $\sum_{k=0}^{n-1}2^k=2^n-1$.
:::

::: exercise c2-05-009 {"answer": "220", "tol": "0", "tags": ["pure", "code"]}
+++ body
Find the number of triples $(i,j,k)$ with $1\leqslant i\leqslant j\leqslant k\leqslant n$.
+++ hints
$i-1$, $j-i$, $k-j$ and $n-k$ are whole numbers whose sum is $n-1$. Or: $(i,j+1,k+2)$ are three distinct numbers from $\{1,\ldots,n+2\}$.
+++ prompt
For $n=10$:
:::

::: exercise c2-05-010 {"answer": "245", "tol": "0", "tags": ["pure"]}
+++ body
We have $5$ books on combinatorics, $13$ books on number theory and $10$ books on graph theory, all of them different. In how many ways can we choose $2$ books from among them that are not on the same subject?
:::

::: exercise c2-05-011 {"answer": "50", "tol": "0", "tags": ["pure", "omath"]}
+++ body
$n$ people are sitting round a table. In how many ways can $k$ of them be chosen so that no two people sitting side by side are chosen?
+++ hints
Either person $1$ is chosen or not. In each case "open up" the table so that it turns into a queue, and use the exercise on $2$-separated sets.
---
The answer is $\binom{n-k-1}{k-1}+\binom{n-k}k=\frac n{n-k}\binom{n-k}k$.
+++ prompt
For $n=10$ and $k=3$:
:::

::: exercise c2-05-012 {"answer": "1458", "tol": "0", "tags": ["cs", "new"]}
+++ body
Show that the number of pairs $(A,B)$ with $A,B\subseteq\{1,\ldots,n\}$ and $A\cap B=\varnothing$ is $3^n$. Then find the number of pairs $(A,B)$ with $|A\cap B|=1$. (In programming, subsets are represented by binary numbers, and $A\cap B=\varnothing$ means `A & B == 0`. This count turns up in the analysis of algorithms that loop over all the subsets of subsets.)
+++ hints
For the second case: choose the common element **and** distribute the other elements as in the first case: $n\cdot3^{n-1}$.
+++ prompt
The number of pairs $(A,B)$ with $|A\cap B|=1$ for $n=6$:
:::

::: exercise c2-05-013 {"answer": "126", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many four-digit numbers are there whose digits are strictly increasing from left to right (like $1358$)? What if we change "strictly increasing" to "decreasing" (not necessarily strictly)?
+++ hints
A strictly increasing number is determined by the *set* of its digits, and zero cannot be in it.
---
In the decreasing case, the digits are chosen from $\{0,\ldots,9\}$ with repetition, and only the number $0000$ has to be thrown out: $\binom{13}4-1=714$.
+++ prompt
The number of four-digit numbers with strictly increasing digits:
:::

::: exercise c2-05-014 {"answer": "126", "tol": "0", "tags": ["algorithm", "oinf", "code", "new"]}
+++ body
We arrange the $k$-element subsets of $\{1,\ldots,n\}$ in *lexicographic* order, the order of a dictionary (for example, for $n=4$ and $k=2$: $12,13,14,23,24,34$). Write an algorithm that finds the rank of a given subset without building the list, and an algorithm that, conversely, builds the subset from its rank.
+++ hints
The subsets that come before $\{a_1<\cdots<a_k\}$ are: those whose first element is less than $a_1$, plus those that begin with $a_1$ and whose second element is less than $a_2$, and so on. The size of each group is given by binomial coefficients.
+++ prompt
The rank of $\{2,5,7,9\}$ among the $4$-element subsets of $\{1,\ldots,10\}$ (the first one has rank $1$):
:::

::: heading c2-05-015
+++ title
Permutations
:::

::: exercise c2-05-016 {"answer": "90", "tol": "0", "tags": ["pure", "code"]}
+++ body
We call an $n\times n$ matrix with entries $0$ and $1$ a *permutation matrix* if the number $1$ appears only once in each of its rows and each of its columns. Find the number of permutation matrices. How many $n\times n$ matrices with entries $0$ and $1$ are there in which the number $1$ appears exactly twice in each row and each column?
+++ hints
A permutation matrix is just a permutation: row $i$ says on which chair person $i$ sits.
---
For the second case, find a recurrence relation. The first values are $0,1,6,90,2040,\ldots$.
+++ prompt
The number of $4\times4$ matrices with two $1$s in each row and column:
:::

::: exercise c2-05-017 {"answer": "297200", "tol": "0", "tags": ["pure", "code", "research"]}
+++ body
Prove that the number of $n\times n$ matrices with entries $0$ and $1$ in which the number $1$ appears $3$ times in each row and each column is
$$6^{-n}\sum_{a+b+c=n}\frac{(-1)^b\,(n!)^2\,(b+3c)!\,2^a3^b}{a!\,b!\,(c!)^2\,6^c}.$$
Can you find a recurrence relation that determines this number?
+++ hints
Before trying to prove it, test the formula for $n\leqslant6$ with a program that counts all the matrices (row by row, keeping the number of $1$s in each column). Why is the answer for $n=5$ equal to the answer of the previous exercise?
---
(2026 edition) In the earlier editions this formula appeared with a misprint: instead of $(n!)^2$ we had written $n!$. A program gives away such mistakes at once.
+++ prompt
The value for $n=6$:
:::

::: exercise c2-05-018 {"answer": "295", "tol": "0", "tags": ["pure", "code"]}
+++ body
How many permutations of $n$ numbers are there that consist of exactly $k$ cycles? (We recall that we do not write the brackets that contain only one number, and so we want to find the number of permutations that consist of exactly $k$ cycles with at least two elements.)
+++ hints
First choose the numbers that sit in their own places; the others form a derangement with $k$ cycles. Find a recurrence relation like @thm-derangement for the derangements with $k$ cycles.
+++ prompt
For $n=6$ and $k=2$:
:::

::: exercise c2-05-019 {"answer": "210", "tol": "0", "tags": ["pure"]}
+++ body
Find the number of permutations of the numbers $1$, $\ldots$, $n$ that consist of one cycle with $k$ elements (the other numbers sitting in their own places).
+++ hints
Choose the $k$ elements of the cycle **and** seat them round a circle. How many seatings round the circle are the same?
+++ prompt
For $n=7$ and $k=4$:
:::

::: exercise c2-05-020 {"answer": "2436571", "tol": "0", "tags": ["algorithm", "oinf", "code"]}
+++ body
We have arranged the permutations of the numbers $1$, $\ldots$, $n$ in lexicographic order ($12\ldots n$ is the first and $n\ldots21$ the last). Find the $k$th permutation among these $n!$ permutations.
+++ hints
The first $(n-1)!$ permutations begin with $1$, the next $(n-1)!$ with $2$, and so on. So the first digit is obtained by dividing $k-1$ by $(n-1)!$.
+++ prompt
The $1000$th permutation of $1,\ldots,7$ (write the digits one after another):
:::

::: exercise c2-05-021 {"answer": "6720", "tol": "0", "tags": ["pure"]}
+++ body
Let $a_1\ldots a_m$ be a permutation whose terms $a_i$ have been chosen from the numbers $1$ to $n$. How many permutations of the numbers $1$, $\ldots$, $n$ are there in which the permutation $a_1\ldots a_m$ appears in this same order (but not necessarily consecutively)? For example, if $n=8$ and $a_1a_2a_3=274$, then $12367458$ is a permutation in which $274$ has appeared, although these numbers do not come one right after another.
+++ prompt
For $n=8$ and $m=3$:
:::

::: exercise c2-05-022 {"tags": ["algorithm", "code"]}
+++ body
Let $a_1\ldots a_m$ be a permutation whose terms $a_i$ have been chosen from the numbers $1$ to $n$. Among the permutations of the numbers $1$, $\ldots$, $n$ in which the permutation $a_1\ldots a_m$ appears in this same order (but not necessarily consecutively), which is the $k$th permutation (in lexicographic order)?
:::

::: exercise c2-05-023 {"answer": "541", "tol": "0", "tags": ["pure", "code"]}
+++ body
$5$ horses are running in a horse race. In how many ways can these horses reach the finishing line? (Note that several horses may arrive together.)
+++ hints
If $h_n$ is the answer for $n$ horses, think of the group of horses that come *first* together: $h_n=\sum_{k=1}^n\binom nkh_{n-k}$ with $h_0=1$.
:::

::: exercise c2-05-024 {"answer": "16", "tol": "0", "tags": ["pure"]}
+++ body
Let $a_1\ldots a_n$ be a permutation of $X=\{1,\ldots,n\}$ and $A\subseteq X$. We say that the permutation $a_1\ldots a_n$ *splits* the set $A$ if we can find $a_i$, $a_j$ and $a_k$ such that $1\leqslant i<j<k\leqslant n$ and $a_i,a_k\in A$ but $a_j\notin A$. (For example, the permutation $13542$ splits the set $\{1,2,3\}$ but does not split the set $\{3,4,5\}$.) For a given set $A$, how many permutations are there that split $A$? For a given permutation $a_1\ldots a_n$, how many sets are there that are split by this permutation?
+++ hints
Count the permutations that do *not* split $A$: the elements of $A$ are side by side. If $|A|=a$, glue the elements of $A$ together.
---
For the second question: the sets that are not split are exactly the empty set and the "intervals" $\{a_i,a_{i+1},\ldots,a_j\}$.
+++ prompt
The number of sets that a permutation of $\{1,\ldots,5\}$ splits:
:::

::: exercise c2-05-025 {"tags": ["omath"]}
+++ body
Let $A_1$, $\ldots$, $A_{n-2}$ be subsets of $X=\{1,\ldots,n\}$ that have at least $2$ elements and at most $n-1$ elements. Prove that there is a permutation of $X$ that splits all the $A_i$.
+++ hints
By induction on $n$. Find an element of $X$ that appears in "few" of the sets, and put it at the end of the permutation.
:::

::: exercise c2-05-026 {"answer": "15", "tol": "0", "tags": ["omath"]}
+++ body
$2n$ people want to put their valuables in a chest, to fit locks to this chest, and to give some of the people the keys of some of the locks, in such a way that any $n$ of them can open the chest but no $n-1$ of them can do so. What is the least number of locks that we must fit to the chest, and to which person or persons must we give the key of each lock?
+++ hints
First solve the problem for $4$ people.
---
For each group of $n-1$ people there must be a lock whose key none of them has but *all* the others have. Show that two different groups cannot share a lock. The answer is $\binom{2n}{n-1}$.
+++ prompt
The least number of locks for $6$ people:
:::

::: exercise c2-05-027 {"tags": ["pure"]}
+++ body
Prove that every permutation can be written as a product of cycles of two elements.
+++ hints
$(a_1~a_2~\cdots~a_k)=(a_1~a_k)(a_1~a_{k-1})\cdots(a_1~a_2)$ (composing from right to left).
:::

::: exercise c2-05-028 {"answer": "76", "tol": "0", "tags": ["pure", "code"]}
+++ body
Consider a permutation $a_1\ldots a_n$ of $X=\{1,\ldots,n\}$. We know that we can regard this permutation as a one-to-one and onto function $\sigma$ from $X$ to itself. If $\sigma(\sigma(i))=i$ for every $1\leqslant i\leqslant n$, then we say that the permutation $\sigma$ is *self-inverse* (an involution). Let $t_n$ be the number of self-inverse permutations of $X$. Prove that $t_{n+1}=t_n+nt_{n-1}$. Show that $t_n$ can also be obtained from the explicit formula
$$t_n=\sum_{k=0}^{\lfloor n/2\rfloor}\binom n{2k}\frac{(2k)!}{2^kk!}$$
+++ hints
The cycle notation of a self-inverse permutation has only cycles of two elements. The number $n+1$ is either in its own place or has swapped places with one of the $n$ other numbers.
+++ prompt
The value of $t_6$:
:::

::: exercise c2-05-029 {"tags": ["pure"]}
+++ body
Let $p_n(k)$ be the number of permutations of $n$ people in which exactly $k$ of them are sitting in their own places.

1. Prove that $p_n(k)=\binom nkD_{n-k}$, where $D_{n-k}$ is the number of derangements of $n-k$ numbers.
2. Conclude that $p_n(n-1)=0$.
3. Prove that $\sum_{k=0}^np_n(k)=n!$.
4. Prove that $\sum_{k=1}^nk\cdot p_n(k)=n!$.
5. Conclude that $D_n=\sum_{k=2}^n(k-1)\cdot p_n(k)$.
+++ hints
For part 4, count the pairs (a permutation, one of its fixed points) twice: first choose the fixed point.
:::

::: exercise c2-05-030 {"answer": "0.367879", "tol": "0.000001", "tags": ["research", "code", "new"]}
+++ body
The ratio $D_n/n!$ is the probability that a random permutation is a derangement. Using @cor-derangement2, show that
$$\frac{D_n}{n!}=\sum_{k=0}^n\frac{(-1)^k}{k!},$$
and conclude that this ratio tends to $1/e$. (In the next chapter you will obtain this same formula again by the principle of inclusion and exclusion.) Run the lab "Deranged Chairs" a hundred times and compare the result with this number.
+++ hints
Divide the relation $D_n=nD_{n-1}+(-1)^n$ by $n!$: $\frac{D_n}{n!}-\frac{D_{n-1}}{(n-1)!}=\frac{(-1)^n}{n!}$.
+++ prompt
The value of $D_{10}/10!$ to six decimal places:
:::

::: exercise c2-05-031 {"answer": "945", "tol": "0", "tags": ["pure"]}
+++ body
In how many ways can $2n$ people be divided into $n$ groups of $2$? If we want to divide $kn$ people into $n$ groups of $k$, how many ways are there?
+++ hints
Line the people up in a queue and take every two consecutive people as a group. How many times is each division counted?
---
The answers are $\frac{(2n)!}{2^nn!}$ and $\frac{(kn)!}{(k!)^nn!}$.
+++ prompt
The number of ways of dividing $10$ people into $5$ groups of two:
:::

::: exercise c2-05-032 {"answer": "768", "tol": "0", "tags": ["pure"]}
+++ body
We have $n$ couples (husband and wife) whom we want to seat round a circular table so that each wife is next to her husband. In how many ways can this be done? (Two seatings that can be turned into each other by rotating the table are considered the same.)
+++ hints
Take each couple as a "block": $n$ blocks round the table **and** $2$ cases for each block.
+++ prompt
For $5$ couples:
:::

::: heading c2-05-033
+++ title
Combinatorial identities
:::

::: exercise c2-05-034 {"tags": ["pure"]}
+++ body
From the equalities
$$k\binom nk=n\binom{n-1}{k-1},\qquad(n-k)\binom nk=n\binom{n-1}k$$
by adding the two sides, conclude that
$$\binom nk=\binom{n-1}k+\binom{n-1}{k-1}.$$
Can $n$ be equal to $0$ in this argument?
:::

::: exercise c2-05-035 {"answer": "184756", "tol": "0", "tags": ["pure", "new"]}
+++ body
Prove that $\sum_{k=0}^n\binom nk^2=\binom{2n}n$ (a) by using @thm-vandermonde and (b) by a direct combinatorial argument: from a company of $n$ girls and $n$ boys choose a team of $n$ people.
+++ hints
$\binom nk^2=\binom nk\binom n{n-k}$: $k$ girls **and** $n-k$ boys.
+++ prompt
The value for $n=10$:
:::

::: exercise c2-05-036 {"tags": ["pure"]}
+++ body
Prove that
$$\sum_{k=0}^n\binom{2n+1}k=\sum_{k=0}^n\binom{n+k}k2^{n-k}$$
and conclude that $\sum_{k=0}^n\binom{n+k}k2^{-k}=2^n$.
+++ hints
The left-hand side is half of $2^{2n+1}$ (why?). For the right-hand side, sort the subsets of $\{1,\ldots,2n+1\}$ with at most $n$ elements according to "the $(n+1)$th element that has *not* been chosen".
:::

::: exercise c2-05-037 {"tags": ["pure", "code"]}
+++ body
Prove that for all integers $\ell,m,n\geqslant0$
$$\sum_{k=0}^\ell\binom{\ell-k}m\binom s{k-n}(-1)^k=(-1)^{\ell+m}\binom{s-m-1}{\ell-m-n}.$$
Prove also that the identity
$$\sum_{k=0}^\ell\binom{\ell-k}m\binom{q+k}n=\binom{\ell+q+1}{m+n+1}$$
holds for all $n\geqslant q\geqslant0$.
+++ hints
(2026 edition) In the earlier editions the right-hand side of the first identity appeared as $\binom{s-m-\ell}{\ell-m-n}$, which is wrong. Before proving any identity, test it for small values with the program at the end of Section 2.3.
---
Prove the second identity by a combinatorial proof like the one-line proof of @thm-hockey: sort the $(m+n+1)$-element subsets of $\{0,1,\ldots,\ell+q\}$ according to their $(n+1)$th element in increasing order.
:::

::: exercise c2-05-038 {"answer": "90", "tol": "0", "tags": ["pure", "research"]}
+++ body
Prove that
$$\sum_{k}(-1)^k\binom{a+b}{a+k}\binom{b+c}{b+k}\binom{c+a}{c+k}=\frac{(a+b+c)!}{a!\,b!\,c!}$$
holds for all whole numbers $a$, $b$ and $c$, where the sum is taken over all integers $k$ (that is, from $-\min\{a,b,c\}$ to $\min\{a,b,c\}$). (This identity is known as *Dixon's identity*.)
+++ hints
(2026 edition) In the earlier editions the sum was written from $k=0$, which is not right; for example, for $a=b=c=1$ the sum from $0$ is $8-1=7$, while the right-hand side is $6$. With negative $k$, another term $-1$ is added.
+++ prompt
The value of the two sides for $a=b=c=2$:
:::

::: exercise c2-05-039 {"tags": ["pure"]}
+++ body
Prove that
$$\binom{n-1}{k-1}\binom n{k+1}\binom{n+1}k=\binom{n-1}k\binom{n+1}{k+1}\binom n{k-1}$$
holds for every $1\leqslant k\leqslant n$. Find these six numbers in Khayyam's triangle; they are the vertices of a hexagon round $\binom nk$.
:::

::: exercise c2-05-040 {"answer": "1092", "tol": "0", "tags": ["pure", "code"]}
+++ body
Using the fact that $\binom{\binom k2}2=3\binom{k+1}4$, prove that
$$\sum_{k=0}^n\binom{\binom k2}2\binom{2n-k}n=3\binom{2n+2}{n+5}$$
holds for every $n$.
+++ hints
Use the second identity of three exercises ago.
+++ prompt
The value for $n=6$:
:::

::: exercise c2-05-041 {"tags": ["pure"]}
+++ body
Build a triangle like Khayyam's triangle whose two outer sides are the numbers $1$, $2$, $3$, $4$, $\ldots$ and in which each number is equal to the sum of the two numbers above it. So in the first row we have $1$, in the second row $2~~2$, in the third row $3~~4~~3$ and in the fourth row $4~~7~~7~~4$. If we denote the $k$th number in the $n$th row by $\left(\!\binom nk\!\right)$, we have
$$\left(\!\tbinom nk\!\right)=\left(\!\tbinom{n-1}{k-1}\!\right)+\left(\!\tbinom{n-1}k\!\right),\qquad\left(\!\tbinom n1\!\right)=\left(\!\tbinom nn\!\right)=n.$$
Prove that $\left(\!\binom nk\!\right)=\binom{n+1}k-\binom{n-1}{k-1}$.
:::

::: exercise c2-05-042 {"answer": "8", "tol": "0", "tags": ["omath"]}
+++ body
What is the greatest common divisor of the numbers $\binom{2n}1$, $\binom{2n}3$, $\ldots$, $\binom{2n}{2n-1}$?
+++ hints
Consider the sum of these numbers.
---
The sum is $2^{2n-1}$, so the answer is a power of $2$. Which power? Look at $\binom{2n}1=2n$ too.
+++ prompt
For $n=12$:
:::

::: exercise c2-05-043 {"tags": ["pure", "research"]}
+++ body
Prove that
$$\gcd\left(\tbinom{n-1}{k-1},\tbinom n{k+1},\tbinom{n+1}k\right)=\gcd\left(\tbinom{n-1}k,\tbinom{n+1}{k+1},\tbinom n{k-1}\right)$$
where $\gcd$ means the greatest common divisor. (This result, together with the equality of the products a few exercises ago, is called the *Star of David theorem*: the six numbers round $\binom nk$ form two interlocked triangles.)
:::

::: exercise c2-05-044 {"tags": ["pure"]}
+++ body
We toss a coin $n$ times. Prove that the probability of getting heads $k$ times is $\binom nk/2^n$. Conclude that $\sum_{k=0}^n\binom nk\frac1{2^n}=1$. By an argument of this kind show that $\sum_{k=0}^n\binom{n+k}k\frac1{2^k}=2^n$.
+++ hints
For the last part: two people are tossing a coin; heads is a point for the first, and tails a point for the second. Whoever gets to $n+1$ points sooner is the winner. What is the probability that the first person wins while his opponent has $k$ points?
:::

::: heading c2-05-045
+++ title
Balls and walls
:::

::: exercise c2-05-046 {"answer": "91", "tol": "0", "tags": ["pure", "omath"]}
+++ body
We have $6n$ objects of $3$ different kinds ($2n$ of each kind, where objects of the same kind are identical), which we have divided equally between two people. In how many ways can this be done?
+++ hints
It is enough to know the share of the first person: $(a,b,c)$ with $a+b+c=3n$ and $0\leqslant a,b,c\leqslant2n$. Count all the solutions in whole numbers, and subtract those in which one of the components is greater than $2n$ (why can't two components be so at the same time?).
---
The answer is $3n^2+3n+1$.
+++ prompt
For $n=5$:
:::

::: exercise c2-05-047 {"tags": ["pure", "omath"]}
+++ body
We have $3n+1$ objects, of which $n$ are identical and the rest are distinct. Show that the number of ways in which $n$ objects can be chosen from among them is $2^{2n}$.
+++ hints
If we take $j$ of the identical objects, we take $n-j$ objects from the $2n+1$ distinct ones. Compute $\sum_{i=0}^n\binom{2n+1}i$ with @thm-sym.
:::

::: exercise c2-05-048 {"answer": "20", "tol": "0", "tags": ["omath", "new"]}
+++ body
In how many ways can $10$ identical balls be put into $4$ distinct boxes so that there is an *odd* number of balls in each box?
+++ hints
Put $x_i=2y_i+1$.
:::

::: exercise c2-05-049 {"answer": "56", "tol": "0", "tags": ["pure", "new"]}
+++ body
How many *nondecreasing* functions $f:\{1,\ldots,n\}\to\{1,\ldots,k\}$ are there (that is, with $f(1)\leqslant f(2)\leqslant\cdots\leqslant f(n)$)?
+++ hints
A nondecreasing function is determined by the number of times each value is taken: $x_1+\cdots+x_k=n$ with $x_i\geqslant0$.
+++ prompt
For $n=5$ and $k=4$:
:::

::: exercise c2-05-050 {"answer": "1260", "tol": "0", "tags": ["pure", "new"]}
+++ body
In space, we want to get from the point $(0,0,0)$ to the point $(a,b,c)$ by unit steps in the positive directions of the axes. How many paths are there?
+++ hints
Every path is a word with $a$ letters $X$, $b$ letters $Y$ and $c$ letters $Z$. See the multinomial coefficient (@thm-multinomial).
+++ prompt
For $(a,b,c)=(2,3,4)$:
:::

::: exercise c2-05-051 {"answer": "377407800", "tol": "0", "tags": ["pure", "code"]}
+++ body
What is the coefficient of $x^{19}$ in $(1+x^3+x^7+x^9)^{100}$?
+++ hints
From each of the $100$ brackets we take one of the powers $0$, $3$, $7$ or $9$, and the sum must come to $19$. In how many ways can $19$ be written as a sum of several numbers from $\{3,7,9\}$ (without regard to order)?
---
The equation $3a+7b+9c=19$ has only two solutions in whole numbers: $(a,b,c)=(4,1,0)$ and $(1,1,1)$. For each solution write down the multinomial coefficient $\frac{100!}{a!\,b!\,c!\,(100-a-b-c)!}$, and add them up.
:::

::: heading c2-05-052
+++ title
Fibonacci and recurrence relations
:::

::: exercise c2-05-053 {"answer": "330", "tol": "0", "tags": ["pure", "code"]}
+++ body
Find the number of $n$-digit codes with the digits $0$ and $1$ in which $01$ appears exactly $m$ times.
+++ hints
Look at a code as consecutive blocks of $0$s and $1$s. If $01$ has appeared exactly $m$ times, the number of boundaries between the blocks is $2m$ or $2m\pm1$.
---
The answer is $\binom{n+1}{2m+1}$: add a $1$ at the beginning and a $0$ at the end of the code, and choose the places of the $2m+1$ "changes of digit".
+++ prompt
For $n=10$ and $m=3$:
:::

::: exercise c2-05-054 {"answer": "3344", "tol": "0", "tags": ["pure", "oinf", "code"]}
+++ body
Let $a_n$ be the number of sequences of $n$ digits, with the digits $0$, $1$ and $2$, in which $00$ does not appear. Find a recurrence relation for $a_n$.
+++ hints
The last digit is either $0$ or not. If it is $0$, what can the digit before it be? Answer: $a_n=2a_{n-1}+2a_{n-2}$ with $a_1=3$ and $a_2=8$.
+++ prompt
The value of $a_8$:
:::

::: exercise c2-05-055 {"answer": "89", "tol": "0", "tags": ["oinf", "algorithm", "code", "new"]}
+++ body
In how many ways can a $2\times n$ board be covered with $1\times2$ dominoes? Relate the answer to @exm-no-two-heads. Then write a program that computes the answer for $n=10^{18}$ modulo $10^9+7$. (Problems of this kind are very common in programming contests.)
+++ hints
Either the first column is covered by a vertical domino, or two horizontal dominoes cover the first two columns. The answer is $F_n$.
---
For large $n$ use fast powers of the matrix $F$ (the program of Section 2.4), taking the remainder of the division every time.
+++ prompt
The number of coverings of the $2\times10$ board:
:::

::: exercise c2-05-056 {"answer": "1000010100", "tol": "0", "tags": ["pure", "code"]}
+++ body
In @thm-zeckendorf we saw that every natural number can be written as a sum of distinct terms of the Fibonacci sequence. Prove that if we consider the sequence $\{F_n\}$ from $n=1$ onwards, then this way of writing is unique, provided that no two consecutive Fibonacci numbers appear in the representation of $n$. Thus we can say that every natural number $n$ has a representation in the *Fibonacci base* of the form $b_r\ldots b_1b_0$, in which the values of the digits from right to left are $1$, $2$, $3$, $5$, $8$, $\ldots$ in order, the $b_i$ are $0$ or $1$, and no two of them that are side by side are both $1$. For example, the representation of the number $28$ in the Fibonacci base is $1001010$, because $28=21+5+2$.
+++ hints
If $b_r\ldots b_0$ is the representation of $n$ in the Fibonacci base, define $f(n)$ to be the number whose representation in the Fibonacci base is $b_r\ldots b_00$. (This hint is for the next exercise!)
---
For uniqueness: the sum of any set of nonconsecutive terms the greatest of which is $F_k$ is less than $F_{k+1}$. (See the number of codes in @exm-no-two-heads.)
+++ prompt
The representation of $100$ in the Fibonacci base:
:::

::: exercise c2-05-057 {"tags": ["omath"]}
+++ body
Is there a function $f:\mathbb{N}\to\mathbb{N}$ such that $f(1)=2$ and, for every $n\in\mathbb{N}$, $f(f(n))=f(n)+n$ and $f(n)<f(n+1)$? (International Mathematical Olympiad, 1993)
+++ hints
See the hint of the previous exercise: "add a zero at the end of the Fibonacci representation".
---
Yes. One explicit answer is $f(n)=\lfloor\varphi n+\tfrac12\rfloor$, where $\varphi=\frac{1+\sqrt5}2$.
:::

::: heading c2-05-058
+++ title
Catalan
:::

::: exercise c2-05-059 {"answer": "132", "tol": "0", "tags": ["pure", "code"]}
+++ body
$2n$ points lie on the circumference of a circle. In how many ways can these points be joined to each other in pairs so that no two lines cross?
+++ hints
To which point is point $1$ joined? The resulting chord divides the other points into two groups, each of which must have an even number of points.
+++ prompt
For $12$ points ($n=6$):
:::

::: exercise c2-05-060 {"answer": "42", "tol": "0", "tags": ["pure", "omath", "code"]}
+++ body
In the coordinate plane, we want to get from the point $(0,0)$ to the point $(n,n)$ along a path that goes through points with integer coordinates, always moving to the right or upwards, and never going above the bisector of the first quadrant. In how many ways can we do this? Is this number related to the Catalan numbers? Can you give a combinatorial proof that makes this relation clear?
+++ hints
Subtract the "bad" paths from $\binom{2n}n$. Find the first point at which a bad path reaches the line $y=x+1$, and reflect the rest of the path in this line. The resulting path arrives at $(n-1,n+1)$.
---
So the answer is $\binom{2n}n-\binom{2n}{n-1}=C_n$, the very thing we asked for in the margin of @exm-catalan-number.
+++ prompt
For $n=5$:
:::

::: figure c2-05-061 {"label": "dyck", "image": "local:dyck"}
+++ caption
The fourteen paths from $(0,0)$ to $(4,4)$ that never go above the diagonal: $C_4=14$.
+++ alt
Fourteen staircase paths below the diagonal in four by four grids
:::

::: exercise c2-05-062 {"answer": "1430", "tol": "0", "tags": ["pure", "omath", "new"]}
+++ body
Show that the number of "well-formed" strings of brackets with $n$ pairs of brackets (such as $(()())()$ for $n=4$) is $C_n$, and construct a one-to-one correspondence between these strings and the paths of the previous exercise. Then prove that
$$C_{n+1}=\sum_{k=0}^nC_kC_{n-k}.$$
+++ hints
An opening bracket = a step to the right, a closing bracket = a step upwards. For the recurrence relation: which bracket closes the first bracket?
+++ prompt
The value of $C_8$:
:::

::: exercise c2-05-063 {"answer": "1296", "tol": "0", "tags": ["omath", "new"]}
+++ body
How many rectangles does an $8\times8$ chessboard have? How many of them are not squares?
+++ hints
See @exm-rectangles and @exm-squares.
+++ prompt
The number of all rectangles:
:::

# Chapter 4 · The Return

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

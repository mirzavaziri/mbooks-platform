"""Sections 3.0 to 3.3: every number, formula and identity again, without the book's own programs.
The objects are built and counted; C, the divisors, phi and mu below come from their definitions, not from formulas."""
import itertools as I, math, random
from fractions import Fraction as F
from functools import lru_cache
bad = []
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name); bad.append(name) if not c else None
f = math.factorial
@lru_cache(None)
def C(n, k): return 0 if k < 0 or k > n else 1 if k in (0, n) else C(n-1, k-1) + C(n-1, k)
# 3.0 and the couples: seat the people one by one round the table, person 0 (a man) fixed on chair 0
def seatings(n, chk):
    S = 2*n; seat = [('m', 0)] + [None]*(S-1); cnt = 0
    def go(i, men, women):
        nonlocal cnt
        if i == S: cnt += chk(seat); return
        for p in (men if i % 2 == 0 else women):
            if chk is free and seat[i-1][1] == p: continue
            seat[i] = ('m' if i % 2 == 0 else 'w', p)
            go(i+1, men - {p} if i % 2 == 0 else men, women if i % 2 == 0 else women - {p})
    go(1, frozenset(range(1, n)), frozenset(range(n))); return cnt
free = lambda s: s[0][1] != s[-1][1]
men = lambda n: 2*f(n)*sum(F((-1)**k*f(n-k), 2*n-k)*C(2*n-k, k) for k in range(n+1))
ok('couples built: 0 2 12 312 9600', [seatings(n, free) for n in range(2, 7)] == [0, 2, 12, 312, 9600])
# n = 7 by a permanent-like count (women into gaps), times 6! orders of the men
def gaps(n):
    @lru_cache(None)
    def g(i, used): return 1 if i == n else sum(g(i+1, used | 1 << w) for w in range(n) if not used >> w & 1 and w not in (i, (i+1) % n))
    return g(0, 0)
ok('n = 2..10 by gaps agree with the formula; n = 7: 416880', all(gaps(n)*f(n-1) == men(n) for n in range(2, 11)) and men(7) == 416880)
ok('c3-02-042: the permutations with forbidden places are the same count', all(sum(all(p[i] not in (i, (i+1) % n) for i in range(n)) for p in I.permutations(range(n)))*f(n-1) == men(n) for n in range(3, 8)))
ok('numbered chairs: 2n times, 3120 for five couples', 10*men(5) == 3120)
ok('both orders of the last display, and k = 0', all(f(n)*f(n-1) + 2*f(n)*sum(F((-1)**k*f(n-k)*f(2*n-k-1), f(k)*f(2*n-2*k)) for k in range(1, n+1)) == men(n) and F(2*f(n)*f(n), 2*n) == f(n)*f(n-1) for n in range(2, 12)))
def alpha(n, k):     # seatings with man on chair 0, alternating, in which couples 0..k-1 sit together
    t = 0
    for a in I.permutations(range(1, n)):
        a = (0,) + a
        for w in I.permutations(range(n)):
            t += all(w[a.index(c)] == c or w[a.index(c)-1] == c for c in range(k))
    return t
ok('alpha_k = 2 (n-k)!^2 (2n-k-1)!/(2n-2k)!', all(alpha(n, k) == 2*f(n-k)**2*C(2*n-k-1, k-1)*f(k-1) == 2*f(n-k)**2*F(f(2*n-k-1), f(2*n-2*k)) for n in range(2, 6) for k in range(1, n+1)))
two = set()
for a in I.permutations(range(1, 3)):
    for w in I.permutations(range(3)):
        s = [x for p in zip((0,)+a, w) for x in (('m', p[0]), ('w', p[1]))]
        if all(s[i][1] != s[(i+1) % 6][1] for i in range(6)): two.add(tuple(s))
A, B = two; ok('n = 3: the two seatings are mirror images', len(two) == 2 and tuple([A[0]] + list(A[:0:-1])) == B)
# 3.1
A = [{1,2,3,4}, {1,4,5,6,7,8}, {1,2,7,9}, {8,10,11}]
S = [[len(set.intersection(*g)) for g in I.combinations(A, k)] for k in range(1, 5)]
ok('the four sets', S == [[4,6,4,3], [2,2,0,2,1,0], [1,0,0,0], [0]] and set.union(*A) == set(range(1, 12)) and 17-7+1-0 == 11
   and A[0] & A[1] == {1,4} and A[0] & A[2] == {1,2} and A[1] & A[2] == {1,7} and A[1] & A[3] == {8} and A[0] & A[1] & A[2] == {1})
ok('an element of r sets is counted once', all(sum((-1)**(k+1)*C(r, k) for k in range(1, r+1)) == 1 for r in range(1, 15)))
random.seed(5)
ok('the principle on random sets', all(len(set.union(*T)) == sum((-1)**(k+1)*len(set.intersection(*g)) for k in range(1, 5) for g in I.combinations(T, k)) for T in ([set(random.sample(range(15), random.randint(0, 9))) for _ in range(4)] for _ in range(300))))
pr = [p for p in range(2, 1001) if all(p % q for q in range(2, p))]; sm = [p for p in pr if p*p < 1000]
terms = [1000//math.prod(g) for k in range(12) for g in I.combinations(sm, k)]
ok(f'168 primes; 11 small ones; 2048 terms, {terms.count(0)} of them zero', len(pr) == 168 and len(sm) == 11 and sm[-1] == 31 and len(terms) == 2048 and terms.count(0) > 1024
   and sum((-1)**k*(1000//math.prod(g)) for k in range(12) for g in I.combinations(sm, k)) - 1 + 11 == 168)
# 3.2
D = lambda n: sum(all(p[i] != i for i in range(n)) for p in I.permutations(range(n)))
ok('derangements', all(D(n) == sum((-1)**k*f(n)//f(k) for k in range(n+1)) for n in range(1, 9)))
ok('|A_1..A_k| = (n-k)!', all(sum(p[:k] == tuple(range(k)) for p in I.permutations(range(n))) == f(n-k) for n in range(1, 7) for k in range(1, n+1)))
d = [1, 0]
for n in range(2, 60): d.append((n-1)*(d[-1]+d[-2]))
e = sum(F(1, f(k)) for k in range(90))
ok('error < 1/(n+1)!, nearest integer, 0.3679', all(abs(F(d[n], f(n)) - 1/e) < F(1, f(n+1)) and round(f(n)/e) == d[n] for n in range(1, 50)) and round(float(1/e), 4) == .3679)
ok('horses and hats: a derangement exists for every n >= 2, none for 1', d[1] == 0 and all(d[2:]))
def fun(m, n): return list(I.product(range(n), repeat=m))
onto = lambda m, n: sum((-1)**k*C(n, k)*(n-k)**m for k in range(n+1))
ok('functions n^m, one-to-one P(n,m), onto', all(len(T) == n**m and sum(len(set(t)) == m for t in T) == (f(n)//f(n-m) if m <= n else 0) and sum(len(set(t)) == n for t in T) == onto(m, n) for m in range(1, 6) for n in range(1, 6) for T in [fun(m, n)]))
ok('corollaries n! and 0', all(onto(n, n) == f(n) and all(onto(m, n) == 0 for m in range(1, n)) for n in range(1, 12)))
ok('boys and girls', all(sum((-1)**k*C(n, k)*C(m+n-k, r-k) for k in range(n+1)) == C(m, r) for n in range(1, 9) for m in range(1, 9) for r in range(1, 18)))
ok('a queue of boys and girls, 2(n!)^2; round a circle n!(n-1)!', all(sum(all((p[i] < n) != (p[i+1] < n) for i in range(2*n-1)) for p in I.permutations(range(2*n))) == 2*f(n)**2 == 2*n*f(n)*f(n-1) for n in range(1, 5)))
cyc = lambda p: min(p[i:]+p[:i] for i in range(len(p)))
ok('circles (n-1)!; the six for n = 4', all(len({cyc(p) for p in I.permutations(range(n))}) == f(n-1) for n in range(1, 8)) and {cyc(p) for p in I.permutations((1,2,3,4))} == {(1,2,3,4),(1,2,4,3),(1,3,2,4),(1,3,4,2),(1,4,2,3),(1,4,3,2)})
ok('multiples of r up to m, and from n to m', all(len(range(r, m+1, r)) == m//r and all(sum(x % r == 0 for x in range(n, m+1)) == m//r - (n-1)//r for n in range(1, m+1)) for m in range(1, 30) for r in range(1, 12)))
def poly(b):
    p = [1]
    for x in b: p = [(p[i] if i < len(p) else 0) + (p[i-1]*x if i else 0) for i in range(len(p)+1)]
    return p
e_ = lambda b, k: sum(math.prod(g) for g in I.combinations(b, k))
B_ = [[3, 3, -2, 5], [1, 2, 3, 4, 5], [F(1, 2), F(1, 3), F(1, 5)], [2, 2, 2]]
ok('elementary symmetric sums (different indices, equal values allowed)', all(poly(b) == [e_(b, k) for k in range(len(b)+1)] and sum((-1)**k*e_(b, k) for k in range(len(b)+1)) == math.prod(1-x for x in b) for b in B_))
ok('"distinct elements of the set" would fail for (x+2)^3', poly([2, 2, 2])[1] == 6 != sum({2, 2, 2}))
# arithmetic functions
M = 400
div = lambda m: [x for x in range(1, m+1) if m % x == 0]
DV = {m: div(m) for m in range(1, M+1)}
phi = {m: sum(math.gcd(k, m) == 1 for k in range(1, m+1)) for m in DV}
def fac(m):
    r = {}; p = 2
    while m > 1:
        while m % p == 0: r[p] = r.get(p, 0)+1; m //= p
        p += 1
    return r
FC = {m: fac(m) for m in DV}
mu = {m: 1 if m == 1 else 0 if any(m % (q*q) == 0 for q in range(2, m+1)) else (-1)**len(FC[m]) for m in DV}
sg = lambda k: {m: sum(x**k for x in DV[m]) for m in DV}
pairs = [(a, b) for a in range(1, 41) for b in range(1, M//a+1) if math.gcd(a, b) == 1]
ok('tau, sigma, sigma_2, sigma_3, phi, mu multiplicative', all(g[a*b] == g[a]*g[b] for g in (sg(0), sg(1), sg(2), sg(3), phi, mu) for a, b in pairs))
ok('divisors of mn are the products, uniquely', all(sorted(x*y for x in DV[a] for y in DV[b]) == DV[a*b] for a, b in pairs))
ok('formulas for tau, sigma, sigma_k, phi', all(sg(0)[1] == 1 for _ in [0]) and all(S0[m] == math.prod(t+1 for t in FC[m].values()) and all(Sk[k][m] == math.prod(F(p**(k*(t+1))-1, p**k-1) for p, t in FC[m].items()) for k in (1, 2, 3)) and phi[m] == m*math.prod(1-F(1, p) for p in FC[m]) for S0, Sk in [(sg(0), {k: sg(k) for k in (1, 2, 3)})] for m in DV))
ok('phi(60) = 16; sigma_2(2) = 5 = 15/3, not 15', phi[60] == 16 == 60*F(1,2)*F(2,3)*F(4,5) and sg(2)[2] == 5 == F(15, 3))
ok("Euler's theorem", all(pow(a, phi[m], m) == 1 % m for m in range(1, 80) for a in range(1, m+1) if math.gcd(a, m) == 1))
sig = [0]*10001
for x in range(1, 10001):
    for y in range(x, 10001, x): sig[y] += x
pf = [n for n in range(1, 10001) if sig[n] == 2*n]
ok('perfect numbers below 10000', pf == [2**(p-1)*(2**p-1) for p in range(2, 8) if all((2**p-1) % q for q in range(2, 2**p-1))] == [6, 28, 496, 8128])
ok('220 and 284', sig[220] == sig[284] == 504)
ok('sums of phi, mu, mu(d)/d', all(sum(phi[x] for x in DV[m]) == m and sum(mu[x] for x in DV[m]) == (m == 1) and sum(F(mu[x], x) for x in DV[m]) == F(phi[m], m) for m in DV))
ok('sorting by the gcd', all(sum(math.gcd(m, n) == x for n in range(1, m+1)) == phi[m//x] for m in range(1, 120) for x in DV[m]))
g = {m: random.randint(-9, 9) for m in DV}; G = {m: sum(g[x] for x in DV[m]) for m in DV}
ok('inversion for an arbitrary f, with the steps of the proof', all(g[m] == sum(mu[x]*G[m//x] for x in DV[m]) == sum(mu[m//x]*G[x] for x in DV[m]) == sum(g[y]*sum(mu[m//x] for x in DV[m] if x % y == 0) for y in DV[m]) for m in DV))
ok('two multiplicative functions with value 0 at all prime powers', all(z(a*b) == z(a)*z(b) for z in (lambda m: 0, lambda m: int(m == 1)) for a, b in pairs))
# necklaces
def neck(m, k):
    o = {}
    for w in I.product(range(k), repeat=m): o[cyc(w)] = o.get(cyc(w), 0)+1
    return o
for k, top in ((2, 11), (3, 8)):
    for m in range(1, top):
        N = neck(m, k); ap = lambda d: sum(v == d for v in neck(d, k).values())
        M_ = {x: ap(x) for x in DV[m]}
        if not (len(N) == F(sum(phi[m//x]*k**x for x in DV[m]), m) == sum(M_.values()) and sum(x*M_[x] for x in M_) == k**m and m*M_[m] == sum(mu[m//x]*k**x for x in DV[m])): ok(f'necklaces {m},{k}', False)
ok('necklaces: formula, aperiodic ones, inversion', True)
ok('a_6 = 14 = (4+8+8+64)/6', len(neck(6, 2)) == 14 and [phi[6]*2, phi[3]*4, phi[2]*8, phi[1]*64] == [4, 8, 8, 64])
w = '001101'; R = [w[i:]+w[:i] for i in range(6)]
ok('rotations and mirror image of 001101', R[1:] == ['011010', '110100', '101001', '010011', '100110'] and w[::-1] == '101100' not in R)
print('\n' + ('ALL RIGHT' if not bad else 'WRONG: ' + ', '.join(bad))); raise SystemExit(bool(bad))

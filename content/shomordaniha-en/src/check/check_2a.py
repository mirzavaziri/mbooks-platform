"""Sections 2.0 to 2.3: every number, formula and identity again, without the book's own programs.
The objects are built and counted; C and P below are counts, not formulas."""
import itertools as I, math, sys
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
bad = []
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name); bad.append(name) if not c else None
f = math.factorial
@lru_cache(None)
def C(n, k): return sum(1 for _ in I.combinations(range(n), k)) if 0 <= k <= n else 0
@lru_cache(None)
def P(n, k): return sum(1 for _ in I.permutations(range(n), k)) if 0 <= k <= n else 0
# 2.1
ok('codes, subsets 2^n', all(len(set(I.product('01', repeat=n))) == 2**n == sum(C(n, k) for k in range(n+1)) for n in range(1, 11)))
cube = [(a, b) for a, b in I.combinations(range(8), 2) if bin(a ^ b).count('1') == 1]; ok('8 subsets, 12 edges: the cube', len(cube) == 12)
ok('queues n!, 0! = 1', all(P(n, n) == f(n) for n in range(8)))
ok('gloves n(n-1)', all(sum(l != r for l in range(n) for r in range(n)) == n*(n-1) for n in range(1, 9)))
ok('socks 2n(2n-2), picked up 2n(n-1)', all(sum(a//2 != b//2 for a, b in I.permutations(range(2*n), 2)) == 2*n*(2*n-2) and sum(a//2 != b//2 for a, b in I.combinations(range(2*n), 2)) == 2*n*(n-1) for n in range(1, 9)))
c = sum(1 for p in I.permutations(range(1, 11)) if (i := p.index(7)) < 8 and p[i+1] == 6 and p[i+2] == 2 and (j := p.index(3)) < 9 and p[j+1] == 1); ok('books 5040', c == 5040 == f(7))
A, B = {1, 3, 4}, {4, 5}; ok('table of A and B; columns 1 and 3', [i for i in range(1, 6) if i in A and i not in B] == [1, 3])
for n, k in ((1, 1), (2, 2), (3, 2), (2, 3), (3, 3), (2, 4), (4, 2)):
    T = list(I.product(range(2**n), repeat=k)); U = [0]*len(T); full = 2**n - 1
    for a, t in enumerate(T):
        for s in t: U[a] |= s
    ok(f'the four theorems, n={n}, k={k}', sum(all(t[j] & ~t[j+1] == 0 for j in range(k-1)) for t in T) == (k+1)**n
       and U.count(full) == (2**k-1)**n and sum(u == full and sum(bin(s).count('1') for s in t) == n for u, t in zip(U, T)) == k**n
       and sum(bin(u).count('1') for u in U) == n*(2**k-1)*2**(k*(n-1)) and len(T) == 2**(n*k))
# 2.2
ok('the three questions', all(P(n, k) == f(n)//f(n-k) and C(n, k) == f(n)//f(k)//f(n-k) for n in range(8) for k in range(n+1)))
ok('8, 7, 6 and the six teams', P(8, 3) == 8*7*6 and set(I.permutations((1, 2, 4))) == {(1,2,4),(1,4,2),(2,1,4),(2,4,1),(4,1,2),(4,2,1)})
ok('n!/m! permutations with 1..m in order', all(sum([x for x in p if x < m] == list(range(m)) for p in I.permutations(range(n))) == f(n)//f(m) for n in range(2, 8) for m in range(1, n)))
def words(c):
    c = tuple(x for x in c if x); return 1 if len(c) < 2 else sum(words(tuple(y-(i == j) for j, y in enumerate(c))) for i in range(len(c)))
ok('MISSISSIPPI 34650', sorted(Counter('MISSISSIPPI').values()) == [1, 2, 4, 4] and words((1, 2, 4, 4)) == 34650)
def perm(cyc, n):
    m = {i: i for i in range(1, n+1)}
    for z in cyc:
        for a, b in zip(z, z[1:] + z[:1]): m[a] = b
    return m
ok('(1 5)(2 4 3 7)', perm([(1, 5), (2, 4, 3, 7)], 7) == {1: 5, 2: 4, 3: 7, 4: 3, 5: 1, 6: 6, 7: 2})
tab = {(1,2,3): [], (1,3,2): [(2,3)], (2,1,3): [(1,2)], (2,3,1): [(1,2,3)], (3,1,2): [(1,3,2)], (3,2,1): [(1,3)]}
ok('table of S_3', len(tab) == 6 and all(tuple(perm(z, 3).values()) == p for p, z in tab.items()))
sym = lambda n: {tuple((s*i + r) % n for i in range(n)) for s in (1, -1) for r in range(n)}
ok('polygon: 2n symmetries, all of S_3 only for n = 3; (1 2) is none of the square', all(len(sym(n)) == 2*n and (len(sym(n)) < f(n)) == (n > 3) for n in range(3, 9)) and (1, 0, 2, 3) not in sym(4))
ok('with repetition: n^k and C(n+k-1,k)', all(len(set(I.product(range(n), repeat=k))) == n**k and len({tuple(sorted(t)) for t in I.product(range(n), repeat=k)}) == C(n+k-1, k) for n in range(1, 6) for k in range(1, 6)))
def power(terms, n):                          # expands (sum of variables with signs)^n as Counter of exponents
    r = Counter({(0,)*len(terms): 1})
    for _ in range(n):
        q = Counter()
        for e, c in r.items():
            for i, s in enumerate(terms): q[e[:i] + (e[i]+1,) + e[i+1:]] += c*s
        r = q
    return r
ok('binomial expansion', all(power((1, 1), n) == Counter({(k, n-k): C(n, k) for k in range(n+1)}) for n in range(1, 10)))
ok('(a-b)^n and the alternating sum', all(dict(power((1, -1), n)) == {(k, n-k): C(n, k)*(-1)**(n-k) for k in range(n+1)} and sum((-1)**k*C(n, k) for k in range(n+1)) == 0 for n in range(1, 10)))
for m, n in ((2, 5), (3, 4), (4, 4), (5, 3)):
    q = power((1,)*m, n); ok(f'm-nomial m={m}, n={n}: {len(q)} terms', all(c == f(n)//math.prod(map(f, e)) == words(e) for e, c in q.items()) and sum(q.values()) == m**n and len(q) == C(n+m-1, n))
ok('15 terms for m=3, n=4', len(power((1,)*3, 4)) == 15)
ok('cancelling in the proof', all(math.prod(C(n - sum(e[:i]), e[i]) for i in range(len(e))) == c for n in (5,) for e, c in power((1,)*3, n).items()))
# 2.3
N = 10; R = [(n, k, r) for n in range(1, N) for k in range(n+1) for r in range(k+1)]
def every(name, g, D=R): ok(name, all(g(*t) for t in D))
every('symmetry', lambda n, k, r: C(n, k) == C(n, n-k))
every('recurrence', lambda n, k, r: C(n, k) == C(n-1, k-1) + C(n-1, k))
every('two people out', lambda n, k, r: n < 2 or C(n, k) == C(n-2, k-2) + 2*C(n-2, k-1) + C(n-2, k))
every('Vandermonde, both forms (second sum to k)', lambda n, k, r: C(n, k) == sum(C(r, i)*C(n-r, k-i) for i in range(r+1)) == sum(C(r, k-i)*C(n-r, i) for i in range(k+1)))
ok('the Persian upper limit r is wrong: 0 for 5,3,1 (and for P)', sum(C(1, 3-i)*C(4, i) for i in range(2)) == 0 != C(5, 3) == 10 and sum(C(3, i)*P(1, 3-i)*P(4, i) for i in range(2)) == 0 != P(5, 3) == 60)
every('Vandermonde, second line of the algebraic proof', lambda n, k, r: r < 1 or k < 1 or C(n, k) == sum(C(r-1, j)*C(n-r, k-1-j) for j in range(r)) + sum(C(r-1, i)*C(n-r, k-i) for i in range(r)))
every('captain n 2^(n-1); two captains; captain and vice-captain', lambda n, k, r: sum(j*C(n, j) for j in range(n+1)) == F(n)*2**(n-1) and sum(j*j*C(n, j) for j in range(n+1)) == F(n*(n+1)*2**n, 4) and sum(j*(j-1)*C(n, j) for j in range(n+1)) == F(n*(n-1)*2**n, 4))
every('subteam', lambda n, k, r: sum(C(n, j)*C(j, r) for j in range(r, n+1)) == C(n, r)*2**(n-r))
every('S(n,r) = S(n-1,r-1) + 2S(n-1,r)', lambda n, k, r: r < 1 or (lambda S: S(n, r) == S(n-1, r-1) + 2*S(n-1, r))(lambda a, b: sum(C(a, j)*C(j, b) for j in range(a+1))))
every('k C(n,k) = n C(n-1,k-1)', lambda n, k, r: k*C(n, k) == n*C(n-1, k-1))
every('sum C(n,k)/(k+1)', lambda n, k, r: sum(F(C(n, j), j+1) for j in range(n+1)) == F(2**(n+1) - 1, n+1))
every('C(n,k) C(k,r)', lambda n, k, r: C(n, k)*C(k, r) == C(n, r)*C(n-r, k-r))
every('hockey stick', lambda n, k, r: sum(C(j, r) for j in range(r, n+1)) == C(n+1, r+1))
ok('hockey stick by the greatest element', all(Counter(max(s) for s in I.combinations(range(1, n+2), r+1)) == Counter({k+1: C(k, r) for k in range(r, n+1)}) for n in range(1, 9) for r in range(1, n+1)))
ok("Khayyam's triangle: rows 2 and 3, C(6,3) = 20 = 10 + 10, row sums", [C(2, k) for k in range(3)] == [1, 2, 1] and [C(3, k) for k in range(4)] == [1, 3, 3, 1] and C(6, 3) == 20 and C(5, 2) == C(5, 3) == 10)
ok('m = 2: the Sierpinski pattern (C(n,k) odd iff k is part of n in binary)', all((C(n, k) % 2 == 1) == (n & k == k) for n in range(16) for k in range(n+1)))
R = [t for t in R if t[0] < 8]
every('P recurrence', lambda n, k, r: P(n, k) == k*P(n-1, k-1) + P(n-1, k), R)
every('P two people out', lambda n, k, r: n < 2 or P(n, k) == k*(k-1)*P(n-2, k-2) + 2*k*P(n-2, k-1) + P(n-2, k), R)
every('P Vandermonde, both forms (second sum to k)', lambda n, k, r: P(n, k) == sum(C(k, i)*P(r, i)*P(n-r, k-i) for i in range(r+1)) == sum(C(k, i)*P(r, k-i)*P(n-r, i) for i in range(k+1)), R)
def girls(n, k, r): q = Counter(sum(x < r for x in p) for p in I.permutations(range(n), k)); return all(q[i] == C(k, i)*P(r, i)*P(n-r, k-i) for i in range(r+1))
every('P Vandermonde: the term i counts the teams with i girls', girls, [t for t in R if t[0] < 7])
print('\n%d wrong' % len(bad)); sys.exit(bool(bad))

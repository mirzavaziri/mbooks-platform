"""Sections 2.4 and 2.5: every numeric answer and every formula, recomputed without the book's own programs."""
import itertools as I, json, os, sys, math
from collections import Counter
from fractions import Fraction as Fr
from math import comb, factorial as f, gcd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from ccmd import *
bad = []; done = set()
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name); bad.append(name) if not c else None
ANS = {b['id']: b['lock']['answer'] for b in only(parse(open(SRC + '/fa/fa-2.md').read()), ['c2-05'])['blocks'] if 'answer' in b['lock']}
def ans(i, v, why=''):
    i = f'c2-05-{i:03}'; done.add(i); ok(f'{i} = {v} {why}', abs(float(ANS[i]) - float(v)) < 1e-6)
def C(a, b):                                   # also for negative a, zero for b < 0
    if b < 0: return 0
    r = Fr(1)
    for i in range(b): r = r * (a - i) / (i + 1)
    return int(r)
F = {-1: 0, 0: 1}
for i in range(1, 400): F[i] = F[i-1] + F[i-2]
R = range
def perms(n): return list(I.permutations(R(n)))
def cyc(p):
    s = set(); o = []
    for i in R(len(p)):
        if i not in s:
            c = []
            while i not in s: s.add(i); c.append(i); i = p[i]
            o.append(tuple(c))
    return o
P = {n: perms(n) for n in R(9)}
# ---- 2.4
coins = [[w for w in I.product('01', repeat=n) if '11' not in ''.join(w)] for n in R(1, 13)]
ok('coins: 2,3,5,8,13,21,34 = F_(n+1)', [len(x) for x in coins] == [F[n+1] for n in R(1, 13)] and [len(x) for x in coins[:7]] == [2, 3, 5, 8, 13, 21, 34])
def strs(n): return [t for L in R(n + 1) for t in I.product('134', repeat=L) if sum(map(int, t)) == n]
a = {n: len(strs(n)) for n in R(1, 13)}; a[0] = 1
ok('digits 1,3,4: first twelve', [a[n] for n in R(1, 13)] == [1, 1, 2, 4, 6, 9, 15, 25, 40, 64, 104, 169])
ok('lists for n=1..6', sorted(''.join(t) for t in strs(6)) == sorted('111111 1113 1131 1311 3111 33 114 141 411'.split()) and sorted(''.join(t) for t in strs(5)) == sorted('11111 113 131 311 14 41'.split()))
g = lambda n: a.get(n, 0) if n < 13 else a[n]
for n in R(13, 80): a[n] = a[n-1] + a[n-3] + a[n-4]
ok('a_n recurrence, convention', all(a[n] == g(n-1) + g(n-3) + g(n-4) for n in R(1, 13)))
ok('four claims', all(a[2*n+1] == a[2*n] + a[2*n-1] and a[2*n+2] == a[2*n+1] + a[2*n] + (-1)**(n+1) and a[2*n] == F[n]**2 and a[2*n+1] == F[n+1]**2 - F[n]**2 + (-1)**n for n in R(1, 38)))
M = lambda A, B: [[sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
X = Q = [[1, 1], [1, 0]]; pw = [None, Q]
for n in R(2, 30): X = M(X, Q); pw.append(X)
ok('F^2,F^3,F^4', pw[2:5] == [[[2, 1], [1, 1]], [[3, 2], [2, 1]], [[5, 3], [3, 2]]]); ok('F^n', all(pw[n] == [[F[n], F[n-1]], [F[n-1], F[n-2]]] for n in R(1, 30)))
ok('addition', all(F[n]*F[m] + F[n-1]*F[m-1] == F[n+m] for n in R(0, 60) for m in R(0, 60)))
ok('Cassini; 3F^2', all(F[n]*F[n-2] - F[n-1]**2 == (-1)**n and 3*F[n+1]**2 == F[n+2]**2 + F[n]**2 + 2*(-1)**(n+1) for n in R(1, 100)))
ok('13*5-8^2=1; Brahmagupta', 13*5-64 == 1 and all((a1*a1+b*b)*(c*c+d*d) == (a1*c-b*d)**2+(a1*d+b*c)**2 == (a1*c+b*d)**2+(a1*d-b*c)**2 for a1, b, c, d in I.product(R(-3, 4), repeat=4)))
ok('gcd(u_n,u_m)', all(gcd(F[n-1], F[m-1]) == F[gcd(n, m)-1] for n in R(1, 70) for m in R(1, 70))); ok('coprime', all(gcd(F[n], F[n-1]) == 1 for n in R(1, 200)))
D = [sum(all(p[i] != i for i in R(n)) for p in P[n]) for n in R(9)]
for n in R(9, 21): D.append(sum((-1)**k * f(n) // f(k) for k in R(n+1)))
ok('D_n two recurrences', all(D[n] == (n-1)*(D[n-1]+D[n-2]) for n in R(2, 21)) and all(D[n] == n*D[n-1] + (-1)**n for n in R(1, 21)))
ok('1/e, 37 per cent, nearest integer', abs(1/math.e - .3679) < 5e-5 and all(D[n] == round(f(n)/math.e) for n in R(1, 16)) and round(100*D[8]/f(8)) == 37)
ok('the two permutations of 7', {1, 3, 6, 2, 5, 4, 7} == set(R(1, 8)) and set(R(1, 8)) - {1, 4, 2, 5, 3, 7} == {6})
def sols(n, low): return Counter({(): 0}) if not low else [x for x in I.product(*[R(l, n+1) for l in low]) if sum(x) == n]
ok('flowers 495, 220, 2380, 126', (len(sols(13, [1]*5)), len(sols(13, [1]*4)), len(sols(13, [0]*5)), len(sols(13, [2, 1, 1, 3, 1]))) == (495, 220, 2380, 126) == (comb(12, 4), comb(12, 3), comb(17, 13), comb(9, 4)) and comb(17, 4) == 2380)
ok('natural, whole-number solutions', all(len(sols(n, [1]*k)) == comb(n-1, k-1) and len(sols(n, [0]*k)) == comb(n+k-1, n) for n in R(1, 8) for k in R(1, 5)))
ok('(a+b+c)^4 has 15 terms', len({tuple(sorted(t)) for t in I.product('abc', repeat=4)}) == 15 == comb(6, 2))
comp = lambda n: [tuple(x) for k in R(1, n+1) for x in sols(n, [1]*k)]
ok('compositions 2^(n-1); 8 against 35', [len(comp(n)) for n in R(1, 8)] == [2**(n-1) for n in R(1, 8)] and len(comp(4)) == 8 and len(sols(4, [0]*4)) == 35 == f(7)//(f(4)*f(3)))
ok('1+2+1 has FOUR partners', sorted(x for x in sols(4, [0]*4) if tuple(y for y in x if y) == (1, 2, 1)) == sorted([(1, 2, 1, 0), (1, 2, 0, 1), (1, 0, 2, 1), (0, 1, 2, 1)]))
ok('the five types for 4', {tuple(sorted(x)) for x in sols(4, [0]*4)} == {(0, 0, 0, 4), (0, 0, 1, 3), (0, 0, 2, 2), (0, 1, 1, 2), (1, 1, 1, 1)})
ok('code of 2+3+5+2+1', ''.join(str((i+1) % 2)*x for i, x in enumerate((2, 3, 5, 2, 1))) == '1100011111001')
Cat = [1]
for n in R(12): Cat.append(sum(Cat[k]*Cat[n-k] for k in R(n+1)))
O = [0, 1]
for n in R(1, 11): O.append(2*(2*n-1)*O[n])
ok('Catalan = formula = difference = O_n/n!', all(Cat[n] == Fr(comb(2*n, n), n+1) == comb(2*n, n) - C(2*n, n-1) == Fr(O[n+1], f(n+1)) for n in R(11)))
ok('Catalan chain', all(Fr(O[n+1], f(n+1)) == Fr(2*(2*n-1), n+1)*Fr(comb(2*n-2, n-1), n) == Fr(2*(2*n-1)*f(2*n-2), (n+1)*n*f(n-1)**2) == Fr(f(2*n), (n+1)*f(n)**2) for n in R(1, 11)))
def walk(dx, dy): return {w for w in I.product('RU', repeat=dx+dy) if w.count('R') == dx}
ok('grid', all(len(walk(m-1, n-1)) == comb(m+n-2, m-1) for n in R(1, 6) for m in R(1, 7)) and len(walk(5, 3)) == 56 and tuple('RRURRUUR') in walk(5, 3))
rect = lambda n, m: [(h, w) for h in R(1, n+1) for w in R(1, m+1) for _ in R((n-h+1)*(m-w+1))]
ok('rectangles', all(len(rect(n, m)) == comb(n+1, 2)*comb(m+1, 2) for n in R(1, 7) for m in R(1, 7)) and len(rect(8, 8)) == 1296)
# ---- 2.5
sub = lambda n: list(R(2**n))
ans(4, sum(A & B == A for A in sub(5) for B in sub(5))); ok('  A1..Ak: (k+1)^n', sum(A & B == A and B & E == B for A in sub(4) for B in sub(4) for E in sub(4)) == 4**4)
sep = lambda n, k, m: sum(all(y-x >= m for x, y in zip(s, s[1:])) for s in I.combinations(R(n), k))
ans(5, sep(10, 4, 2)); ok('  formula', all(sep(n, k, 2) == C(n-k+1, k) if n-k+1 >= 0 else 1 for n in R(1, 11) for k in R(1, n+1)))
ans(6, sep(20, 4, 3)); ok('  formula', all(sep(n, k, m) == comb(max(0, n-(m-1)*(k-1)), k) for n in R(1, 11) for k in R(1, 5) for m in R(1, 5)))
ok('007, 008', all(sum(s >> k & 1 for s in sub(6)) == 32 and sum(s.bit_length() == k+1 for s in sub(6)) == 2**k for k in R(6)) and all(sum(2**k for k in R(n)) == 2**n-1 for n in R(1, 20)))
T = [(i, j, k) for i in R(1, 11) for j in R(i, 11) for k in R(j, 11)]; ans(9, len(T)); ok('  hint: i-1 + (j-i) + (k-j) + (n-k) = n-1', all((i-1)+(j-i)+(k-j)+(10-k) == 9 for i, j, k in T) and len({(i, j+1, k+2) for i, j, k in T}) == comb(12, 3))
bk = 'c'*5+'n'*13+'g'*10; ans(10, sum(x != y for x, y in I.combinations(bk, 2)))
tab = lambda n, k: sum(all((y-x) % n not in (1, n-1) for x, y in I.combinations(s, 2)) for s in I.combinations(R(n), k))
ans(11, tab(10, 3)); ok('  formula', all(tab(n, k) == comb(n-k-1, k-1) + comb(n-k, k) == Fr(n, n-k)*comb(n-k, k) for n in R(3, 11) for k in R(1, n//2+1)))
ans(12, sum(bin(A & B).count('1') == 1 for A in sub(6) for B in sub(6))); ok('  3^n', all(sum(A & B == 0 for A in sub(n) for B in sub(n)) == 3**n for n in R(7)))
d4 = [str(x) for x in R(1000, 10000)]; ans(13, sum(all(x < y for x, y in zip(s, s[1:])) for s in d4)); ok('  decreasing 714', sum(all(x >= y for x, y in zip(s, s[1:])) for s in d4) == 714 == comb(13, 4)-1)
S4 = list(I.combinations(R(1, 11), 4)); ans(14, S4.index((2, 5, 7, 9))+1); ok('  groups 84, 21+15, 4, 1', (sum(s[0] < 2 for s in S4), sum(s[0] == 2 and s[1] < 5 for s in S4), sum(s[:2] == (2, 5) and s[2] < 7 for s in S4), sum(s[:3] == (2, 5, 7) and s[3] < 9 for s in S4)) == (comb(9, 3), comb(7, 2)+comb(6, 2), 4, 1) == (84, 36, 4, 1)); ok('  example', [''.join(map(str, s)) for s in I.combinations(R(1, 5), 2)] == '12 13 14 23 24 34'.split())
def mats(n, r):
    st = Counter({(0,)*n: 1}); rows = [tuple(int(i in s) for i in R(n)) for s in I.combinations(R(n), r)]
    for _ in R(n):
        nx = Counter()
        for s, c in st.items():
            for w in rows:
                t = tuple(x+y for x, y in zip(s, w))
                if max(t) <= r: nx[tuple(sorted(t))] += c
        st = nx
    return st[(r,)*n]
ans(16, mats(4, 2)); ok('  n!; 0,1,6,90,2040', [mats(n, 1) for n in R(1, 6)] == [f(n) for n in R(1, 6)] and [mats(n, 2) for n in R(2, 6)] == [1, 6, 90, 2040])
m3 = [0, 0] + [mats(n, 3) for n in R(3, 7)]; ans(17, m3[-1])
def for3(n): return Fr(1, 6**n)*sum(Fr((-1)**b*f(n)**2*f(b+3*c)*2**a_*3**b, f(a_)*f(b)*f(c)**2*6**c) for a_ in R(n+1) for b in R(n+1-a_) for c in [n-a_-b])
ok('  formula with (n!)^2', [for3(n) for n in R(1, 7)] == m3 and mats(5, 3) == 2040)
big = lambda n, k: sum(sum(len(c) > 1 for c in cyc(p)) == k for p in P[n])
ans(18, big(6, 2)); ans(19, sum(sorted(map(len, cyc(p))) == [1, 1, 1, 4] for p in P[7]), 'one cycle of 4'); ok('  C(n,k)(k-1)!', 210 == comb(7, 4)*f(3))
p1 = [tuple(x+1 for x in p) for p in P[7]]; ans(20, ''.join(map(str, p1[999])))
inord = lambda p: [x for x in p if x in (1, 3, 6)] == [1, 6, 3]; ans(21, sum(inord(p) for p in P[8])); ok('  12367458 holds 274', [x for x in '12367458' if x in '274'] == list('274'))
ans(23, len({tuple(sorted(set(v)).index(x) for x in v) for v in I.product(R(5), repeat=5)})); h = [1]
for n in R(1, 6): h.append(sum(comb(n, k)*h[n-k] for k in R(1, n+1)))
ok('  recurrence', h[5] == 541)
def spl(p, A): b = [x in A for x in p]; return 0 < sum(b) and (len(b)-b[::-1].index(True)-b.index(True)) != sum(b)
sets = lambda n: [set(s) for k in R(n+1) for s in I.combinations(R(n), k)]
ans(24, sum(spl(P[5][77], A) for A in sets(5))); ok('  same for every permutation; example; n!-a!(n-a+1)!', all(sum(spl(p, A) for A in sets(4)) == 2**4-1-10 for p in P[4]) and spl((1, 3, 5, 4, 2), {1, 2, 3}) and not spl((1, 3, 5, 4, 2), {3, 4, 5}) and all(sum(spl(p, A) for p in P[5]) == 120-f(len(A))*f(6-len(A)) for A in sets(5) if A))
for n in (3, 4, 5):
    fam = [A for A in sets(n) if 2 <= len(A) < n]; cov = [frozenset(i for i, A in enumerate(fam) if spl(p, A)) for p in P[n]]
    ok(f'025, n={n}', all(any(set(q) <= c for c in cov) for q in I.combinations_with_replacement(R(len(fam)), n-2)))
G = list(I.combinations(R(6), 2)); ans(26, len(G), 'construction: one lock for each pair'); ok('  it works; each pair needs its own lock', all(bool([g for g in G if set(g) >= set(t)]) == (len(t) < 3) for k in (2, 3) for t in I.combinations(R(6), k)) and all(len(set(x) | set(y)) >= 3 for x, y in I.combinations(G, 2)))
def tr(n, x, y): q = list(R(n)); q[x], q[y] = y, x; return q
def prod(n, L):
    r = list(R(n))
    for q in reversed(L): r = [q[x] for x in r]
    return r
ok('027', all(prod(k, [tr(k, 0, j) for j in R(k-1, 0, -1)]) == [(i+1) % k for i in R(k)] for k in R(2, 9)))
t = [sum(all(p[p[i]] == i for i in R(n)) for p in P[n]) for n in R(9)]; ans(28, t[6]); ok('  recurrence, formula', all(t[n+1] == t[n]+n*t[n-1] for n in R(1, 8)) and all(t[n] == sum(comb(n, 2*k)*f(2*k)//(2**k*f(k)) for k in R(n//2+1)) for n in R(9)))
for n in R(1, 8):
    q = Counter(sum(p[i] == i for i in R(n)) for p in P[n])
    if not (all(q[k] == comb(n, k)*D[n-k] for k in R(n+1)) and q[n-1] == 0 and sum(q.values()) == f(n) == sum(k*v for k, v in q.items()) and D[n] == sum((k-1)*q[k] for k in R(2, n+1))): ok(f'029, n={n}', False)
ok('029', True); ans(30, round(D[10]/f(10), 6)); ok('  sum', all(Fr(D[n], f(n)) == sum(Fr((-1)**k, f(k)) for k in R(n+1)) for n in R(15)))
def groups(s, k): return 1 if not s else sum(groups([x for x in s[1:] if x not in c], k) for c in I.combinations(s[1:], k-1))
ans(31, groups(list(R(10)), 2)); ok('  formula', all(groups(list(R(k*n)), k) == f(k*n)//(f(k)**n*f(n)) for k, n in ((2, 4), (3, 3), (4, 2))))
tb = lambda n: sum(all((p.index(2*i)-p.index(2*i+1)) % (2*n) in (1, 2*n-1) for i in R(n)) for p in I.permutations(R(2*n)) if p[0] == 0)
ok('  couples n=2..4', all(tb(n) == f(n-1)*2**n for n in (3, 4))); ans(32, f(4)*2**5)
ok('034', all(k*comb(n, k) == n*C(n-1, k-1) and (n-k)*comb(n, k) == n*comb(n-1, k) for n in R(1, 12) for k in R(n+1))); ans(35, sum(comb(10, k)**2 for k in R(11))); ok('  C(2n,n)', comb(20, 10) == 184756)
ok('036', all(sum(comb(2*n+1, k) for k in R(n+1)) == sum(comb(n+k, k)*2**(n-k) for k in R(n+1)) == 4**n for n in R(15)))
ok('037 first', all(sum(C(l-k, m)*C(s, k-n)*(-1)**k for k in R(l+1)) == (-1)**(l+m)*C(s-m-1, l-m-n) for l in R(7) for m in R(6) for n in R(6) for s in R(-5, 9)))
ok('037 old form wrong', any(sum(C(l-k, m)*C(s, k-n)*(-1)**k for k in R(l+1)) != (-1)**(l+m)*C(s-m-l, l-m-n) for l in R(5) for m in R(5) for n in R(5) for s in R(6)))
ok('037 second', all(sum(C(l-k, m)*C(q+k, n) for k in R(l+1)) == C(l+q+1, m+n+1) for l in R(8) for m in R(7) for n in R(7) for q in R(n+1)))
dx = lambda a, b, c, lo: sum((-1)**abs(k)*C(a+b, a+k)*C(b+c, b+k)*C(c+a, c+k) for k in R(lo, 9)); ans(38, dx(2, 2, 2, -9)); ok('  Dixon; 7 against 6', all(dx(a_, b, c, -9) == f(a_+b+c)//(f(a_)*f(b)*f(c)) for a_, b, c in I.product(R(6), repeat=3)) and dx(1, 1, 1, 0) == 7 and dx(1, 1, 1, -9) == 6)
ok('039, 043', all(C(n-1, k-1)*C(n, k+1)*C(n+1, k) == C(n-1, k)*C(n+1, k+1)*C(n, k-1) and gcd(C(n-1, k-1), C(n, k+1), C(n+1, k)) == gcd(C(n-1, k), C(n+1, k+1), C(n, k-1)) for n in R(1, 40) for k in R(1, n+1)))
s40 = lambda n: sum(C(C(k, 2), 2)*C(2*n-k, n) for k in R(n+1)); ans(40, s40(6)); ok('  identity', all(C(C(k, 2), 2) == 3*C(k+1, 4) and s40(k) == 3*C(2*k+2, k+5) for k in R(14)))
tri = {(1, 1): 1}
for n in R(2, 15):
    for k in R(1, n+1): tri[n, k] = n if k in (1, n) else tri[n-1, k-1]+tri[n-1, k]
ok('041', all(v == C(n+1, k)-C(n-1, k-1) for (n, k), v in tri.items()) and [tri[4, k] for k in R(1, 5)] == [4, 7, 7, 4] and [tri[3, k] for k in R(1, 4)] == [3, 4, 3])
g42 = lambda n: gcd(*[comb(2*n, j) for j in R(1, 2*n, 2)]); ans(42, g42(12)); ok('  sum, power of 2 in 2n', all(sum(comb(2*n, j) for j in R(1, 2*n, 2)) == 2**(2*n-1) and g42(n) == (2*n) & (-2*n) for n in R(1, 40)))
ok('044', all(sum(Fr(comb(n+k, k), 2**k) for k in R(n+1)) == 2**n and sum(Fr(comb(n+k, k), 2**(n+k+1)) for k in R(n+1)) == Fr(1, 2) for n in R(15)))
sh = lambda n: sum(0 <= 3*n-x-y <= 2*n for x in R(2*n+1) for y in R(2*n+1)); ans(46, sh(5)); ok('  3n^2+3n+1', all(sh(n) == 3*n*n+3*n+1 for n in R(12)))
ok('047', all(len({(sum(x < n for x in s),)+tuple(x for x in s if x >= n) for s in I.combinations(R(3*n+1), n)}) == 4**n for n in R(1, 5)))
ans(48, sum(all(x % 2 for x in s) for s in sols(10, [1]*4))); ans(49, sum(all(x <= y for x, y in zip(v, v[1:])) for v in I.product(R(4), repeat=5)))
ans(50, len(set(I.permutations('XXYYYZZZZ')))); po = {0: 1}
for _ in R(100):
    nx = Counter()
    for e, c in po.items():
        for q in (0, 3, 7, 9):
            if e+q <= 19: nx[e+q] += c
    po = nx
ans(51, po[19]); ok('  two solutions', [(x, y, z) for x in R(7) for y in R(3) for z in R(3) if 3*x+7*y+9*z == 19] == [(1, 1, 1), (4, 1, 0)])
w01 = lambda n: Counter(''.join(w).count('01') for w in I.product('01', repeat=n)); ans(53, w01(10)[3]); ok('  formula', all(w01(n)[m] == comb(n+1, 2*m+1) for n in R(1, 11) for m in R(n)))
z = [sum('00' not in ''.join(w) for w in I.product('012', repeat=n)) for n in R(1, 9)]; ans(54, z[7]); ok('  recurrence', z[:2] == [3, 8] and all(z[i] == 2*z[i-1]+2*z[i-2] for i in R(2, 8)))
def dom(n, full=0, col=0):                     # cell by cell on a 2 x n board
    cells = [(c, r) for c in R(n) for r in R(2)]
    def go(u):
        e = next((x for x in cells if x not in u), None)
        return 1 if e is None else sum(go(u | {e, q}) for q in ((e[0]+1, e[1]), (e[0], e[1]+1)) if q in cells and q not in u)
    return go(frozenset())
ans(55, dom(10)); ok('  F_n', all(dom(n) == F[n] for n in R(1, 11)))
Z = Counter(); rep = {}
for w in I.product('01', repeat=11):
    s = ''.join(w)
    if '11' not in s: v = sum(F[i+1] for i, x in enumerate(reversed(s)) if x == '1'); Z[v] += 1; rep[v] = s.lstrip('0')
ans(56, rep[100]); ok('  unique; 28', all(Z[v] == 1 for v in R(F[12])) and len(Z) == F[12] and rep[28] == '1001010')
phi = (1+5**.5)/2; fl = lambda n: math.floor(phi*n+.5); ok('057 explicit answer', fl(1) == 2 and all(fl(fl(n)) == fl(n)+n and fl(n) < fl(n+1) for n in R(1, 20000)))
val = lambda s: sum(F[i+1] for i, x in enumerate(reversed(s)) if x == '1'); ok('057 a zero at the end', all(val(rep[val(rep[n]+'0')]+'0') == val(rep[n]+'0')+n for n in R(1, 50)))
def chords(p): return 1 if not p else sum(chords(p[1:i])*chords(p[i+1:]) for i in R(1, len(p), 2))
ans(59, chords(list(R(12)))); below = lambda n: sum(all(w[:i].count('U') <= w[:i].count('R') for i in R(2*n+1)) for w in walk(n, n)); ans(60, below(5)); ok('  fourteen for n=4; C_n', below(4) == 14 and all(below(n) == Cat[n] for n in R(1, 7)))
def wf(s):
    while '()' in s: s = s.replace('()', '')
    return not s
ok('  well-formed', wf('(()())()') and len('(()())()') == 8 and all(sum(wf(''.join(s)) for s in I.product('()', repeat=2*n)) == Cat[n] for n in R(1, 7))); ans(62, sum(wf(''.join(s)) for s in I.product('()', repeat=16))); ans(63, len(rect(8, 8))); ok('  1092 are not squares', sum(x != y for x, y in rect(8, 8)) == 1296-204)
ok('all answers visited: ' + str(len(done)), done == set(ANS)); print('WRONG:', bad) if bad else print('everything agrees'); sys.exit(bool(bad))

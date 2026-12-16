"""Sections 3.4 to 3.6: every number, formula and identity again, without the book's own programs.
Arrangements, set partitions, permutations, queues, tables and paths are built and counted; the formulas are then compared with them."""
import itertools as I, math
from fractions import Fraction as F
from functools import lru_cache
bad = []
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name, flush=True); bad.append(name) if not c else None
f = math.factorial; sgn = lambda k: -1 if k % 2 else 1
def C(n, k): return math.comb(n, k) if 0 <= k <= n else 0
# ---- objects
def setparts(r):                     # all partitions of {0..r-1}, as lists of blocks
    P = [[]]
    for x in range(r): P = [q for p in P for q in [p + [[x]]] + [p[:i] + [p[i] + [x]] + p[i+1:] for i in range(len(p))]]
    return P
def ncyc(p):
    s, c = set(), 0
    for i in range(len(p)):
        c += i not in s
        while i not in s: s.add(i); i = p[i]
    return c
R = 8
S = [[0]*(R+3) for _ in range(R+1)]; c = [[0]*(R+3) for _ in range(R+1)]
for r in range(R+1):
    for p in setparts(r): S[r][len(p)] += 1
    for p in I.permutations(range(r)): c[r][ncyc(p)] += 1
def parts(r, top=None):              # partitions of the number r as nonincreasing tuples
    if r == 0: yield (); return
    for x in range(min(r, top or r), 0, -1):
        for q in parts(r-x, x): yield (x,) + q
Pi = lambda r, n: sum(len(q) == n for q in parts(r))
ff = lambda x, r: math.prod(x-i for i in range(r)); rf = lambda x, r: math.prod(x+i for i in range(r))
# ---- 3.4
def eight(r, n):
    o = [set() for _ in range(8)]
    for g in I.product(range(n), repeat=r):
        B = [tuple(i for i in range(r) if g[i] == b) for b in range(n)]; z = tuple(map(len, B))
        for j, v in enumerate((g, tuple(sorted(B)), z, tuple(sorted(z)))):
            o[2*j+1].add(v)
            if all(z): o[2*j].add(v)
    return list(map(len, o))
onto = lambda r, n: sum(sgn(k)*C(n, k)*(n-k)**r for k in range(n+1))
def formulas(r, n): return [onto(r, n), n**r, F(onto(r, n), f(n)), sum(S[r][k] for k in range(1, min(n, r)+1)), C(r-1, n-1), C(r+n-1, r), Pi(r, n), Pi(r+n, n)]
ok('the eight questions, built, for all r <= 7, n <= 4', all(eight(r, n) == formulas(r, n) for r in range(1, 8) for n in range(1, 5)))
ok('the table for r = 8, n = 4', eight(8, 4) == formulas(8, 4) == [40824, 65536, 1701, 2795, 35, 165, 5, 15])
ok('S(r,n) = onto/n!', all(S[r][n]*f(n) == onto(r, n) for r in range(1, R+1) for n in range(1, R+1)))
ok('the partitions of 8 into 4 and of 10 into 3', sorted(q for q in parts(8) if len(q) == 4) == [(2,2,2,2), (3,2,2,1), (3,3,1,1), (4,2,1,1), (5,1,1,1)] and [q for q in parts(10) if len(q) == 3] == [(8,1,1), (7,2,1), (6,3,1), (6,2,2), (5,4,1), (5,3,2), (4,4,2), (4,3,3)])
ok('recurrence of Pi', all(Pi(r, n) == sum(Pi(r-n, k) for k in range(n+1)) for r in range(1, 19) for n in range(1, r+1)) and Pi(0, 0) == 1 and Pi(8, 4) == sum(Pi(4, k) for k in (1, 2, 3, 4)))
ok('the lines of Pi(10,3)', [Pi(7, 1), Pi(7, 2), Pi(7, 3)] == [1, 3, 4] and 3 == 1+Pi(3, 1)+Pi(3, 2) == Pi(5, 1)+Pi(5, 2) and 4 == Pi(4, 1)+Pi(4, 2)+Pi(4, 3) == 1+Pi(2, 1)+Pi(2, 2)+Pi(1, 1))
ok('1 to n boxes: 2^(r-1) for n = r', all(sum(C(r-1, n-1) for n in range(1, r+1)) == 2**(r-1) for r in range(1, 12)))
for t in ((3, 2, 1, 2), (2, 3, 1, 2), (2, 2, 2, 2)): assert sum(t) == 8
# ---- 3.5
ok("Stirling's formula for 10!: less than 1 %", 0 < 1-(10/math.e)**10*math.sqrt(20*math.pi)/f(10) < .01)
printed = '1 234,2 134,3 124,4 123,1 243,2 143,3 142,4 132,12 34,13 24,14 23'.split(',')
def perm(t):
    p = {}
    for z in t.split(): p.update({z[i]: z[(i+1) % len(z)] for i in range(len(z))})
    return tuple(p[k] for k in '1234')
ok('the 11 printed cases are the permutations with two cycles', len({perm(t) for t in printed}) == 11 == c[4][2] and all(ncyc([int(x)-1 for x in perm(t)]) == 2 for t in printed))
ok('both triangles as printed', [S[r][1:r+1] for r in range(1, 7)] == [[1], [1, 1], [1, 3, 1], [1, 7, 6, 1], [1, 15, 25, 10, 1], [1, 31, 90, 65, 15, 1]] and [c[r][1:r+1] for r in range(1, 7)] == [[1], [1, 1], [2, 3, 1], [6, 11, 6, 1], [24, 50, 35, 10, 1], [120, 274, 225, 85, 15, 1]])
RR = range(2, R+1)
ok('the two recurrences', all(S[r][n] == S[r-1][n-1]+n*S[r-1][n] and c[r][n] == c[r-1][n-1]+(r-1)*c[r-1][n] for r in RR for n in range(2, R+1)))
PP = lambda r, n: sum(1 for _ in I.permutations(range(r), n))
ok('P(r,n) = nP(r-1,n-1)+P(r-1,n), and Pascal', all(PP(r, n) == n*PP(r-1, n-1)+PP(r-1, n) and C(r, n) == C(r-1, n-1)+C(r-1, n) for r in RR for n in range(1, r+1)))
ok('special values', all(S[r][2] == 2**(r-1)-1 and S[r][r-1] == C(r, 2) == c[r][r-1] and c[r][r] == S[r][r] == 1 and c[r][1] == f(r-1) for r in RR))
# polynomials: equal at more points than their degree
X = range(-12, 13)
co = lambda a, x: sum(v*x**(len(a)-i) for i, v in enumerate(a))
down = [[1], [1,-1], [1,-3,2], [1,-6,11,-6], [1,-10,35,-50,24], [1,-15,85,-225,274,-120]]
ok('the twelve factorial powers as printed', all(ff(x, r) == co(down[r-1], x) and rf(x, r) == co([abs(v) for v in down[r-1]], x) for r in range(1, 7) for x in X))
ok('(-x) falling and rising', all(ff(-x, r) == sgn(r)*rf(x, r) and rf(-x, r) == sgn(r)*ff(x, r) for r in range(1, 9) for x in X))
ok('rising and falling powers by the first kind', all(rf(x, r) == sum(c[r][k]*x**k for k in range(1, r+1)) and ff(x, r) == sum(sgn(r-k)*c[r][k]*x**k for k in range(1, r+1)) for r in range(1, 9) for x in X))
ok('coloured cycles: n+i-1 choices', all(sum(n**ncyc(p) for p in I.permutations(range(r))) == rf(n, r) for r in range(1, 7) for n in range(1, 5)))
low = [[1], [1,1], [1,3,1], [1,6,7,1], [1,10,25,15,1], [1,15,65,90,31,1]]
ok('powers by falling powers as printed', all(x**r == sum(v*ff(x, r-i) for i, v in enumerate(low[r-1])) for r in range(1, 7) for x in X) and all(x**3 == ff(x, 3)+3*x*x-2*x and x**4 == ff(x, 4)+6*x**3-11*x*x+6*x for x in X))
ok('powers by the second kind; x^k(x-k)', all(x**r == sum(S[r][k]*ff(x, k) for k in range(1, r+1)) and ff(x, r)*(x-r) == ff(x, r+1) for r in range(1, 9) for x in X))
# ---- 3.6: inclusion and exclusion
import random; random.seed(3)
def exact(A, m):
    n = len(A); Sk = lambda k: sum(len(set.intersection(*q)) for q in I.combinations(A, k))
    U = set().union(*A)
    return sum(sum(x in a for a in A) == m for x in U) == sum(sgn(k-m)*C(k, m)*Sk(k) for k in range(m, n+1))
ok('exactly m sets', all(exact([set(random.sample(range(30), random.randint(1, 25))) for _ in range(n)], m) for n in range(1, 6) for m in range(1, n+1) for _ in range(15)) and all(sum(sgn(k-m)*C(k, m)*C(r, k) for k in range(m, r+1)) == (r == m) for m in range(1, 8) for r in range(m, 12)))
def count(total, ranges):
    w = {0: 1}
    for a in ranges:
        v = {}
        for s, q in w.items():
            for x in a:
                if s+x <= total: v[s+x] = v.get(s+x, 0)+q
        w = v
    return w.get(total, 0)
ok('c3-06-004: 1484', count(20, [range(1, 7), range(1, 8), range(4, 21), range(1, 21), range(1, 21)]) == 1484)
cut = {((1,1),(1,2)), ((1,4),(2,4)), ((2,5),(2,6))}
@lru_cache(None)
def path(x, y): return 1 if (x, y) == (0, 0) else sum(path(*q) for q in ((x-1, y), (x, y-1)) if min(q) >= 0 and (q, (x, y)) not in cut)
ok('c3-06-005: 617 of 924', path(6, 6) == 617 and C(12, 6) == 924)
ok('c3-06-007: 228571', sum(math.gcd(x, 210) == 1 for x in range(1, 10**6+1)) == 228571 and 0 < 10**6*F(48, 210)-228571 < 1)
ok('c3-06-008: 1806', sum(len(set(g)) == 3 for g in I.product(range(3), repeat=7)) == 1806)
ok('c3-06-009: 74460', sum({'1', '2', '3'} <= set('%06d' % x) for x in range(10**6)) == 74460)
# ---- permutations and couples
@lru_cache(None)
def D(n, r, k): return 0 if k < 0 or k > r or r < 0 else sum(sum(a == i for i, a in enumerate(p)) == k for p in I.permutations(range(n), r))
T3 = [(n, r, k) for n in range(1, 8) for r in range(1, n+1) for k in range(r+1)]
ok('D(n,r,k)', all(D(n, r, k) == F(C(r, k), f(n-r))*sum(sgn(i)*C(r-k, i)*f(n-k-i) for i in range(r-k+1)) for n, r, k in T3))
ok('D(5,3,.) = 32 21 6 1, sum 60', [D(5, 3, k) for k in range(4)] == [32, 21, 6, 1])
ok('c3-06-012, first', all(D(n, r, k) == C(r, k)*D(n-k, r-k, 0) for n, r, k in T3))
w = [(n, r, k) for n, r, k in T3 if D(n, r, k) != D(n-1, r-1, k-1)+(n-1)*D(n-1, r-1, k)+((r-1)*(D(n-2, r-2, k)-D(n-2, r-2, k-1)) if r > 1 else 0)]
ok('c3-06-012, second %s' % w[:6], not w)
ok('c3-06-013', all(D(n, n, k) == n*D(n-1, n-1, k)+sgn(n-k)*C(n, k) for n in range(1, 8) for k in range(n+1)) and all(C(k, t)*D(n, r, k) == C(r, t)*D(n-t, r-t, k-t) for n, r, k in T3 for t in range(r+1)) and all(D(n, r, k) == r*D(n-1, r-1, k)+D(n-1, r, k) for n, r, k in T3 if r < n))
De = [D(n, n, 0) for n in range(8)]
ok('c3-06-013, last; the old form gave 4 for 2', all(D(n, n-r, 0) == F(sum(C(r, i)*De[n-i] for i in range(r+1)), f(r)) for n in range(1, 8) for r in range(n+1)) and D(3, 1, 0) == 2 and [De[3], 2*De[2], De[1]] == [2, 2, 0])
circ = lambda m, k: sum(all((x+1) % m not in q for x in q) for q in map(set, I.combinations(range(m), k)))
ok('c3-06-014: 25', circ(10, 4) == 25 and all(circ(m, k) == F(m, k)*C(m-k-1, k-1) for m in range(2, 14) for k in range(1, m//2+1)))
def near(n, ring):
    o = [0]*(n+1)
    for p in I.permutations(range(2*n)) if not ring else ((0,)+q for q in I.permutations(range(1, 2*n))):
        o[sum(p[i]//2 == p[i+1]//2 for i in range(2*n-1)) + (ring and p[-1]//2 == p[0]//2)] += 1
    return o
row = {n: near(n, False) for n in range(1, 5)}; ring = {n: near(n, True) for n in range(2, 5)}
ok('couples in a queue: 240, 15744; round a table: 1920', row[3][0] == 240 and row[4][1] == 15744 and ring[4][1] == 1920)
ok('the two formulas', all(v[k] == sum(sgn(j-k)*C(j, k)*C(n, j)*2**j*f(2*n-j) for j in range(k, n+1)) for n, v in row.items() for k in range(n+1)) and all(v[k] == sum(sgn(j-k)*C(j, k)*C(n, j)*2**j*f(2*n-j-1) for j in range(k, n+1)) for n, v in ring.items() for k in range(n+1)))
d4 = [p for p in I.permutations(range(4)) if all(p[i] != i for i in range(4))]
ok('c3-06-018: 81', len(d4)**2 == 81)
tot = good = 0
for b in I.combinations(range(12), 3):
    rest = [i for i in range(12) if i not in b]
    for q in I.combinations(rest, 4):
        wh = [i for i in rest if i not in q]; tot += 1; good += not any(z[-1]-z[0] == len(z)-1 for z in (b, q, wh))
ok('c3-06-019: 25762 of 27720', (tot, good) == (27720, 25762) and sum(1 for b in range(10) for q in I.combinations([i for i in range(10) if i != b], 4)) == f(10)//(f(4)*f(5)))
T = lambda n: sum(all(p[i+1] != p[i]+1 for i in range(n-1)) for p in I.permutations(range(n)))
ok('c3-06-021: 2119', T(7) == 2119 and all(T(n) == De[n]+De[n-1] == sum(sgn(j)*C(n-1, j)*f(n-j) for j in range(n)) for n in range(1, 8)))
ok('c3-06-022: 426', all(sum(all(p[i] != i for i in range(m)) for p in I.permutations(range(n))) == sum(sgn(i)*C(m, i)*f(n-i) for i in range(m+1)) and sum(set(p[:m]) == set(range(m)) for p in I.permutations(range(n))) == f(m)*f(n-m) for n in range(2, 8) for m in range(1, n)) and sum(sgn(i)*C(3, i)*f(6-i) for i in range(4)) == 426)
gd = lambda n: sum(any(abs(p[i]-p[i+1]) == n for i in range(2*n-1)) for p in I.permutations(range(2*n)))
ok('c3-06-023 (and its bound for n <= 30)', all(2*gd(n) > f(2*n) for n in range(1, 5)) and all(2*(n*2*f(2*n-1)-C(n, 2)*4*f(2*n-2)) > f(2*n) for n in range(2, 31)))
ok('c3-06-024: 135', D(6, 6, 2) == 135 == 15*De[4])
# ---- arithmetic functions
phi = lambda m: sum(math.gcd(m, k) == 1 for k in range(1, m+1)); ph = [0]+[phi(m) for m in range(1, 901)]
dv = lambda m: [d for d in range(1, m+1) if m % d == 0]
def mu(m):
    s = 1
    for p in range(2, m+1):
        if m % p == 0:
            m //= p; s = -s
            if m % p == 0: return 0
    return s
mat = lambda n: sum(all(any(x >> j & 1 for x in q) for j in range(n)) for q in I.product(range(1, 2**n), repeat=n))
ok('c3-06-026: 265', mat(3) == 265 and all(mat(n) == sum(sgn(k)*C(n, k)*(2**(n-k)-1)**n for k in range(n+1)) for n in (1, 2, 3, 4)))
ok('c3-06-027, 028', all(ph[m*n]*ph[math.gcd(m, n)] == ph[m]*ph[n]*math.gcd(m, n) for m in range(1, 31) for n in range(1, 31)) and all(ph[m] % 2 == 0 for m in range(3, 901)))
ok('c3-06-029: no 14; 13 21 26 28 36 42 for 12', 14 not in ph and [m for m in range(1, 901) if ph[m] == 12] == [13, 21, 26, 28, 36, 42])
ap = lambda n: sum(all(v[i:]+v[:i] != v for i in range(1, n)) for v in (format(x, '0%db' % n) for x in range(2**n)))
A = {n: ap(n) for n in range(1, 13)}
ok('c3-06-030: 4020', A[12] == 4020 and all(A[n] == sum(mu(n//d)*2**d for d in dv(n)) and A[n] % n == 0 and sum(A[d] for d in dv(n)) == 2**n for n in A))
ok('c3-06-031, 032: 400, 3044', phi(1000) == 400 and sum(ph[1:101]) == 3044 and all(2*sum(ph[1:N+1])-1 == sum(math.gcd(a, b) == 1 for a in range(1, N+1) for b in range(1, N+1)) == sum(mu(d)*(N//d)**2 for d in range(1, N+1)) for N in (1, 2, 7, 30, 100)) and abs(6/math.pi**2-.608) < .0005)
nk = lambda m, k: len({min(v[i:]+v[:i] for i in range(m)) for v in I.product(range(k), repeat=m)})
ok('c3-06-033: 130', nk(6, 3) == 130 and all(nk(m, k) == F(sum(ph[m//d]*k**d for d in dv(m)), m) for m in range(1, 8) for k in (1, 2, 3)))
# ---- bounds, Bell, p(r)
Cn = lambda a, b: C(a, b) if a >= 0 else 0
ok('c3-06-035', all(count(r, [range(k+1)]*n) == sum(sgn(i)*C(n, i)*Cn(r-(k+1)*i+n-1, n-1) for i in range(n+9)) and count(r, [range(1, k+1)]*n) == sum(sgn(i)*C(n, i)*Cn(r-k*i-1, n-1) for i in range(n+9)) for k in range(1, 7) for n in range(1, 6) for r in range(1, 25)) and sum(sum(q) == 10 for q in I.product(range(1, 7), repeat=3)) == 27)
Bl = [sum(S[n]) for n in range(R+1)]
ok('c3-06-036: 203', Bl[6] == 203 and all(Bl[n+1] == sum(C(n, k)*Bl[k] for k in range(n+1)) for n in range(R)))
p = [1]+[0]*50
for x in range(1, 51):
    for s in range(x, 51): p[s] += p[s-x]
ok('c3-06-037: 204226', p[50] == 204226 and all(p[r] == sum(1 for _ in parts(r)) for r in range(20)))
# ---- Stirling numbers (the larger ones from the recurrences proved and checked above)
N = 41; s2 = [[0]*(N+2) for _ in range(N)]; s1 = [[0]*(N+2) for _ in range(N)]; s2[0][0] = s1[0][0] = 1
for r in range(1, N):
    for n in range(1, r+1): s2[r][n] = s2[r-1][n-1]+n*s2[r-1][n]; s1[r][n] = s1[r-1][n-1]+(r-1)*s1[r-1][n]
ok('the recurrences reproduce the counted numbers', all(s2[r][:9] == S[r][:9] and s1[r][:9] == c[r][:9] for r in range(R+1)))
Q = range(1, 25)
ok('c3-06-039, 040, 043, 044', all(s2[r][3] == F(3**(r-1)+1, 2)-2**(r-1) for r in Q) and all(s2[r][r-2] == C(r, 3)+3*C(r, 4) and s1[r][2] == f(r-1)*sum(F(1, i) for i in range(1, r)) and s1[r][r-2] == F(r*(r-1)*(r-2)*(3*r-1), 24) for r in Q if r > 1))
ok('c3-06-041, 042', all(sum(sgn(k)*C(n-1, k)*(n-1-k)**n for k in range(n)) == f(n-1)*C(n, 2) for n in Q) and all(sum(sgn(k)*C(n-2, k)*(n-2-k)**n for k in range(n-1)) == f(n-2)*(C(n, 3)+3*C(n, 4)) for n in Q if n > 1))
ok('c3-06-045, 047', all(sum(s1[r]) == f(r) and sum(sgn(n)*s1[r][n] for n in range(r+1)) == (-1 if r == 1 else 0) for r in Q))
ok('c3-06-046', all(sum(i**r for i in range(1, m+1)) == sum(s2[r][n]*C(m+1, n+1)*f(n) for n in range(1, r+1)) for r in range(1, 10) for m in range(1, 12)))
a = [[sgn(n)*s1[r][n] for n in range(12)] for r in range(12)]; b = [[sgn(n)*s2[r][n] for n in range(12)] for r in range(12)]
ok('c3-06-048: inverse matrices', all(sum(a[i][k]*b[k][j] for k in range(12)) == sum(b[i][k]*a[k][j] for k in range(12)) == (i == j) for i in range(12) for j in range(12)))
pr = [2, 3, 5, 7, 11, 13, 17, 19]
ok('c3-06-049, 050', all(s2[q][k] % q == s1[q][k] % q == 0 for q in pr for k in range(2, q)) and all(s1[q-1][k] % q == 1 for q in pr for k in range(1, q)) and all((rf(x, q)-x**q+x) % q == 0 for q in pr for x in range(q)))
ok('c3-06-051', all(s2[2*q-2][q] % q == s1[2*q-2][q] % q == 0 for q in pr[1:]) and s2[2][2] == s1[2][2] == 1 and all(s1[q][2] % q**2 == 0 and sum(F(1, i) for i in range(1, q)).numerator % q**2 == 0 for q in pr[2:]) and s1[3][2] % 9)
ok('c3-06-052', all(n**r == sum(f(len(q))*s2[r][len(q)] for k in range(1, n+1) for q in I.combinations(range(n), k)) == sum(C(n, k)*f(k)*s2[r][k] for k in range(1, r+1)) == sum(s2[r][k]*ff(n, k) for k in range(1, r+1)) for r in range(1, 9) for n in range(1, 9)))
ok('c3-06-053', all(s2[r+1][n] == sum(C(r, k)*s2[k][n-1] for k in range(r+1)) for r in range(20) for n in range(1, 22)))
# the answers stored in the book are the ones found here
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools')); from ccmd import *
W = {4:1484,5:617,7:228571,8:1806,9:74460,11:32,14:25,15:240,16:15744,17:1920,18:81,19:25762,21:2119,22:426,24:135,26:265,29:6,30:4020,31:400,32:3044,33:130,35:27,36:203,37:204226}
G = {int(q['id'][-3:]): int(q['lock']['answer']) for q in parse(open(SRC+'/en/en-3.md').read())['blocks'] if q['section'] == 'c3-06' and q['lock'].get('answer')}
ok('the %d stored answers' % len(G), G == W)
print('\n' + ('ALL RIGHT' if not bad else 'WRONG: ' + ', '.join(bad))); raise SystemExit(bool(bad))

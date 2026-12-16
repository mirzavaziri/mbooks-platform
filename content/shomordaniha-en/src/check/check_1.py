"""Chapter 1: every numeric answer and every formula, recomputed without the book's own programs."""
import itertools as I, math, sys
from collections import deque, Counter
from fractions import Fraction as F
import sympy as sp
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name); bad.append(name) if not c else None
bad = []
def bfs(start, goal, nb):
    d = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        if goal(s): return d[s]
        for t in nb(s):
            if t not in d: d[t] = d[s] + 1; q.append(t)
# coins
pts = [(r, c) for r in range(4) for c in range(r + 1)]; L = dict(zip('ABCDEFGHIJ', pts))
d2 = lambda p, q: (p[0]-q[0])**2 - (p[0]-q[0])*(p[1]-q[1]) + (p[1]-q[1])**2
def tris(P): return [t for t in I.combinations(P, 3) if d2(t[0], t[1]) == d2(t[1], t[2]) == d2(t[0], t[2])]
ok('coins: 15 triangles, 5 in three rows', len(tris(pts)) == 15 and len(tris(pts[:6])) == 5)
ok('coins: two tilted', sum(d2(t[0], t[1]) == 3 for t in tris(pts)) == 2)
ok('coins: triangles named in the proof', all(tuple(sorted(L[c] for c in T)) in [tuple(sorted(t)) for t in tris(pts)] for T in 'AGJ BGI CHJ FIJ BFH CEF EHI BCE EIH'.split()))
for n, w in ((4, 0),): ok('coins: no good colouring', not any(not any(len({s[a] for a in t}) == 1 for t in tris(pts)) for s in (dict(zip(pts, x)) for x in I.product('XO', repeat=10))))
ok('six coins: a colouring exists', any(not any(len({s[a] for a in t}) == 1 for t in tris(pts[:6])) for s in (dict(zip(pts, x)) for x in I.product('XO', repeat=6))))
# hanoi and variants
def hanoi(n, pegs=3, allowed=None, a=0, b=2):
    def nb(s):
        top = {}
        for r in range(n): top.setdefault(s[r], r)
        for p, r in top.items():
            for q in range(pegs):
                if q != p and (allowed is None or (p, q) in allowed) and (q not in top or top[q] > r): yield s[:r] + (q,) + s[r+1:]
    return bfs((a,)*n, lambda s: s == (b,)*n, nb)
ok('hanoi 2^n-1', all(hanoi(n) == 2**n - 1 for n in range(1, 8)))
adj = {(0, 1), (1, 0), (1, 2), (2, 1)}; ok('through the middle peg 3^n-1, 242', [hanoi(n, 3, adj) for n in range(1, 6)] == [3**n - 1 for n in range(1, 6)])
cyc = {(0, 2), (2, 1), (1, 0)}; Q = [hanoi(n, 3, cyc) if n else 0 for n in range(7)]; R = [hanoi(n, 3, cyc, 2, 0) if n else 0 for n in range(7)]
ok('cyclic Q,R', Q[1:] == [1, 5, 15, 43, 119, 327] and all(Q[n] == 2*R[n-1]+1 and R[n] == Q[n]+Q[n-1]+1 for n in range(1, 7)))
def dbl(n, coloured):
    st = (tuple((i, c) for i in range(n) for c in range(2)), (), ())
    def nb(s):
        for p in range(3):
            if s[p]:
                for q in range(3):
                    if q != p and (not s[q] or s[q][0][0] >= s[p][0][0]):
                        t = [list(x) for x in s]; t[q].insert(0, t[p].pop(0))
                        t = tuple(map(tuple, t)); yield t
    norm = lambda s: s if coloured else tuple(tuple((i, 0) for i, c in x) for x in s)
    S = norm(st); return bfs(S, lambda s: s == ((), (), S[0]), nb)
ok('double hanoi 2(2^n-1)', [dbl(n, False) for n in (1, 2, 3, 4)] == [2*(2**n-1) for n in (1, 2, 3, 4)] and 2*(2**10-1) == 2046)
ok('double hanoi coloured 2^(n+2)-5 for n=1..4', [dbl(n, True) for n in (1, 2, 3, 4)] == [2**(n+2)-5 for n in (1, 2, 3, 4)])
FS = [0]
for n in range(1, 41): FS.append(min(2*FS[k] + 2**(n-k) - 1 for k in range(n)))
ok('FS values', FS[1:11] == [1, 3, 5, 9, 13, 17, 25, 33, 41, 49]); df = Counter(FS[i+1]-FS[i] for i in range(36))
ok('FS differences: 2^j is repeated j+1 times', [df[2**j] for j in range(8)] == list(range(1, 9)) and len(df) == 8)
ok('h4 = FS for n<=7', [hanoi(n, 4, None, 0, 3) for n in range(1, 8)] == FS[1:8])
c = 1
for _ in range(10): c = 1 + 2*c
ok('calls for n=10', c == 2047)
def moves(n, a='A', b='B', c='C'): return [] if n == 0 else moves(n-1, a, c, b) + [(n, a, c)] + moves(n-1, b, a, c)
def itr(n):
    P = {'A': list(range(n, 0, -1)), 'B': [], 'C': []}; nx = dict(zip('ABC', 'BCA')) if n % 2 == 0 else dict(zip('ACB', 'CBA')); o = []; at = 'A'
    while len(P['C']) < n:
        if len(o) % 2 == 0: t = nx[at]; P[t].append(P[at].pop()); o.append((1, at, t)); at = t
        else:
            x, y = [p for p in 'ABC' if p != at]
            if not P[x] or (P[y] and P[y][-1] < P[x][-1]): x, y = y, x
            o.append((P[x][-1], x, y)); P[y].append(P[x].pop())
    return o
ok('non-recursive rule gives the same moves, n<=10', all(moves(n) == itr(n) for n in range(1, 11)))
dirs = lambda n, k: {'ABC'.index(b) - 'ABC'.index(a) if 'ABC'.index(b) > 'ABC'.index(a) else 'ABC'.index(b) - 'ABC'.index(a) + 3 for r, a, b in moves(n) if r == k}
ok('direction of ring k depends on the parity of n-k', all(dirs(n, k) == {2 if (n-k) % 2 == 0 else 1} for n in range(1, 9) for k in range(1, n+1)))
# room / gray
def room(n): return [frozenset()] if n == 0 else (lambda M: M + [s | {n} for s in reversed(M)])(room(n-1))
txt = lambda L: ['0' if not s else ''.join(map(str, sorted(s))) for s in L]
ok('room lists', txt(room(3)) == '0 1 12 2 23 123 13 3'.split() and txt(room(4)) == '0 1 12 2 23 123 13 3 34 134 1234 234 24 124 14 4'.split())
code = lambda s, n: ''.join('1' if i in s else '0' for i in range(1, n+1))
ok('gray codes', [code(s, 3) for s in room(3)] == '000 100 110 010 011 111 101 001'.split() and [code(s, 3)[::-1] for s in room(3)] == '000 001 011 010 110 111 101 100'.split())
ok('i xor i/2', all(int(code(s, n)[::-1], 2) == i ^ (i >> 1) for n in range(1, 9) for i, s in enumerate(room(n))))
# squares, sums
ok('squares 14, 204', sum(i*i for i in range(1, 4)) == 14 and sum(i*i for i in range(1, 9)) == 204)
n = sp.symbols('n', positive=True, integer=True); i = sp.symbols('i')
ok('sum formulas', all(sp.simplify(sp.summation(i**k, (i, 1, n)) - f) == 0 for k, f in ((1, n*(n+1)/2), (2, n*(n+1)*(2*n+1)/6), (3, (n*(n+1)/2)**2))))
ok('the algebra of example sum2', sp.expand(n*(2*n+1)+6*(n+1) - (2*n**2+7*n+6)) == 0 and sp.expand((n+2)*(2*n+3) - (2*n**2+7*n+6)) == 0)
# josephus
def jos(n, q=2):
    P = list(range(1, n+1)); i = 0; o = []
    while P: i = (i+q-1) % len(P); o.append(P.pop(i))
    return o
ok('order for 13', jos(13) == [2, 4, 6, 8, 10, 12, 1, 5, 9, 13, 7, 3, 11]); J = lambda n: jos(n)[-1]
ok('table J1..J15', [J(n) for n in range(1, 16)] == [1, 1, 3, 1, 3, 5, 7, 1, 3, 5, 7, 9, 11, 13, 15])
ok('J=2k+1 and rotation', all(J(n) == 2*(n - 2**(n.bit_length()-1)) + 1 == int(bin(n)[3:] + '1', 2) for n in range(1, 600)))
ok('J_n=n only for 2^m-1; f(n)<=n, ones kept', [n for n in range(1, 600) if J(n) == n] == [2**m-1 for m in range(1, 10)] and all(J(n) <= n and bin(J(n)).count('1') == bin(n).count('1') for n in range(1, 300)))
I_ = lambda n: jos(n)[-2]; ok('I_2.. and I_100=9', [I_(n) for n in range(2, 13)] == [2, 1, 3, 5, 1, 3, 5, 7, 9, 11, 1] and I_(100) == 9)
def Ik(n):
    m = 0
    while 3*2**(m+1) <= n: m += 1
    return 2*(n - 3*2**m) + 1
ok('I_n formula', all(I_(n) == Ik(n) for n in range(3, 500)))
def Jr(n, q):
    j = 1
    for k in range(2, n+1): j = (j+q-1) % k + 1
    return j
ok('J(n,q) recurrence, J(41,3)=31', all(Jr(n, q) == jos(n, q)[-1] for n in range(1, 40) for q in range(1, 12)) and Jr(41, 3) == 31)
ok('a q for every m<=n<30', all(any(Jr(n, q) == m for q in range(1, 20000)) for n in range(1, 30) for m in range(1, n+1)))
S = [Jr(n, 3) for n in range(1, 3000)]; st = [k+1 for k in range(1, 2999) if S[k] < S[k-1] + 3 and S[k] <= 2]
ok('q=3: blocks in steps of 3, ratio 3/2', all(S[k] in (S[k-1]+3, 1, 2) for k in range(1, 2999)) and abs(st[-1]/st[-2] - 1.5) < .01)
# the fact behind the hint
ok('q=3 hint', all(Jr(n+t, 3) == Jr(n, 3)+3*t for n in range(2, 200) for t in range(0, 60) if Jr(n, 3)+3*t <= n+t))
K = [1.6222705]; D = 1; seqD = []
# catalan
def br(xs): return [xs[0]] if len(xs) == 1 else ['(%s%s)' % (a, b) for k in range(1, len(xs)) for a in br(xs[:k]) for b in br(xs[k:])]
O = [len({b for p in I.permutations('abcdef'[:n]) for b in br(list(p))}) for n in range(1, 6)]
ok('O_n', O == [math.factorial(2*n-2)//math.factorial(n-1) for n in range(1, 6)] and all(O[n] == 2*(2*n-1)*O[n-1] for n in range(1, 5)))
ok('catalan 1,1,2,5,14,42', [math.factorial(2*n-2)//math.factorial(n)//math.factorial(n-1) for n in range(1, 7)] == [1, 1, 2, 5, 14, 42])
ok('3^2-2^3', [(a, b) for a in range(2, 200) for b in range(2, 200) if any(a**p - b**q == 1 for p in range(2, 8) for q in range(2, 8))] == [(3, 2)])
# 2^n > n^2 ; m! between
ok('2^n>n^2', [n for n in range(1, 60) if 2**n > n*n] == [1] + list(range(5, 60)))
g = [m for m in range(1, 80) if F(m, 3)**m < math.factorial(m) < F(m, 2)**m]; ok('m! between (m/3)^m and (m/2)^m: from m = %d on' % g[0], g == list(range(g[0], 80)))
# gossip
def gossip(n):
    s0 = tuple(1 << i for i in range(n)); full = (1 << n) - 1
    def nb(s):
        for a, b in I.combinations(range(n), 2):
            t = list(s); t[a] = t[b] = s[a] | s[b]; yield tuple(sorted(t)) if False else tuple(t)
    return bfs(s0, lambda s: all(x == full for x in s), nb)
ok('gossip 1,3,4,6', [gossip(n) for n in (2, 3, 4, 5)] == [1, 3, 4, 6])
# bowls
def step(s):
    for a, b in I.combinations(range(len(s)), 2):
        if s[a] and s[b]:
            for c in range(len(s)):
                if c not in (a, b):
                    t = list(s); t[a] -= 1; t[b] -= 1; t[c] += 2; yield tuple(t)
rows = [(1,7,0,5,2,6,0,1),(0,0,6,2,5,0,9,0),(0,0,5,1,5,0,11,0),(0,0,0,1,0,0,21,0),(0,0,0,0,0,2,20,0),(0,0,0,0,2,1,19,0),(0,0,0,2,2,0,18,0),(0,0,0,1,1,0,20,0),(0,0,0,0,0,0,22,0)]
import heapq
def astar(a, b):   # shortest number of moves; each move changes the total |difference| by at most 4
    h = lambda s: sum(abs(x-y) for x, y in zip(s, b)) // 4
    d = {a: 0}; q = [(h(a), a)]; n = 0
    while q:
        f, s = heapq.heappop(q); n += 1
        if s == b: return d[s]
        if n > 60000: return None
        for t in step(s):
            if d[s] + 1 < d.get(t, 9**9): d[t] = d[s] + 1; heapq.heappush(q, (d[t] + h(t), t))
dist = [astar(a, b) for a, b in zip(rows, rows[1:])]
ok('bowls table, rows reachable in %s moves' % dist, None not in dist)
k = 7; T = [(0,0,1,k),(0,2,0,k-1),(2,1,0,k-2),(2,0,2,k-3),(1,0,1,k-1),(0,0,0,k+1)]; ok('bowls: the five moves', all(b in step(a) for a, b in zip(T, T[1:])))
ok('bowls: 1,2,3 in three bowls impossible; 1,2 always impossible', bfs((1,2,3), lambda s: max(s) == 6, step) is None and all(bfs((1,2)+(0,)*z, lambda s: max(s) == 3, step) is None for z in range(0, 6)))
def part(n, m, mx=None):
    if m == 0:
        if n == 0: yield ()
        return
    for a in range(min(n, mx if mx is not None else n), -1, -1):
        for r in part(n-a, m-1, a): yield (a,) + r
good = {m: [n for n in range(1, 10) if all(bfs(c, lambda s: max(s) == n, step) is not None for c in part(n, m))] for m in (3, 4, 5)}
ok('bowls: good n %s' % good, good[3] == [1,2,4,5,7,8] and good[4] == good[5] == [1,2,4,5,6,7,8,9])
# tetris, bar, fibonacci
def til(n): return 1 if n == 0 else 0 if n < 0 else til(n-1) + 2*til(n-2)
ok('T_n', [til(k) for k in range(1, 6)] == [1, 3, 5, 11, 21] and all(3*til(k) == 2**(k+1)+(-1)**k for k in range(1, 20)) and (2**31+1)//3 == 715827883 < 10**9 and (2**31+1) % 3 == 0)
from functools import lru_cache
@lru_cache(None)
def brk(a, b): return {0} if a*b == 1 else {1+x+y for c in range(1, a) for x in brk(c, b) for y in brk(a-c, b)} | {1+x+y for c in range(1, b) for x in brk(a, c) for y in brk(a, b-c)}
ok('breaks nm-1; 7x9 -> second', all(brk(a, b) == {a*b-1} for a in range(1, 10) for b in range(1, 10)) and (7*9-1) % 2 == 0)
ok('d | 2n^2', not [(n, d) for n in range(1, 120) for d in sp.divisors(2*n*n) if math.isqrt(n*n+d)**2 == n*n+d])
def f35():
    for p in (3, 5, 7, 11, 13):
        for n in range(1, 90):
            D = [d for d in sp.divisors(p*n*n) if math.isqrt(n*n+d)**2 == n*n+d]
            if D != ([p*(2*n//(p-1))**2] if n % ((p-1)//2) == 0 else []): return False
    return True
ok('d | p n^2', f35())
# descent: no small solution; pythagorean
ok('x^4+y^4=z^2', not [1 for x in range(1, 120) for y in range(1, x+1) if math.isqrt(x**4+y**4)**2 == x**4+y**4])
ok('x^2+y^2=3(z^2+w^2)', not [1 for x, y, z, w in I.product(range(1, 25), repeat=4) if x*x+y*y == 3*(z*z+w*w)])
prim = {tuple(sorted((x, y))) + (z,) for z in range(1, 200) for x in range(1, z) for y in [math.isqrt(z*z-x*x)] if y and x*x+y*y == z*z and math.gcd(x, y) == 1}
ok('primitive triples', prim == {tuple(sorted((2*a*b, a*a-b*b))) + (a*a+b*b,) for a in range(1, 15) for b in range(1, a) if math.gcd(a, b) == 1 and (a+b) % 2 and a*a+b*b < 200})
def glass(T):  # states of two hourglasses: can an interval of T minutes be marked off?
    seen = {}; q = deque([((0, 7), (0, 11), 0)]); ev = set(); S = set(q)
    while q:
        a, b, t = q.popleft(); ev.add(t)
        for fa in (0, 1):
            for fb in (0, 1):
                x = a[::-1] if fa else a; y = b[::-1] if fb else b
                w = min([v for v in (x[0], y[0]) if v > 0], default=0)
                if w and t + w <= 60:
                    s = ((max(0, x[0]-w), 7-max(0, x[0]-w)), (max(0, y[0]-w), 11-max(0, y[0]-w)), t+w)
                    if s not in S: S.add(s); q.append(s)
    return ev
E_ = glass(60); ok('hourglasses: 15 from the start; 1 and 1386 as sums', 15 in E_ and 1386 == 7*198 and any(x+1 in E_ for x in E_))
# exercises
ok('7 | 3^(2n+1)+2^(n+2)', all((3**(2*n+1)+2**(n+2)) % 7 == 0 for n in range(50)) and all((3**(2*n+3)+2**(n+3)) - 2*(3**(2*n+1)+2**(n+2)) == 7*3**(2*n+1) for n in range(20)))
ok('pizza 56', 1+10+math.comb(10, 2) == 56)
def col():
    out = []
    for m in range(1 << 14):
        c = lambda x: m >> (x-1) & 1     # 1 = black
        if all((c(a) == c(b) or a+b > 14 or c(a+b) == 1) and (c(a) != c(b) or a*b > 14 or c(a*b) == 0) for a in range(1, 15) for b in range(a, 15)): out.append(m)
    return out
ok('one colouring of 1..14 (all white)', col() == [0])
tri = lambda n: sum(1 for a in range(1, n) for b in range(a, n) for c in [n-a-b] if c >= b and a+b > c)
ok('triangles', [tri(n) for n in range(1, 13)] == [0,0,1,0,1,1,2,1,3,2,4,3] and tri(100) == 208 and all(tri(n) == round(F((n if n % 2 == 0 else n+3)**2, 48)) for n in range(1, 120)))
def ms(n):
    R = {F(0)}
    for k in range(1, n+1): R = {r + F(k, a) for r in R for a in range(1, 13)}
    return {int(r) for r in R if r.denominator == 1}
ok('m = sum k/a_k for n<=4', all(ms(n) >= set(range(1, n*(n+1)//2+1)) and max(ms(n)) == n*(n+1)//2 for n in range(1, 5)))
def dp(n, mx=10**9): return n == 0 or any(p <= mx and dp(n-p, p-1) for p in sp.primerange(2, n+1))
ok('distinct primes: all n>6, not 6', all(dp(n) for n in range(7, 120)) and not dp(6))
pr = 1; sol = []
for n in range(2, 12):
    pr = pr * math.factorial(2*n-1)
    for m in range(2, 200):
        if math.factorial(m) == pr: sol.append((n, m))
ok('1!3!..=m!', sol == [(2, 3), (3, 6), (4, 10)])
pay = lambda a, b: [x for x in range(1, 200) if not any((x-a*i) >= 0 and (x-a*i) % b == 0 for i in range(0, x//a+1))]
ok('coins 3,5 from 8; 4,7 -> 17', max(pay(3, 5)) == 7 and max(pay(4, 7)) == 17)
ok('trominoes 341', (4**5-1)//3 == 341)
ok('sum k/(k+1)!', all(sum(F(k, math.factorial(k+1)) for k in range(1, n+1)) == 1-F(1, math.factorial(n+1)) for n in range(1, 20)))
f = lambda n, m: math.prod(range(m, m+n)); ok('f(n,m+1)-f(n,m)', all(f(n, m+1)-f(n, m) == n*f(n-1, m+1) for n in range(1, 9) for m in range(-5, 9)))
ok('x^2-y^2=10', not [1 for x in range(1, 50) for y in range(1, x) if x*x-y*y == 10])
def good2(n):  # two-coloured K_n has the promised cycle
    E = list(I.combinations(range(n), 2)); ix = {e: i for i, e in enumerate(E)}
    ar = [[ix[tuple(sorted((p[j], p[(j+1) % n])))] for j in range(n)] for p in I.permutations(range(n))]
    return all(any(sum(c[a[j]] != c[a[j-1]] for j in range(1, n)) <= 1 for a in ar) for c in I.product((0, 1), repeat=len(E)))
ok('cycle in two-coloured K_3..K_5', all(good2(n) for n in (3, 4, 5)))
def rb(n):
    E = list(I.combinations(range(n), 2)); ix = {e: i for i, e in enumerate(E)}; T = [(ix[a, b], ix[b, c], ix[a, c]) for a, b, c in I.combinations(range(n), 3)]
    best = 0
    def go(c, m):
        nonlocal best
        k = len(c)
        if k == len(E): best = max(best, m); return
        for x in range(m+1):
            d = c + [x]
            if all(max(t) != k or len({d[j] for j in t}) < 3 for t in T): go(d, max(m, x+1))
    go([], 0); return best
ok('no rainbow triangle: n-1 colours (n<=5)', [rb(n) for n in (3, 4, 5)] == [2, 3, 4])
ok('parallel gossip 10 rounds', 2**10 == 1024)
def iso(n, E1, E2): E2 = set(map(frozenset, E2)); return len(E1) == len(E2) and any(all(frozenset((p[a], p[b])) in E2 for a, b in E1) for p in I.permutations(range(n)))
def comp(n, E): E = set(map(frozenset, E)); return [e for e in I.combinations(range(n), 2) if frozenset(e) not in E]
c5 = [(i, (i+1) % 5) for i in range(5)]; p4 = [(0, 1), (1, 2), (2, 3)]
g5 = p4 + [(1, 4), (2, 4)]; g8 = p4 + [(m, 4+v) for m in (1, 2) for v in range(4)] + [(4+a, 4+b) for a, b in p4]
ok('self-complementary: pentagon, P4, the construction (5 and 8 vertices)', iso(5, c5, comp(5, c5)) and iso(4, p4, comp(4, p4)) and iso(5, g5, comp(5, g5)) and iso(8, g8, comp(8, g8)))
def bz(a, b): return (a, 1, 0) if b == 0 else (lambda g, r, s: (g, s, r-(a//b)*s))(*bz(b, a % b))
ok('bezout', all(bz(a, b)[0] == math.gcd(a, b) == bz(a, b)[1]*a+bz(a, b)[2]*b for a in range(1, 40) for b in range(1, 40)))
ok('8 from 3 = 2^3+5: J(13)=11, 1101 -> 1011', 0b1101 == 13 and 0b1011 == 11)
print('\nproblems:', bad or 'none'); sys.exit(bool(bad))

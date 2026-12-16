"""Sections 4.0 to 4.3: every number, list, formula and identity again, without the book's own programs.
The printed lists are read out of the English text itself and compared with objects that are built here."""
import itertools as I, math, os, re, sys
from fractions import Fraction as F
from functools import lru_cache
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from ccmd import *
p = f'{SRC}/en/en-4.md'
B = {b['id']: b['fields'] for b in parse(open(p if os.path.exists(p) else f'{SRC}/en/wip-c4-00.md').read())['blocks']}
bad = []
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name); bad.append(name) if not c else None
f = math.factorial
@lru_cache(None)
def C(n, k): return 0 if k < 0 or k > n else 1 if k in (0, n) else C(n-1, k-1) + C(n-1, k)
D = lambda i, k: re.findall(r'\$\$(.*?)\$\$', B[i][k], re.S)
runs = lambda t, n: re.findall(r'(?<!\d)\d{%d}(?!\d)' % n, t)          # the strings of n digits in a display
words = lambda dig, r: [''.join(w) for w in I.product(dig, repeat=r)]
# 4.0
def hanoi(n):                                   # shortest solution by breadth-first search
    s, e = (0,)*n, (2,)*n; d, q = {s: 0}, [s]
    for x in q:
        if x == e: return d[x]
        for a in range(3):
            for b in range(3):
                A = [i for i in range(n) if x[i] == a]; Z = [i for i in range(n) if x[i] == b]
                if a != b and A and (not Z or A[0] < Z[0]):
                    y = x[:A[0]] + (b,) + x[A[0]+1:]
                    if y not in d: d[y] = d[x] + 1; q.append(y)
ok('Hanoi 1 3 7 15 = 2^n-1, and every c 2^n - 1 satisfies the relation', [hanoi(n) for n in range(1, 7)] == [2**n-1 for n in range(1, 7)] and all(c*2**n-1 == 2*(c*2**(n-1)-1)+1 for c in range(-3, 9) for n in range(1, 9)))
# set partitions as restricted growth strings
def rgs(r, m=0):
    if r == 0: yield (); return
    for x in range(m+1):
        for t in rgs(r-1, max(m, x+1)): yield (x,) + t
S2 = lambda r, n: sum(len(set(w)) == n for w in rgs(r))
def cyc(p):
    s, c = set(), 0
    for i in range(len(p)):
        c += i not in s
        while i not in s: s.add(i); i = p[i]
    return c
S1 = lambda r, n: sum(cyc(p) == n for p in I.permutations(range(r)))
ok('Stirling recurrences (c4-00-010, c4-02-000)', all(S2(r, n) == S2(r-1, n-1) + n*S2(r-1, n) and S1(r, n) == S1(r-1, n-1) + (r-1)*S1(r-1, n) for r in range(2, 8) for n in range(1, r+1)))
P = lambda n, k: len(list(I.permutations(range(n), k)))
ok('C(r,n) and P(r,n) recurrences', all(P(r, n) == n*P(r-1, n-1) + P(r-1, n) and math.comb(r, n) == math.comb(r-1, n-1) + math.comb(r-1, n) for r in range(2, 8) for n in range(1, r+1)))
# 4.1 derangements and factorials
Dn = {n: sum(all(p[i] != i for i in range(n)) for p in I.permutations(range(n))) for n in range(1, 9)}
ok('D_1..D_8 as printed', [int(x) for x in re.findall(r'D_\d=(\d+)', D('c4-01-002', 'text')[1])] == [Dn[n] for n in range(1, 9)] == [0, 1, 2, 9, 44, 265, 1854, 14833])
ok('D_n and n! satisfy one relation; explicit D_n', all(Dn[n] == (n-1)*(Dn[n-1]+Dn[n-2]) and f(n) == (n-1)*(f(n-1)+f(n-2)) and Dn[n] == sum(F((-1)**k*f(n), f(k)) for k in range(n+1)) for n in range(3, 9)))
# partitions of integers
def parts(r, n, top=None, least=1):             # partitions of r into exactly n parts, all <= top, >= least
    top = r if top is None else top
    if n == 0: return int(r == 0)
    return sum(parts(r-a, n-1, a, least) for a in range(least, min(top, r)+1))
Pi = lru_cache(None)(lambda r, n: parts(r, n))
ok('Pi(r,n) = Pi(r-1,n-1) + Pi(r-n,n), r <= 30', all(Pi(r, n) == Pi(r-1, n-1) + Pi(r-n, n) for r in range(1, 31) for n in range(1, r+1)))
ok('the false relation: 2 against 1 + 2', (Pi(5, 2), Pi(4, 1), Pi(4, 2)) == (2, 1, 2))
ok('at least k balls in a box', all(parts(r, n, None, k) == Pi(r-n*(k-1), n) for k in range(1, 5) for n in range(1, 6) for r in range(n*k, 20)))
# Bell
bell = [sum(1 for _ in rgs(r)) for r in range(10)]
ok('B_0..B_8 as printed', [int(x) for x in re.findall(r'B_\d=(\d+)', D('c4-01-021', 'text')[0])] == bell[:9])
ok('B_{r+1} = sum C(r,n) B_n, and = sum of Stirling numbers', all(bell[r+1] == sum(C(r, n)*bell[n] for n in range(r+1)) for r in range(9)) and all(bell[r] == sum(S2(r, n) for n in range(1, r+1)) for r in range(1, 8)))
ok('1 7 6 1; B_4 = 15; 52 symbols', [S2(4, n) for n in range(1, 5)] == [1, 7, 6, 1] and bell[4] == 15 and bell[5] == 52)
t = [frozenset(re.findall(r'\\\{([\d,]+)\\\}', x)) for x in D('c4-01-013', 'sol')[0].split(r'\quad')]
ok('the 5 partitions of {1,2,3}', len(set(t)) == len(t) == 5 and all(sorted(','.join(x).split(',')) == ['1', '2', '3'] for x in t))
def equiv(r):
    n = 0; pr = list(I.combinations(range(r), 2))
    for bits in range(1 << len(pr)):
        s = {q for i, q in enumerate(pr) if bits >> i & 1}; R = s | {(b, a) for a, b in s} | {(a, a) for a in range(r)}
        n += all((a, d) in R for a, b in R for c, d in R if b == c)
    return n
ok('equivalence relations counted directly', [equiv(r) for r in range(1, 6)] == bell[1:6])
# codes with distance 2
def maxcode(r, n):
    W = list(I.product(range(n), repeat=r)); far = lambda a, b: sum(x != y for x, y in zip(a, b)) >= 2; best = 0
    def go(k, rest):
        nonlocal best
        best = max(best, k)
        if k + len(rest) <= best: return
        for i, w in enumerate(rest): go(k+1, [v for v in rest[i+1:] if far(v, w)])
    go(0, W); return best
ok('two places: at most n^(r-1), and the check digit reaches it', all(maxcode(r, n) == n**(r-1) for r, n in ((1, 2), (2, 2), (3, 2), (4, 2), (2, 3))) and all(sum(x != y for x, y in zip(a+(sum(a) % n,), b+(sum(b) % n,))) >= 2 for n in (2, 3, 4) for r in (2, 3, 4) for a, b in I.combinations(list(I.product(range(n), repeat=r-1)), 2)))
# the sequences
no00 = lambda r: [w for w in words('01', r) if '00' not in w]
no20 = lambda r, d='012': [w for w in words(d, r) if not re.search(d[-1]+'.*0', w)]
last2 = lambda r, d='012': [w for w in words(d, r) if d[-1] in w and not re.search(d[-1]+'[^'+d[-1]+']*$', w).group().count('0')]
s = D('c4-01-026', 'sol')
ok('no 00: lists for r = 1..4 and 5, 2 3 5 8 13, recurrence', all(sorted(runs(s[0], r)) == no00(r) for r in range(1, 5)) and sorted(runs(s[1], 5)) == no00(5) and len(no00(5)) == 13 and all(len(no00(r)) == len(no00(r-1)) + len(no00(r-2)) for r in range(3, 12)))
s = D('c4-01-028', 'sol')
ok('no 0 after a 2: lists for r = 1..3; 20+20+8 = 48; both formulas', all(sorted(runs(s[0], r)) == no20(r) for r in range(1, 4)) and len(no20(3)) == 20 and len(no20(4)) == 48 and all(len(no20(r)) == (r+2)*2**(r-1) == 2*(r+1)*2**(r-2) + 2**(r-1) for r in range(2, 9)))
ok('digits 0..n: n^r + r n^(r-1)', all(len(no20(r, '012345'[:n+1])) == n**r + r*n**(r-1) for n in range(1, 5) for r in range(1, 6)))
s = D('c4-01-032', 'sol')
ok('after the last 2: lists for r = 1..3', all(sorted(runs(s[0], r)) == last2(r) for r in range(1, 4)))
a = {r: len(last2(r)) for r in range(1, 9)}
ok('3a+1, a+3^(r-1), (3^r-1)/2; the cases by the rightmost digit', all(a[r] == 3*a[r-1]+1 == a[r-1]+3**(r-1) == (3**r-1)//2 for r in range(2, 9)) and all([sum(w[-1] == d for w in last2(r)) for d in '012'] == [0, a[r-1], 3**(r-1)] for r in range(2, 8)))
L, R = [runs(x, 3) for x in (' '.join(re.findall(r'(\d{3})&\\leftrightarrow', D('c4-01-035', 'sol')[0])), ' '.join(re.findall(r'leftrightarrow&(\d{3})', D('c4-01-035', 'sol')[0])))]
ok('the two columns: 13 wanted right, 13 unwanted left, 0 and 2 changed', sorted(R) == last2(3) and len(L) == 13 and sorted(L + R + ['111']) == words('012', 3) and all(x.translate(str.maketrans('02', '20')) == y for x, y in zip(L, R)))
ok('last digit other than 1 decides', all((w in set(last2(r))) == (w.rstrip('1')[-1] == '2') for r in range(1, 7) for w in words('012', r) if w.strip('1')))
# 4.2 Lah
def lah(r, n):                                  # sets of n nonempty queues: cut each permutation in all ways
    return len({frozenset(p[i:j] for i, j in zip((0,)+c, c+(r,))) for p in I.permutations(range(r)) for c in I.combinations(range(1, r), n-1)})
H = {(r, n): lah(r, n) for r in range(1, 8) for n in range(1, r+1)}
ok('Lah: formula, recurrence, and the aside c4-02-005', all(H[r, n]*f(n) == C(r-1, n-1)*f(r) for r, n in H) and all(H[r, n] == H[r-1, n-1] + (n+r-1)*H.get((r-1, n), 0) for r, n in H if r > 1 and n > 1))
def boxes(r): return sum(all(w.count(b) % 2 == q for b, q in enumerate((0, 1, 1, 0, 1))) for w in I.product(range(5), repeat=r))
def mul(a, b, N=9): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(N)]
ch, sh = [F(1-k % 2, f(k)) for k in range(9)], [F(k % 2, f(k)) for k in range(9)]
g = mul(mul(mul(ch, ch), mul(sh, sh)), sh)
ok('five boxes: none for even r; cosh^2 sinh^3 for odd r', all(boxes(r) == g[r]*f(r) for r in range(9)) and g[3] and not any(g[r] for r in range(0, 9, 2)))
# Eulerian numbers
asc = lambda p: sum(x < y for x, y in zip(p, p[1:]))
def row(r): return [sum(asc(p) == n for p in ps) for ps in [list(I.permutations(range(r)))] for n in range(r)]
E = {r: row(r) for r in range(1, 9)}
s = D('c4-02-009', 'sol')[0]; t = [x.strip() for x in re.split(r'&|\\\\\n?', re.sub(r'\\(begin|end)\{array\}(\{l+\})?', '', s)) if x.strip()]
sign = lambda p: re.sub(r'(\d)(?=(\d))', lambda m: m[1] + (r'\uparrow' if m[1] < m[2] else r'\downarrow'), p)
ok('the 24 permutations with their signs; 1 11 11 1', sorted(t) == sorted(sign(''.join(p)) for p in I.permutations('1234')) and [sum(x.count('uparrow') == n for x in t) for n in range(4)] == E[4] == [1, 11, 11, 1])
g = lambda r, n: E[r][n] if 0 <= n < r else 0
ok('Eulerian recurrence, symmetry, sum r!', all(g(r, n) == (r-n)*g(r-1, n-1) + (n+1)*g(r-1, n) for r in range(2, 9) for n in range(r)) and all(E[r] == E[r][::-1] and sum(E[r]) == f(r) for r in E))
ok('the printed triangle', [[int(x) for x in re.findall(r'\d+', l)] for l in re.sub(r'\\(begin|end)\{array\}(\{c+\})?', '', D('c4-02-023', 'text')[0]).split(r'\\')] == [E[r] for r in range(1, 7)])
def num(m, N=14):                               # (1-x)^(m+1) sum (k+1)^m x^k
    return [sum((-1)**j*C(m+1, j)*(k-j+1)**m for j in range(min(k, m+1)+1)) for k in range(N)]
ok('Euler: the numerator polynomials', all(num(m) == E[m] + [0]*(14-m) for m in range(1, 8)))
# alternating permutations
alt = lambda p, up: all((x < y) == ((i % 2 == 0) == up) for i, (x, y) in enumerate(zip(p, p[1:])))
s = D('c4-02-027', 'sol'); five = [''.join(p) for p in I.permutations('12345')]
ok('16 + 16 alternating permutations of five numbers', sorted(runs(s[0], 5)) == [p for p in five if alt(p, True)] and sorted(runs(s[1], 5)) == [p for p in five if alt(p, False)] and len(runs(s[0], 5)) == 16)
ok('the reflection of an increasing one is decreasing only for even r', all(all(alt(p[::-1], r % 2 == 1) for p in I.permutations(range(r)) if alt(p, True)) for r in range(2, 8)))
A = [1, 1] + [sum(alt(p, True) for p in I.permutations(range(r))) for r in range(2, 10)]
ok('A = A\'; recurrence for r >= 1, false for r = 0', all(A[r] == sum(alt(p, False) for p in I.permutations(range(r))) for r in range(2, 9)) and all(2*A[r+1] == sum(C(r, n)*A[n]*A[r-n] for n in range(r+1)) for r in range(1, 9)) and 2*A[1] != A[0]**2)
def zig(n):                                     # boustrophedon triangle (Seidel)
    r = [1]
    for _ in range(n): r = [0] + list(I.accumulate(reversed(r)))
    return r[-1]
ok('A_1..A_10 as printed', [int(x) for x in re.search(r'are \$([\d,]+)\$', B['c4-02-036']['more'])[1].split(',')] == [zig(n) for n in range(1, 11)] and A[1:] == [zig(n) for n in range(1, 10)])
sec, N = [F(0)]*11, 11; cos = [F((-1)**(k//2)*(1-k % 2), f(k)) for k in range(N)]; sin = [F((-1)**(k//2)*(k % 2), f(k)) for k in range(N)]
for k in range(N): sec[k] = (k == 0) - sum(sec[j]*cos[k-j] for j in range(k))
ok('sec x + tan x', all((sec[r] + mul(sec, sin, N)[r])*f(r) == zig(r) for r in range(N)))
# multisets
ok('submultisets', all(len({tuple(sorted(c)) for k in range(len(M)+1) for c in I.combinations(M, k)}) == math.prod(M.count(x)+1 for x in set(M)) for M in ('1112', '11223', '1112233', '')))
ok('multiplicities of the two examples', [x for x in (3, 1, 4, 2)] == [[1, 1, 1, 2, 3, 3, 3, 3, 7, 7].count(x) for x in (1, 2, 3, 7)] and [len(re.findall(q, D('c4-02-044', 'sol')[0])) for q in ('3', '7', r'\\square', r'\\diamond')] == [5, 4, 2, 6])
perms = lambda M: set(I.permutations(M))
ok('permutations of a multiset; (2r)!/2^r', all(len(perms(M))*math.prod(f(M.count(x)) for x in set(M)) == f(len(M)) for M in ('1112', '112233', '1112233', '11122')) and [len(perms(sorted('1234'[:r]*2))) for r in range(1, 5)] == [f(2*r)//2**r for r in range(1, 5)])
def rings(M): return len({min(p[i:]+p[:i] for i in range(len(p))) for p in perms(M)})
def ringf(M):
    m = [M.count(x) for x in set(M)]; d, a = math.gcd(*m), len(M)
    return F(sum(sum(math.gcd(i, e) == 1 for i in range(1, e+1))*f(a//e)//math.prod(f(x//e) for x in m) for e in range(1, d+1) if d % e == 0), a)
ok('round a circle', all(rings(M) == ringf(M) for M in ('1122', '112233', '11112222', '111222', '1112', '111122', '111111')))
# good permutations
good = lambda r: sorted(''.join(p) for p in perms(sorted('1234'[:r]*2)) if all(min(p[p.index(n):len(p)-p[::-1].index(n)]) == n for n in '1234'[:r]))
G = {r: good(r) for r in range(1, 5)}
ok('the 15 good permutations; 90 altogether; the three for r = 2', sorted(runs(D('c4-02-054', 'sol')[0], 6)) == G[3] and len(G[3]) == 15 and len(perms('112233')) == 90 and G[2] == ['1122', '1221', '2211'])
ok('1*3*5...', all(len(G[r]) == math.prod(range(1, 2*r, 2)) == f(2*r)//(2**r*f(r)) for r in G))
E2 = {r: [sum(asc(p) == n for p in G[r]) for n in range(r+1)] for r in G}; h = lambda r, n: E2[r][n] if 0 <= n <= r else 0
ok('second order: 1 8 6 (332211 alone has no ascent), 1 22 58 24, zero at n = r, recurrence', E2[3] == [1, 8, 6, 0] and E2[4] == [1, 22, 58, 24, 0] and [p for p in G[3] if asc(p) == 0] == ['332211'] and all(h(r, n) == (2*r-1-n)*h(r-1, n-1) + (n+1)*h(r-1, n) for r in range(2, 5) for n in range(r+1)))
# 4.3 Catalan
@lru_cache(None)
def br(n): return ('a',) if n == 1 else tuple(f'({x}{y})' for i in range(1, n) for x in br(i) for y in br(n-i))
cat = [len(set(br(n+1))) for n in range(9)]; cf = lambda n: math.comb(2*n, n)//(n+1)
ok('brackets built, formula, recurrence', all(cat[n] == cf(n) == F(f(2*n), f(n)*f(n+1)) for n in range(9)) and all(cf(r+1) == sum(cf(n)*cf(r-n) for n in range(r+1)) for r in range(30)))
ok('C_0..C_11 as printed', [int(x) for x in re.findall(r'=(\d+)', D('c4-03-004', 'text')[0])] == [cf(n) for n in range(12)])
def tri(r):                                     # sets of r-3 diagonals that do not cross
    d = [(a, b) for a, b in I.combinations(range(1, r+1), 2) if b-a > 1 and (a, b) != (1, r)]
    cr = lambda x, y: x[0] < y[0] < x[1] < y[1] or y[0] < x[0] < y[1] < x[1]
    out = [()]
    for e in d: out += [s+(e,) for s in out if not any(cr(e, x) for x in s)]
    return [s for s in out if len(s) == r-3]
T = {r: tri(r) for r in range(3, 10)}
ok('triangulations: C_{r-2}; 14 for the hexagon with 3 diagonals', all(len(T[r]) == cf(r-2) == F(math.comb(2*(r-2), r-2), r-1) for r in T) and len(T[6]) == 14)
t = {2: 1, **{r: len(T[r]) for r in T}}
def first(s, r): return min([b for a, b in s if a == 1], default=r)
ok('the three cases of the proof, one by one, for r >= 4', all(sum(first(s, r) == n for s in T[r]) == (t[r-1] if n in (3, r) else t[n-1]*t[r+2-n]) for r in range(4, 10) for n in range(3, r+1)))
ok('the three-term form fails for r = 3, the sum form holds', t[2]+t[2] != t[3] and all(t[r] == sum(t[n-1]*t[r+2-n] for n in range(3, r+1)) for r in range(3, 10)))
def tunnel(r):                                  # decide each output by simulation (wagon r first)
    out = set()
    for p in I.permutations(range(1, r+1)):
        st, nxt, good_ = [], r, True
        for w in reversed(p):
            while nxt >= w: st.append(nxt); nxt -= 1
            if st.pop() != w: good_ = False; break
        if good_: out.add(p)
    return out
t4 = {tuple(map(int, x.split(','))) for x in re.findall(r'\d,\d,\d,\d', D('c4-03-011', 'sol')[1])}
ok('the 14 outputs; 2,4,1,3 impossible; 4,1,3,2 and 4,3,1,2 possible', t4 == tunnel(4) and len(t4) == 14 and (2, 4, 1, 3) not in t4 and {(4, 1, 3, 2), (4, 3, 1, 2)} <= t4)
ok('outputs: C_r; n wagons right of the greatest are the n next ones, S_n S_(r-n) ways', all(len(tunnel(r)) == cf(r) for r in range(1, 8)) and all(set(p[p.index(r)+1:]) == set(range(r-(r-1-p.index(r)), r)) for r in range(2, 7) for p in tunnel(r)) and all(sum(len(p)-1-p.index(5) == n for p in tunnel(5)) == cf(n)*cf(4-n) for n in range(5)))
def bal(r): return [w for w in words('01', 2*r) if w.count('1') == r and all(w[:i].count('1') >= w[:i].count('0') for i in range(2*r))]
ret = lambda w: next(i for i in range(2, len(w)+1, 2) if w[:i].count('1')*2 == i)
ok('the five sequences and the places of the first return', sorted(runs(D('c4-03-019', 'sol')[0], 6)) == bal(3) and {w: ret(w) for w in bal(3)} == {'111000': 6, '110100': 6, '110010': 4, '101100': 2, '101010': 2})
ok('C_r sequences, W_n W_(r-n) by the first return', all(len(bal(r)) == cf(r) for r in range(1, 7)) and [sum(ret(w) == 2*n+2 for w in bal(5)) for n in range(5)] == [cf(n)*cf(4-n) for n in range(5)])
ok('De Morgan: born 1806, 43 in 1849 = 43^2', 43**2 == 1849 == 1806+43)
# the angle brackets: \atopwithdelims\langle\rangle shows an error in MathJax, so the English has \genfrac; nothing else may differ
back = lambda t: re.sub(r'\\genfrac\\langle\\rangle\{0pt\}\{\}\{([^{}]*)\}\{([^{}]*)\}', r'{\1\\atopwithdelims\\langle\\rangle \2}', t).replace('$(r-1)$', '$r-1$')
fm = lambda t: sorted(re.sub(r'\s+', '', x[0] or x[1]) for x in re.findall(r'\$\$(.+?)\$\$|\$(.+?)\$', back(t), re.S))
fa = {b['id']: b['fields'] for b in parse(open(f'{SRC}/fa/fa-4.md').read())['blocks']}
ids = [i for i in fa if i < 'c4-04' and any('atopwithdelims\\langle' in v for v in fa[i].values())]
ok(f'{len(ids)} blocks with Eulerian symbols: formulas equal to the Persian', len(ids) > 9 and all(fm(fa[i][k]) == fm(B[i][k]) for i in ids for k in fa[i]) and not any('atopwithdelims\\langle' in v for b in B.values() for v in b.values()))
print('ALL GOOD' if not bad else f'{len(bad)} WRONG: {bad}'); sys.exit(bool(bad))

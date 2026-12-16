"""Sections 4.4 to 4.6: every answer, formula and identity again, by direct counting or by sympy, without the book's own programs.
The formulas marked [text] are read out of the English text itself."""
import itertools as I, math, os, re, sys, cmath
from fractions import Fraction as F
from functools import lru_cache
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from ccmd import *
p = f'{SRC}/en/en-4.md'
BB = {b['id']: b for b in parse(open(p if os.path.exists(p) else f'{SRC}/en/wip-c4-04.md').read())['blocks']}
B = {i: b['fields'] for i, b in BB.items()}
bad, seen = [], set()
def ok(name, c): print(('ok   ' if c else 'WRONG ') + name, flush=True); bad.append(name) if not c else None
def ans(i, v, what): seen.add(i); ok(f'{i} {what} = {v}', str(v) == BB[i]['lock']['answer'])
f, C = math.factorial, math.comb
cat = lambda n: C(2*n, n)//(n+1)
x, y, t = sp.symbols('x y t')
R = sp.Rational
def ser(e, N, v=x): q = sp.series(e, v, 0, N).removeO(); return [sp.expand(q).coeff(v, i) for i in range(N)]
def S2(r, n): return sum((-1)**j*C(n, j)*(n-j)**r for j in range(n+1))//f(n)
@lru_cache(None)
def S1(r, n): return int(sp.Poly(sp.prod([x+i for i in range(r)]), x).coeff_monomial(x**n)) if r else int(n == 0)
D = lambda n: sum(all(a != i for i, a in enumerate(p)) for p in I.permutations(range(n)))
ders = [D(n) for n in range(8)]
fib = [0, 1]
while len(fib) < 40: fib.append(fib[-1]+fib[-2])
print('--- 4.4')
def it(rec, a, N):
    a = list(a)
    for n in range(len(a), N): a.append(rec(a, n))
    return a
ok('lines: 1+n(n+1)/2', it(lambda a, n: a[-1]+n, [1], 20) == [1+n*(n+1)//2 for n in range(20)])
import random; random.seed(4)
def regions(n):                               # Euler: V - E + F with exact intersection points
    L = []; pts = set()
    while len(L) < n:
        l = (random.randint(-99, 99), random.randint(-999, 999))
        if l[0] in [m[0] for m in L]: continue
        new = {(F(m[1]-l[1], l[0]-m[0]), l[0]*F(m[1]-l[1], l[0]-m[0])+l[1]) for m in L}
        if len(new) < len(L) or new & pts: continue
        L.append(l); pts |= new
    return 1+n+len(pts)
ok('regions counted on random lines', [regions(n) for n in range(11)] == [1+n*(n+1)//2 for n in range(11)])
g = lambda n: 3*n*n-7; h = lambda n: n*n+1
ok('rec-sum, rec-prod, step two', all(it(lambda a, n: a[-1]+g(n), [4], 12)[n] == 4+sum(g(k) for k in range(1, n+1)) and it(lambda a, n: g(n)*a[-1], [4], 12)[n] == 4*math.prod(g(k) for k in range(1, n+1)) for n in range(12)) and all(it(lambda a, n: a[-2]+g(n), [4, 9], 14)[2*m+e] == [4, 9][e]+sum(g(2*k+e) for k in range(1, m+1)) for m in range(7) for e in (0, 1)))
ok('2^n a + 2n-1', it(lambda a, n: 2**n*a[-1]+2*n-1, [1], 12) == [2**(n*(n+1)//2)*(1+sum(F(2*k-1, 2**(k*(k+1)//2)) for k in range(1, n+1))) for n in range(12)])
def viabc(a0, N):
    b, c, out = F(1), F(a0), [F(a0)]
    for n in range(1, N): b *= h(n); c += F(g(n))/b; out.append(b*c)
    return out
ok('rec-sumprod by b_n c_n', viabc(5, 10) == it(lambda a, n: h(n)*a[-1]+g(n), [5], 10))
ok('constant f = c, g = d', all(it(lambda a, n: c*a[-1]+d, [7], 9)[n] == c**n*7+d*F(c**n-1, c-1) for c in (-3, 2, 5) for d in (-2, 3) for n in range(9)))
P, Q = (1+sp.sqrt(5))/2, (1-sp.sqrt(5))/2
ok("Binet's formula", all(sp.simplify((P**n-Q**n)/sp.sqrt(5)) == fib[n] for n in range(12)))
# homog with multiple roots: (x-2)^3 (x+3)^2
pol = sp.Poly(sp.expand((x-2)**3*(x+3)**2), x).all_coeffs()
sols = [lambda n, s=s, l=l: n**s*l**n for l, m in ((2, 3), (-3, 2)) for s in range(m)]
ok('homog: n^s lambda^n are solutions and independent', all(sum(c*u(n-i) for i, c in enumerate(pol)) == 0 for u in sols for n in range(5, 15)) and sp.Matrix(5, 5, lambda i, j: sols[j](i)).det() != 0)
r, s = sp.symbols('r s')
def det(n): return sp.expand(sp.Matrix(n, n, lambda i, j: r if i == j else r-s if j == i+1 else s if i == j+1 else 0).det(method='berkowitz'))
ds = [det(n) for n in range(1, 7)]
ok('tridiagonal determinants, r != 2s, r = 2s, and (r-s)s = 0', all(sp.expand(ds[n-1]*(r-2*s)-((r-s)**(n+1)-s**(n+1))) == 0 and sp.expand(ds[n-1].subs(r, 2*s)-(n+1)*s**n) == 0 and sp.expand(ds[n-1].subs(s, 0)-r**n) == 0 and sp.expand(ds[n-1].subs(s, r)-r**n) == 0 for n in range(1, 7)) and sp.expand(ds[1]-(r**2-r*s+s**2)) == 0)
ok('permutations with |a(i)-i| <= 1: F_(n+1), and the determinant with r=1, s=psi', [sum(all(abs(a-i) <= 1 for i, a in enumerate(q)) for q in I.permutations(range(n))) for n in range(1, 8)] == fib[2:9] and all(sp.simplify(ds[n-1].subs({r: 1, s: Q})) == fib[n+1] for n in range(1, 7)))
pizza = lambda n, k, closed=True: sum(all(c[i] != c[i+1] for i in range(n-1)) and (not closed or n == 1 or c[0] != c[-1]) for c in I.product(range(k), repeat=n))
ok('pizza formula, a_4, a_1 = k', all(pizza(n, k) == (k-1)**n+(-1)**n*(k-1) for k in (1, 2, 3, 4) for n in range(2, 8)) and all(pizza(4, k) == k*(k-1)**2+k*(k-1)*(k-2)**2 for k in range(1, 6)) and pizza(1, 3) == 3)
ok('figure pizza: 66, 96, 30', (pizza(6, 3), pizza(6, 3, False), pizza(5, 3)) == (66, 96, 30))
ok('simple root: n mu^n; double root needs n^2 mu^n', all(n*3**n-5*(n-1)*3**(n-1)+6*(n-2)*3**(n-2) == 3**(n-1) for n in range(3, 9)) and all(n*n*2**n-4*(n-1)**2*2**(n-1)+4*(n-2)**2*2**(n-2) == 2*2**n and n*2**n-4*(n-1)*2**(n-1)+4*(n-2)*2**(n-2) == 0 for n in range(3, 9)))
print('--- 4.5')
ok('generating functions of Fibonacci, Hanoi, Catalan', ser(1/(1-x-x**2), 12) == fib[1:13] and ser(x/((1-x)*(1-2*x)), 10) == [2**n-1 for n in range(10)] and ser((1-sp.sqrt(1-4*x))/(2*x), 8) == [cat(n) for n in range(8)] and sp.simplify(x/((1-x)*(1-2*x))-1/(1-2*x)+1/(1-x)) == 0)
ok('Fibonacci with F_0 = F_1 = 1: F_n = a_(n+1)', all(sp.simplify((P**(n+1)-Q**(n+1))/sp.sqrt(5)) == fib[n+1] for n in range(10)))
ok('D_n = nD_(n-1)+(-1)^n', all(ders[n] == n*ders[n-1]+(-1)**n for n in range(1, 8)))
N = 8; df = sum(ders[n]*x**n for n in range(N))
eq = sp.expand(x**2*sp.diff(df, x)+(x-1)*df+sum((-x)**n for n in range(N)))
ok('the differential equation of D_n, formally', all(eq.coeff(x, i) == 0 for i in range(N)))
d1 = sp.exp(-1/x)/x
ok('differences of its solutions: multiples of e^(-1/x)/x', sp.simplify(x**2*sp.diff(d1, x)+(x-1)*d1) == 0)
ok('2^n/n! is the Cauchy product of 1/n! with itself', all(F(2**n, f(n)) == sum(F(1, f(i)*f(n-i)) for i in range(n+1)) for n in range(12)) and r'\{\frac{2^n}{n!}\}' in B['c4-05-018']['body'])
aa, bb = sp.symbols('a:5'), sp.symbols('b:5'); hh = sp.expand(sum(q*x**i for i, q in enumerate(aa))*sum(q*x**i for i, q in enumerate(bb)))
ok('Cauchy product by the derivatives at 0', all(sp.expand(sp.diff(hh, x, n).subs(x, 0)-f(n)*sum(aa[i]*bb[n-i] for i in range(n+1))) == 0 for n in range(1, 5)))
ok('ln(1-x), sqrt(1+y)', ser(sp.log(1-x), 8) == [0]+[R(-1, n) for n in range(1, 8)] and ser(sp.sqrt(1+x), 8) == [1]+[-2*C(2*n-2, n-1)*R(-1, 4)**n/n for n in range(1, 8)])
eg = lambda e, N: [c*f(n) for n, c in enumerate(ser(e, N))]
ok('egf: Hanoi, derangements, (e^x-1)^3/3!', eg(sp.exp(2*x)-sp.exp(x), 8) == [2**n-1 for n in range(8)] and eg(sp.exp(-x)/(1-x), 8) == ders and eg((sp.exp(x)-1)**3/6, 8) == [S2(n, 3) for n in range(8)])
ok('sum C(n,i) D_(n-i) = n!', all(sum(C(n, i)*ders[n-i] for i in range(n+1)) == f(n) for n in range(8)))
c0 = lambda a, b: C(a, b) if b >= 0 else 0
ok('ieiden-gf, with m < r and m+n < r too', all(sum((-1)**k*C(n, k)*c0(m+n-k, r_-k) for k in range(n+1)) == (C(m, r_) if r_ <= m else 0) for n in range(1, 7) for m in range(1, 7) for r_ in range(1, 15)) and all(c0(m+n-k, r_-k) == 0 for n in range(1, 6) for m in range(1, 6) for r_ in range(m+n+1, 14) for k in range(n+1)))
a = [F(C(2*n, n), 4**n) for n in range(12)]
ok('sqrt-gf', all(sum(a[k]*a[n-k] for k in range(n+1)) == 1 for n in range(12)) and a[1:4] == [F(1, 2), F(3, 8), F(5, 16)] and F(f(4), 2**4*f(2)) == F(24, 32) == F(3, 4))
def tup(n, k, dis): 
    c = 0
    for w in I.product(range(1, 2**k), repeat=n): c += not dis or all(bin(v).count('1') == 1 for v in w)
    return c
ok('k^n and (2^k-1)^n; nonempty parts', all(tup(n, k, True) == k**n and tup(n, k, False) == (2**k-1)**n for n in range(1, 5) for k in range(1, 4)) and all(sum(len(set(w)) == k for w in I.product(range(k), repeat=n)) == f(k)*S2(n, k) == sum((-1)**j*C(k, j)*(k-j)**n for j in range(k+1)) for n in range(1, 7) for k in range(1, 5)))
ok('Vandermonde', all(C(r_+s_, n) == sum(C(r_, i)*C(s_, n-i) for i in range(n+1)) for r_ in range(1, 7) for s_ in range(1, 7) for n in range(1, r_+s_+1)))
sol = lambda n, k, lo, test=lambda v: True: sum(sum(v) == n and test(v) for v in I.product(range(lo, n+1), repeat=k))
ok('solutions in natural / whole numbers, with x_3 <= 5, with odd x_i', all(sol(n, k, 1) == C(n-1, k-1) and sol(n, k, 0) == C(n+k-1, n) for n in range(1, 9) for k in range(1, 5)) and all(sol(n, k, 1, lambda v: v[2] <= 5) == C(n-1, k-1)-C(n-6, k-1) for n in range(6, 13) for k in (3, 4)) and all(sol(n, k, 1, lambda v: all(i % 2 for i in v)) == (0 if (n-k) % 2 else C((n-k)//2+k-1, k-1)) for k in range(1, 5) for n in range(k, 11)))
# exact covers of 1..L by n progressions (first uncovered number begins a new one)
def covers(n, dmax, L):
    res = []
    def go(cov, A):
        m = next((i for i in range(1, L+1) if i not in cov), None)
        if m is None:
            if len(A) == n: res.append(A)
            return
        if len(A) == n: return
        for d in range(1, dmax+1):
            z = set(range(m, L+1, d))
            if m <= d and not z & cov: go(cov | z, A+[(m, d)])
    go(set(), []); return res
cv = covers(2, 24, 96)+covers(3, 24, 96)+covers(4, 24, 96)
ok(f'progressions: {len(cv)} partitions with n = 2, 3, 4; sum 1/d = 1, the greatest d at least twice', cv and all(sum(F(1, d) for _, d in A) == 1 and [d for _, d in A].count(max(d for _, d in A)) >= 2 for A in cv))
ok('infinite example', all(sum(m % 2**(k-1) == 0 and m % 2**k != 0 for k in range(1, 12)) == 1 for m in range(1, 1024)) and all(({m for m in range(1, 600) if m % 2**(k-1) == 0 and m % 2**k} == set(range(2**(k-1), 600, 2**k))) for k in range(1, 9)))
tex = re.findall(r'\$\$(.*?)\$\$', B['c4-05-067']['sol'], re.S)[2].replace(r'\,', '')
tex = re.sub(r'\\frac(\d)(\d)(?!\d)', r'\\frac{\1}{\2}', tex); tex = re.sub(r'\\frac ?x(\d)', r'\\frac{x}{\1}', tex)
def rd(q):                                    # a small reader of \frac{..}{..}
    q = re.sub(r'(\d)x', r'\1*x', re.sub(r'\^(\d)', r'**\1', q).lstrip('=').rstrip('.'))
    while r'\frac' in q:
        q, k = re.subn(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', q); assert k, q
    return sp.sympify(q, rational=True)
ok('partial fractions of 1/((1-x)(1-x^2)(1-x^3)) [text]', sp.simplify(rd(tex)-1/((1-x)*(1-x**2)*(1-x**3))) == 0)
abc = [sum(n-2*b-3*c >= 0 for b in range(n+1) for c in range(n+1)) for n in range(40)]
rest = lambda n: -F(7, 72)+F((-1)**n, 8)+F(2 if n % 3 == 0 else -1, 9)
def parts(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for i in range(min(n, m), 0, -1):
        for q in parts(n-i, i): yield (i,)+q
ok('a_n explicitly, |rest| <= 1/3 < 1/2, nearest integer, parts at most 3', all(abc[n] == F((n+3)**2, 12)+rest(n) and abs(rest(n)) <= F(1, 3) and abc[n] == round(F((n+3)**2, 12)) for n in range(40)) and all(abc[n] == sum(1 for _ in parts(n, 3)) for n in range(20)))
tw = lambda n, d=3: {q for q in parts(n) if max(q.count(i) for i in q) < d}; no = lambda n, d=3: {q for q in parts(n) if all(i % d for i in q)}
L72 = [[tuple(map(int, z.split('+'))) for z in re.findall(r'\$([\d+]+)\$', h_)] for h_ in re.split('partitions of the second kind', B['c4-05-072']['body'])]
ok('the two lists for n = 6 [text]', set(L72[0]) == tw(6) and len(L72[0]) == 7 and set(L72[1][:7]) == no(6) and L72[1][7] == (7,))
ok('at most twice = no multiple of 3; Glaisher for d = 2..5', all(len(tw(n, d)) == len(no(n, d)) for d in (2, 3, 4, 5) for n in range(1, 19)))
ok('greatest part k = exactly k parts', all(sum(q[0] == k for q in parts(n)) == sum(len(q) == k for q in parts(n)) for n in range(1, 15) for k in range(1, n+1)))
print('--- 4.6')
def tile(h_, w, shapes):                      # tilings of an h x w board, cell by cell
    @lru_cache(None)
    def go(st):
        if all(st): return 1
        i = st.index(False); r_, c = i % h_, i//h_; tot = 0
        for a_, b in shapes:
            if r_+a_ > h_ or c+b > w: continue
            cells = [(c+q)*h_+r_+p_ for p_ in range(a_) for q in range(b)]
            if any(st[z] for z in cells): continue
            l = list(st)
            for z in cells: l[z] = True
            tot += go(tuple(l))
        return tot
    return go((False,)*(h_*w))
ans('c4-06-003', tile(1, 10, [(1, 1), (1, 2)]), 'strip n = 10'); ok('   a_1, a_2', (tile(1, 1, [(1, 1)]), tile(1, 2, [(1, 1), (1, 2)])) == (1, 2))
ans('c4-06-004', tile(2, 8, [(2, 2), (1, 2), (2, 1)]), '2 x 8'); ok('   formula', all(tile(2, n, [(2, 2), (1, 2), (2, 1)]) == (2**(n+1)+(-1)**n)//3 for n in range(1, 9)))
ans('c4-06-005', sum(all(q[i] <= q[i+1] for i in range(4)) for q in I.product(*[range(i+1) for i in range(5)])), 'increasing f(i) < i')
def digits(n): return sum(not any({a_, b} == {1, 2} for a_, b in zip(w, w[1:])) for w in I.product((1, 2, 3, 4), repeat=n))
ans('c4-06-006', digits(8), '1 and 2 not adjacent')
comp = lambda n: [v for v in I.product(range(n+1), repeat=n) if sum(v) == n and all(sum(v[:i]) >= i for i in range(1, n+1))]
ans('c4-06-007', len(comp(6)), 'n-tuples')
word = lambda v: ''.join('1'*a_+'0' for a_ in v)
ok('   a_i = the 1s right before the ith 0 gives the matched sequences', all(all(word(v)[:i].count('1') >= word(v)[:i].count('0') for i in range(2*n+1)) for n in range(1, 6) for v in comp(n)) and all(len(comp(n)) == cat(n) for n in range(1, 7)))
wk = lambda n: list(I.combinations_with_replacement(range(1, n+1), n))
one = [sum(sum(a_ == i+1 for i, a_ in enumerate(v)) == 1 for v in wk(n)) for n in range(1, 9)]
ans('c4-06-008', one[-1], 'exactly one a_i = i'); ok('   the hint 1, 2, 5, ... [text]', ','.join(map(str, one)) in B['c4-06-008']['hints'] and one == [cat(n) for n in range(1, 9)])
ok('c4-06-009 C(2n-1,n)', all(len(wk(n)) == C(2*n-1, n) for n in range(1, 9)))
def walk(n, end): return sum(1 for w in I.product((1, -1), repeat=2*n-1) if all(1+sum(w[:i]) >= 0 for i in range(2*n)) and 1+sum(w) == end)
ans('c4-06-010', walk(5, 0), 'walks to 0'); ok('   none with a_2n = 1', all(walk(n, 1) == 0 for n in range(1, 6)))
X = sp.symbols('x1:7'); ans('c4-06-011', len(sp.Poly(sp.prod([sum(X[:i]) for i in range(1, 7)]), *X).terms()), 'terms of the product')
ans('c4-06-012', sum(bin(w).count('1') >= 2 for w in range(1024)), 'at least two heads'); ok('   recurrence', it(lambda a, n: 2*a[-1]+n-1, [0], 12) == [2**n-n-1 for n in range(12)])
a0 = [0, 3, 1, 4, 1, 5, 9, 2]; G = sum(c*x**n for n, c in enumerate(a0))
co = lambda e: [sp.expand(e).coeff(x, n) for n in range(len(a0))]
ok('c4-06-014, 015, 016', co(x*sp.diff(G, x)+x**2*sp.diff(G, x, 2)) == [n*n*c for n, c in enumerate(a0)] and co(sp.integrate(sp.expand(sp.integrate(sp.expand(G/x), x)/x), x)) == [0]+[R(c, n*n) for n, c in enumerate(a0) if n] and co(G.subs(x, 3*x)) == [3**n*c for n, c in enumerate(a0)])
ok('c4-06-017, 018, 020', all(ser((1-x)**-k, 8) == [C(n+k-1, k-1) for n in range(8)] for k in range(1, 6)) and ser(sp.log(1+x), 6) == [0]+[R((-1)**(n+1), n) for n in range(1, 6)] and ser(1/(1-2*x)+1/(1-3*x), 8) == eg(sp.exp(2*x)+sp.exp(3*x), 8) == [2**n+3**n for n in range(8)])
z = sp.symbols('z', positive=True); Gz = G.subs(x, z), G.subs(x, -z)
ok('c4-06-019', sp.expand((Gz[0]+Gz[1])/2) == sum(c*z**n for n, c in enumerate(a0) if n % 2 == 0) and sp.expand((Gz[0]-Gz[1])/(2*z)) == sum(c*z**(n-1) for n, c in enumerate(a0) if n % 2))
ok('c4-06-022', all(sp.integrate(sp.exp(-t)*t**n, (t, 0, sp.oo)) == f(n) for n in range(6)))
gf2 = lambda m: x**m/sp.prod([1-i*x for i in range(1, m+1)])
ans('c4-06-023', ser(gf2(3), 9)[8], 'S(8,3)'); ok('   all m', all(ser(gf2(m), 9) == [S2(n, m) for n in range(9)] for m in range(1, 5)))
ok('c4-06-024, 026', all(eg((sp.exp(x)-1)**m/f(m), 8) == [S2(n, m) for n in range(8)] and eg(sp.log(1/(1-x))**m/f(m), 8) == [S1(n, m) for n in range(8)] for m in range(1, 5)) and eg(sp.log(1/(1-x))**2, 3)[2] == 2 and S1(2, 2) == 1)
cyc = lambda p_: len({min(orb) for orb in [tuple(sorted(_orb(p_, i))) for i in range(len(p_))]})
def _orb(p_, i):
    o = [i]
    while p_[o[-1]] != i: o.append(p_[o[-1]])
    return o
ok('c4-06-025 rising factorial = permutations by cycles', all(S1(m, n) == sum(cyc(q) == n for q in I.permutations(range(m))) for m in range(1, 7) for n in range(m+1)))
ok('c4-06-027', all(eg((x/sp.log(1+x))**m, m)[n]*C(m-1, n) == S2(m, m-n) and eg((x/(1-sp.exp(-x)))**m, m)[n]*C(m-1, n) == S1(m, m-n) for m in range(1, 7) for n in range(m)) and ser(x/sp.log(1+x), 3) == [1, R(1, 2), R(-1, 12)])
eul = lambda n, m: sum(sum(a_ < b for a_, b in zip(q, q[1:])) == m for q in I.permutations(range(n))) if n else int(m == 0)
def two(e, T, N=6): q = [sp.Poly(sp.expand(sp.simplify(c*f(n))), y) for n, c in enumerate(ser(e, N))]; return all(q[n].coeff_monomial(y**m) == T(n, m) for n in range(N) for m in range(N))
ok('c4-06-028 the four lines', two(sp.exp(x*(y+1)), C) and two(sp.exp((sp.exp(x)-1)*y), S2) and two(sp.exp(-y*sp.log(1-x)), S1) and two((1-y)/(sp.exp(x*(y-1))-y), eul))
ok('c4-06-029 the limit y -> 1', sp.simplify(sp.limit((1-y)/(sp.exp(x*(y-1))-y), y, 1)-1/(1-x)) == 0 and all(sum(eul(n, m) for m in range(n+1)) == f(n) for n in range(7)))
bell = it(lambda b, n: sum(C(n-1, k)*b[k] for k in range(n)), [1], 11)
ans('c4-06-030', sum(S2(10, k) for k in range(11)), 'B_10'); ok('   recurrence and egf', bell[10] == 115975 and eg(sp.exp(sp.exp(x)-1), 8) == bell[:8])
w = [0, 1]
for n in range(2, 12): w.append(-2*n*w[n-1]+sum(C(n, k)*w[k]*w[n-k] for k in range(1, n)))      # k = 0, n contribute 0
ans('c4-06-031', w[8], 'a_8'); ok('   closed forms', eg((1+2*x-sp.sqrt(1+4*x**2))/2, 10) == w[:10] and all(w[2*m] == (-1)**m*f(2*m)*cat(m-1) and w[2*m+1] == 0 for m in range(1, 6)))
inv = [sum(all(q[q[i]] == i for i in range(n)) for q in I.permutations(range(n))) for n in range(8)]
iv = it(lambda a, n: a[-1]+(n-1)*a[-2], [1, 1], 11)
ans('c4-06-033', iv[10], 'a_10'); ok('   involutions counted, egf', iv[:8] == inv and eg(sp.exp(x+x**2/2), 8) == inv)
ok('c4-06-034', all(ders[n] == (n-1)*(ders[n-1]+ders[n-2]) for n in range(2, 8)) and sp.simplify(sp.diff(sp.log(sp.exp(-x)/(1-x)), x)-x/(1-x)) == 0)
ans('c4-06-036', len(no(10, 2)), 'odd parts of 10'); ok('   distinct = odd', all(len(tw(n, 2)) == len(no(n, 2)) for n in range(1, 25)))
def compo(n): 
    if n == 0: return [()]
    return [(i,)+q for i in range(1, n+1, 2) for q in compo(n-i)]
ans('c4-06-037', len(compo(10)), 'odd compositions of 10'); ok('   F_n, and the five of 5 [text]', all(len(compo(n)) == fib[n] for n in range(1, 15)) and {tuple(map(int, q.split('+'))) for q in re.findall(r'\$(5=1\+1.*?)\$', B['c4-06-037']['body'])[0].split('=')} == set(compo(5)))
M = 300; mu = [0]+[int(sp.functions.combinatorial.numbers.mobius(n)) if hasattr(sp.functions.combinatorial.numbers, 'mobius') else int(sp.mobius(n)) for n in range(1, M)]
phi = [0]+[sum(math.gcd(k, n) == 1 for k in range(1, n+1)) for n in range(1, M)]
dconv = lambda a_, b: [0]+[sum(a_[d]*b[n//d] for d in range(1, n+1) if n % d == 0) for n in range(1, M)]
ones = [0]+[1]*(M-1); ident = list(range(M))
ok('c4-06-043, 044: mu * 1 = e, phi * 1 = n (zeta(x-1)/zeta(x))', dconv(mu, ones) == [0, 1]+[0]*(M-2) and dconv(phi, ones) == ident)
ok('c4-06-044 the factor of a prime', all(ser(((1-x)/(1-p_*x)), 7) == [1]+[p_**k-p_**(k-1) for k in range(1, 7)] for p_ in (2, 3, 5)))
Nm = 12; lf = sum(R(mu[n], n)*sum(x**(n*k)/sp.Integer(k) for k in range(1, Nm)) for n in range(1, Nm))
ok('c4-06-046 ln f = x', [sp.expand(lf).coeff(x, i) for i in range(1, Nm)] == [1]+[0]*(Nm-2))
bins = [sum('111' not in format(v, f'0{n}b') for v in range(2**n)) if n else 1 for n in range(11)]
ans('c4-06-048', bins[10], 'no 111'); ok('   recurrence', bins == it(lambda a, n: a[-1]+a[-2]+a[-3], [1, 2, 4], 11))
def stairs(n): return 1 if n == 0 else sum(stairs(n-k) for k in (1, 2, 3) if k <= n)
ans('c4-06-049', stairs(10), 'staircase')
v = it(lambda a, n: 5*a[-1]-6*a[-2], [1, 4], 12); ans('c4-06-050', v[10], 'a_10'); ok('   2*3^n-2^n', v == [2*3**n-2**n for n in range(12)])
ev = [sum(q.count(0) % 2 == 0 for q in I.product(range(3), repeat=n)) for n in range(8)]
ans('c4-06-051', ev[6], 'even number of 0s'); ok('   (3^n+1)/2 and egf', ev == [(3**n+1)//2 for n in range(8)] and eg((sp.exp(3*x)+sp.exp(x))/2, 8) == ev and sp.simplify((sp.cosh(x)*sp.exp(2*x)-(sp.exp(3*x)+sp.exp(x))/2).rewrite(sp.exp)) == 0)
ans('c4-06-052', regions(10), 'regions of 10 lines')
def bst(q):
    if not q: return None
    return (q[0], bst(tuple(i for i in q if i < q[0])), bst(tuple(i for i in q if i > q[0])))
ans('c4-06-053', len({bst(q) for q in I.permutations(range(6))}), 'binary search trees')
dom = [(1, 2), (2, 1)]; tt = [1]+[tile(3, 2*m, dom) for m in range(1, 5)]
ans('c4-06-054', tt[4], '3 x 8'); ok('   t_m, odd n', tt == it(lambda a, n: 4*a[-1]-a[-2], [1, 3], 5) and tile(3, 3, dom) == tile(3, 5, dom) == 0)
us = [0, 1]                                    # u_m = t_(m-1) + u_(m-1), t_m = t_(m-1) + 2u_m
tu = [1, 3]
for m in range(2, 5): us.append(tu[-1]+us[-1]); tu.append(tu[-1]+2*us[-1])
ok('   the system with u_m', tu == tt)
A6 = sp.Matrix(6, 6, lambda i, j: int(i != j)); ans('c4-06-055', (A6**8).trace(), 'pizza 8 slices 6 colours'); ok('   open pizza 6*5^7 = 468750', sum(A6**7) == 468750)
ans('c4-06-056', eul(6, 2), 'two ascents')
alt = lambda n: sum(all((q[i] < q[i+1]) == (i % 2 == 0) for i in range(n-1)) for q in I.permutations(range(n)))
An = eg(sp.sec(x)+sp.tan(x), 11)
ans('c4-06-057', An[10], 'A_10'); ok('   counted to 8; 2F\' = F^2+1', An[1:9] == [alt(n) for n in range(1, 9)] and sp.simplify(2*sp.diff(sp.sec(x)+sp.tan(x), x)-(sp.sec(x)+sp.tan(x))**2-1) == 0)
FA = {b['id']: b['fields'] for b in parse(open(f'{SRC}/fa/fa-4.md').read())['blocks']}
mth = lambda q: sorted(re.sub(r'\s', '', m[0] or m[1]) for m in re.findall(r'\$\$(.+?)\$\$|\$(.+?)\$', re.sub(r'\{(\w+)\\atopwithdelims\\langle\\rangle ?(\w+)\}', r'\\genfrac\\langle\\rangle{0pt}{}{\1}{\2}', q), re.S))
ok('c4-06-028, 029: formulas equal to the Persian but for \\genfrac', all(mth(FA[i][k]) == mth(B[i][k]) for i in ('c4-06-028', 'c4-06-029') for k in FA[i]))
need = {i for i, b in BB.items() if i.startswith(('c4-04', 'c4-05', 'c4-06')) and 'answer' in b['lock']}
ok(f'every numeric answer checked ({len(need)})', need == seen)
print('ALL GOOD' if not bad else f'{len(bad)} WRONG: {bad}'); sys.exit(bool(bad))

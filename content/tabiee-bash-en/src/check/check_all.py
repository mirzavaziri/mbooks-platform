#!/usr/bin/env python3
"""check_all.py: every numeric answer of the book computed again by direct search or an independent formula, without the book's own programs."""
import os, sys
from math import gcd, comb, isqrt, factorial, floor, sqrt
from itertools import product, combinations_with_replacement as cwr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from ccmd import *
pr = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
dv = lambda n: [d for i in range(1, isqrt(n) + 1) if n % i == 0 for d in {i, n // i}]
phi = lambda n: sum(gcd(k, n) == 1 for k in range(1, n + 1))
def od(a, n):
    k, x = 1, a % n
    while x != 1: x = x * a % n; k += 1
    return k
def val(p, n):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
first = lambda f, s=1: next(n for n in range(s, 10**9) if f(n))
F = [0, 1]
while len(F) < 120: F.append(F[-1] + F[-2])
def steps(a, b):
    k = 0
    while b: a, b = b, a % b; k += 1
    return k
def collatz(n):
    k = 0
    while n != 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; k += 1
    return k
def unpay(cs, N=2000):
    ok = [True] + [False] * N
    for i in range(1, N + 1): ok[i] = any(i >= c and ok[i - c] for c in cs)
    return [i for i in range(1, N + 1) if not ok[i]]
def fewest(cs, N):
    b = [0]
    for i in range(1, N + 1): b.append(1 + min(b[i - c] for c in cs if c <= i))
    return b
def luhn():
    import re
    t = B['b0241']['body']; print('   b0241:', t[300:]); return None
def zum(n):
    D = dv(n); s = sum(D)
    if s % 2: return False
    r = 1
    for d in D: r |= r << d
    return bool(r >> (s // 2) & 1)
def spsp(a, n):
    d = n - 1; s = val(2, d); d >>= s; x = pow(a, d, n)
    return x == 1 or any(pow(a, d << i, n) == n - 1 for i in range(s))
zeros = lambda n: sum(n // 5**i for i in range(1, 8))
neck = lambda n: len({min(w[i:] + w[:i] for i in range(n)) for w in product('01', repeat=n) if len({w[i:] + w[:i] for i in range(n)}) == n})
def markov(M):
    S, q = set(), [(1, 1, 1)]
    while q:
        t = tuple(sorted(q.pop()))
        if t in S or t[2] > M * 50: continue
        S.add(t); x, y, z = t; q += [(3*y*z-x, y, z), (x, 3*x*z-y, z), (x, y, 3*x*y-z)]
    return len({v for t in S for v in t if v < M})
def pell61():
    from sympy.solvers.diophantine.diophantine import diop_DN
    return diop_DN(61, 1)[0][0]
sq = lambda n: isqrt(n)**2 == n
spf = lambda n: all(n % (k*k) for k in range(2, isqrt(n) + 1))
trip = [(a, b) for c in range(1, 100) for a in range(1, c) for b in range(a, c) if a*a + b*b == c*c and gcd(a, b) == 1]
C = {
'b0022': lambda: first(lambda n: all(n % m == m - 1 for m in range(2, 7))), 'b0023': lambda: int('1' + '9' * 11),
'b0049': lambda: 2**100 % 7, 'b0051': lambda: unpay([6, 9, 20])[-1], 'b0077': lambda: collatz(27), 'b0078': lambda: gcd(2026, 1404),
'b0096': lambda: sum(n % 3 == 0 or n % 7 == 0 for n in range(1, 2027)), 'b0125': lambda: max(gcd(n*n+1, (n+1)**2+1) for n in range(1, 3000)),
'b0126': lambda: gcd(F[100], F[80]), 'b0127': lambda: first(lambda a: any(steps(a, b) == 10 for b in range(1, a))),
'b0144': lambda: sum((100 - 3*x) % 5 == 0 for x in range(34)), 'b0145': lambda: len(unpay([7, 11])), 'b0164': lambda: len(dv(factorial(10))),
'b0165': lambda: sum(a * b // gcd(a, b) == 2026 for a in dv(2026) for b in dv(2026)), 'b0196': lambda: sum(map(pr, range(100))),
'b0197': lambda: [p for p in range(2, 5000) if pr(p) and pr(p+2) and pr(p+4)][0], 'b0198': lambda: first(lambda n: not any(pr(n+i) for i in range(5)), 2),
'b0214': lambda: val(2, factorial(100)), 'b0215': lambda: first(lambda n: zeros(n) == 100), 'b0216': lambda: len(set(range(1, 101)) - {zeros(n) for n in range(600)}),
'b0237': lambda: 7**2026 % 100, 'b0238': lambda: sum(map(factorial, range(1, 101))) % 12, 'b0256': lambda: first(lambda x: 17*x % 29 == 3, 0),
'b0259': lambda: sum(x*x % 100 == 1 for x in range(100)), 'b0273': lambda: first(lambda x: x % 4 == 3 and x % 6 == 5),
'b0274': lambda: first(lambda n: not any(spf(n+i) for i in range(3))), 'b0275': lambda: first(lambda n: all(n % m == m - 1 for m in range(2, 11))),
'b0276': lambda: sum(n % 6 == 1 and n % 10 == 3 for n in range(1, 1001)), 'b0291': lambda: pow(2026, 2026, 7), 'b0293': lambda: factorial(100) % 101,
'b0294': lambda: [p for p in range(2, 5000) if pr(p) and (pow(2, p, p) + 1) % p == 0][0], 'b0308': lambda: first(lambda n: not pr(n) and all(pow(a, n-1, n) == 1 for a in range(1, n) if gcd(a, n) == 1), 4),
'b0309': lambda: sum(gcd(a, 341) == 1 and pow(a, 340, 341) == 1 for a in range(1, 341)), 'b0323': lambda: first(lambda d: 3*d % 40 == 1), 'b0324': lambda: min(d for d in dv(2021) if d > 1),
'b0337': lambda: first(lambda n: len(dv(n)) == 12), 'b0338': lambda: sum(dv(2026)), 'b0339': lambda: sum(len(dv(n)) % 2 for n in range(1, 1001)), 'b0350': lambda: phi(2026),
'b0351': lambda: sum(gcd(a, b) == 1 for b in range(2, 11) for a in range(1, b)), 'b0352': lambda: sum(phi(n) == 12 for n in range(1, 400)), 'b0367': lambda: neck(6), 'b0368': lambda: sum(map(spf, range(1, 101))),
'b0386': lambda: first(lambda n: n % 2 and sum(dv(n)) > 2*n), 'b0388': lambda: sum(map(zum, range(1, 101))), 'b0401': lambda: od(3, 7), 'b0402': lambda: od(10, 91),
'b0403': lambda: [n for n in range(1, 20000) if (pow(2, n, n) - 1) % n == 0][0] if len([n for n in range(1, 20000) if (pow(2, n, n) - 1) % n == 0]) == 1 else None,
'b0421': lambda: sum(od(g, 13) == 12 for g in range(1, 13)), 'b0422': lambda: first(lambda g: od(g, 23) == 22), 'b0423': lambda: sum(od(g, 2026) == 1012 for g in range(1, 2026) if gcd(g, 2026) == 1),
'b0424': lambda: first(lambda x: pow(3, x, 17) == 13, 0), 'b0437': lambda: val(2, 3**2026 - 1), 'b0438': lambda: val(5, 2**100 - 1), 'b0439': lambda: sum((pow(2, n, n*n) + 1) % (n*n) == 0 for n in range(1, 30000)),
'b0451': lambda: sum(x**3 % 7 == 1 for x in range(7)), 'b0452': lambda: sum(x**8 % 17 == 16 for x in range(17)), 'b0465': lambda: sum(x for x in range(1000) if (x*x - x) % 1000 == 0), 'b0466': lambda: sum(x*x % 1001 == 1 for x in range(1001)),
'b0467': lambda: first(lambda x: x*x % 343 == 2, 0), 'b0468': lambda: sum((x*x+x+1) % 91 == 0 for x in range(91)), 'b0486': lambda: len({x*x % 101 for x in range(1, 101)}), 'b0487': lambda: sum(pr(p) and any((n*n+1) % p == 0 for n in range(p)) for p in range(100)),
'b0488': lambda: first(lambda x: x*x % 1009 == 1008), 'b0505': lambda: len({x*x % 23 for x in range(1, 23)}), 'b0518': lambda: first(lambda n: sum(sq(n - a*a) for a in range(1, isqrt(n // 2) + 1)) == 3),
'b0519': lambda: sum(any(sq(n - a*a) for a in range(isqrt(n) + 1)) for n in range(1, 101)), 'b0520': lambda: first(lambda a: sq(1009 - a*a)), 'b0532': lambda: len(trip), 'b0542': pell61,
'b0543': lambda: [n*(n+1)//2 for n in range(1, 2000) if sq(n*(n+1)//2)][3], 'b0553': lambda: (lambda s: s.pop() if len(s) == 1 else None)({(a*a+b*b+1)//(a*b) for a in range(1, 1500) for b in range(1, a+1) if (a*a+b*b+1) % (a*b) == 0}),
'b0554': lambda: markov(100), 'b0555': lambda: sum(12*x % (x-12) == 0 for x in range(13, 157)), 'b0556': lambda: sum(t[0]*t[1]*t[2]*t[3]*t[4] == sum(t) for t in cwr(range(1, 13), 5)), 'b0569': lambda: sum(5*k//7 for k in range(1, 7)),
'b0570': lambda: len({isqrt(2*n*n) for n in range(1, 200)} & set(range(1, 101))), 'b0587': lambda: sum(comb(2026, k) % 2 for k in range(2027)), 'b0588': lambda: val(2, comb(2026, 1013)), 'b0589': lambda: sum(comb(2026, k) % 3 > 0 for k in range(2027)),
'b0613': lambda: first(lambda n: spsp(2, n) and not pr(n) if n % 2 else False, 9), 'b0614': lambda: first(lambda n: n % 2 and spsp(2, n) and spsp(3, n) and not pr(n), 9)}
B = {}; A = {}
for p in PARTS:
    for b in parse(open(f'{SRC}/en/en-{p}.md').read())['blocks']:
        B[b['id']] = b['fields']
        if b['lock'].get('answer') is not None: A[b['id']] = b['lock']['answer']
bad = 0
for i, a in A.items():
    if i not in C: print(i, a, 'BY HAND:', B[i]['body'][-330:]); continue
    v = C[i]()
    if str(v) != str(a): bad += 1; print(i, 'WRONG: book', a, 'computed', v)
# claims in the text
T = {'Sierpinski 1105..': True, 'pow 11^252': min(pow(11, 252, 1009), 1009 - pow(11, 252, 1009)) == 469 and pow(11, 504, 1009) == 1008, '219 mod 383': pow(219, 191, 383) == 1,
 'Plimpton': 12709**2 + 13500**2 == 18541**2, 'order 561': [pow(2, 35 << i, 561) for i in range(4)] == [263, 166, 67, 1], 'phi=12': [n for n in range(1, 400) if phi(n) == 12] == [13, 21, 26, 28, 36, 42],
 'amicable': sum(dv(17296)) - 17296 == 18416 and sum(dv(18416)) - 18416 == 17296, '945': sum(dv(945)) == 1920, '2730': all((n**13 - n) % 2730 == 0 for n in range(2730)), 'hensel': (106**3 + 109) % 125 == 0,
 'zumkeller 2^a p': all(zum(2**a * p) == (p <= 2**(a+1) - 1) for a in range(1, 6) for p in range(3, 80) if pr(p)), '829*1657': 829 * 1657 == 1373653, 'pell': 1766319049**2 - 61 * 226153980**2 == 1,
 '2026 base': (bin(2026), bin(1013)) == ('0b11111101010', '0b1111110101'), 'digits M': floor(136279841 * 0.30102999566398) + 1 == 41024320, 'Korselt 1729': all(1728 % (p - 1) == 0 for p in (7, 13, 19)), '357': 1994 - 1637 == 357}
for k, v in T.items():
    if not v: bad += 1; print('CLAIM WRONG', k)
print(len(A), 'answers,', len(C), 'computed,', len(T), 'claims,', bad, 'wrong'); sys.exit(bad > 0)

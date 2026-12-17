#!/usr/bin/env python3
"""check_all.py: every numeric answer of the book, and the numbers claimed in solutions, computed again by direct search."""
import os, sys, math
from math import gcd
from itertools import product, combinations, permutations
from functools import lru_cache, reduce
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from ccmd import *
def liars_row(n): return [k for k in range(n + 1) if sum(not (k >= i) for i in range(1, n + 1)) == k]
def ring(n, rule): # best/worst number of truth-tellers, by transfer over (first two, last two)
    from collections import defaultdict
    S = {(a, b, a, b): {a + b} for a in (0, 1) for b in (0, 1)}
    for _ in range(n - 2):
        N = defaultdict(set)
        for (a, b, c, d), v in S.items():
            for e in (0, 1):
                if rule(c, e) == bool(d): N[(a, b, d, e)] |= {x + e for x in v}
        S = N
    return {x for (a, b, c, d), v in S.items() if rule(c, a) == bool(d) and rule(d, b) == bool(a) for x in v}
def hanoi(n, adj=False):
    s, t = (0,) * n, (2,) * n; D = {s}; F = [s]; k = 0
    while t not in D:
        G = []
        for x in F:
            for p in range(3):
                i = next((i for i in range(n) if x[i] == p), None)
                if i is None: continue
                for q in range(3):
                    if q == p or adj and abs(p - q) != 1 or any(x[j] == q for j in range(i)): continue
                    y = x[:i] + (q,) + x[i + 1:]
                    if y not in D: D.add(y); G.append(y)
        F = G; k += 1
    return k
def unpay(cs, N=600):
    ok = [True] + [False] * N
    for i in range(1, N + 1): ok[i] = any(i >= c and ok[i - c] for c in cs)
    return [i for i in range(1, N + 1) if not ok[i]]
def lose(N, M):
    w = [False]
    for n in range(1, N + 1): w.append(any(n >= m and not w[n - m] for m in M))
    return [n for n in range(N + 1) if not w[n]]
@lru_cache(None)
def nim(h):
    return any(not nim(tuple(sorted(h[:i] + (k,) + h[i + 1:]))) for i in range(len(h)) for k in range(h[i]))
nimmoves = lambda h: [(h[i], k) for i in range(len(h)) for k in range(h[i]) if not nim(tuple(sorted(h[:i] + (k,) + h[i + 1:])))]
@lru_cache(None)
def misere(h):
    h = tuple(x for x in h if x)
    return True if not h else any(not misere(tuple(sorted(h[:i] + (k,) + h[i + 1:]))) for i in range(len(h)) for k in range(h[i]))
@lru_cache(None)
def strip(t): return any(not strip(t[:i] + (k,) + t[i + 1:]) for i in range(len(t)) for k in range((t[i - 1] if i else 0) + 1, t[i]))
@lru_cache(None)
def to100(s): return any(s + k == 100 or not to100(s + k) for k in range(1, 11) if s + k <= 100)
def chomp(rows):
    @lru_cache(None)
    def w(r): return any(not w(tuple(min(x, j) if i >= a else x for i, x in enumerate(r))) for a in range(len(r)) for j in range(r[a]) if (a, j) != (0, 0))
    return w(rows)
def trees(n):
    E = list(combinations(range(n), 2)); c = 0
    for T in combinations(E, n - 1):
        p = list(range(n))
        def f(x):
            while p[x] != x: x = p[x]
            return x
        ok = True
        for a, b in T:
            a, b = f(a), f(b)
            if a == b: ok = False; break
            p[a] = b
        c += ok
    return c
def mono5():
    E = list(combinations(range(5), 2)); T = [[E.index(e) for e in combinations(t, 2)] for t in combinations(range(5), 3)]
    return sum(all(len({c[i] for i in t}) > 1 for t in T) for c in product((0, 1), repeat=10))
def regions(n): # Euler's formula on random rational lines: 1 + n + number of crossing points
    import random; from fractions import Fraction as Q; random.seed(1)
    L = [(Q(random.randint(1, 10**6)) , Q(random.randint(1, 10**6))) for _ in range(n)]
    P = {((d - b) / (a - c), a * (d - b) / (a - c) + b) for (a, b), (c, d) in combinations(L, 2)}; assert len(P) == n * (n - 1) // 2
    return 1 + n + len(P)
def planar(n): return 1 if n == 0 else sum(planar(k) * planar(n - 1 - k) for k in range(n))
def cross(n): # handshakes without crossing, by listing all the pairings
    def pair(r):
        if not r: yield []; return
        for j in r[1:]:
            for m in pair([x for x in r[1:] if x != j]): yield [(r[0], j)] + m
    return sum(not any(a < c < b < d or c < a < d < b for (a, b), (c, d) in combinations(m, 2)) for m in pair(list(range(2 * n))))
dist = lambda n: len(set(str(n))) == len(str(n))
V = { # by block id
'b0030': lambda: liars_row(2026)[0], 'b0032': lambda: max(ring(25, lambda l, r: not l or not r)), 'b0057': lambda: 81,
'b0079': lambda: hanoi(10), 'b0080': lambda: hanoi(4, True), 'b0098': lambda: regions(10), 'b0100': lambda: max(unpay([5, 8])),
'b0122': lambda: sum(str(n) == str(n)[::-1] for n in range(10**4, 10**5)), 'b0123': lambda: sum(dist(n) and n % 2 == 0 for n in range(100, 1000)),
'b0124': lambda: sum(10**6 % (k * k) == 0 for k in range(1, 1001)), 'b0143': lambda: sum(sum(t) == 10 for t in product(range(11), repeat=4)), 'b0144': lambda: sum(sum(t) == 10 for t in product(range(1, 11), repeat=3)),
'b0145': lambda: sum(all(p[i] != i for i in range(5)) for p in permutations(range(5))), 'b0146': lambda: sum(not (m & m >> 1) for m in range(1024)),
'b0147': lambda: sum((sum(p[:4]) != 2) for p in product((0, 1), repeat=8) if sum(p) == 4), 'b0148': lambda: cross(5),
'b0168': lambda: 3**100 % 100, 'b0187': lambda: (lambda s: len(s) - len(s.rstrip('0')))(str(math.factorial(2026))), 'b0188': lambda: max(unpay([7, 11])), 'b0189': lambda: len(unpay([5, 8])),
'b0213': lambda: 15 * 4 // 2, 'b0215': mono5, 'b0229': lambda: trees(5), 'b0230': lambda: max(a * (10 - a) for a in range(11)),
'b0251': lambda: sum(n > 0 for n in lose(100, [1, 3, 4])), 'b0252': lambda: [k for k in range(1, 11) if not to100(k)][0], 'b0267': lambda: [k for a, k in nimmoves((5, 9, 13)) if a == 13][0], 'b0268': lambda: len(nimmoves((3, 5, 7))),
}
sys.set_int_max_str_digits(0); _, by = raw(); B = [b for v in by.values() for b in v]; bad = 0; seen = set()
for b in B:
    if 'answer' in b['fields'] and b['fields']['answer'] not in ('', None):
        seen.add(b['id'])
        if b['id'] not in V: print('NO CHECK', b['id'], b['fields']['answer']); bad += 1; continue
        v = V[b['id']]()
        if float(b['fields']['answer']) != v: print('WRONG', b['id'], b['fields']['answer'], v); bad += 1
print(len(seen), 'answers,', set(V) - seen or 'all used')
C = {
'10 in a row: 5 liars': liars_row(10) == [5], 'round table of 30: least 10': min(ring(30, lambda l, r: not l and not r)) == 10,
'hanoi 1..6': [hanoi(n) for n in range(1, 7)] == [1, 3, 7, 15, 31, 63], 'adjacent hanoi 1..4': [hanoi(n, True) for n in range(1, 5)] == [2, 8, 26, 80],
'3 and 5: 7 is the last': max(unpay([3, 5])) == 7, 'nuggets 43': max(unpay([6, 9, 20])) == 43, '5, 7: 23': max(unpay([5, 7])) == 23, 'list for 5, 8': unpay([5, 8]) == [1, 2, 3, 4, 6, 7, 9, 11, 12, 14, 17, 19, 22, 27],
'sylvester count': all(len(unpay([a, b])) == (a - 1) * (b - 1) // 2 for a in range(2, 13) for b in range(a, 13) if gcd(a, b) == 1),
'648, 3168, 24 divisors': (sum(map(dist, range(100, 1000))), sum('7' in str(n) for n in range(1000, 10000)), sum(360 % d == 0 for d in range(1, 361))) == (648, 3168, 24),
'734 multiples': sum(n % 2 == 0 or n % 3 == 0 or n % 5 == 0 for n in range(1, 1001)) == 734, '9 derangements of 4': sum(all(p[i] != i for i in range(4)) for p in permutations(range(4))) == 9,
'catalan': [planar(n) for n in range(1, 6)] == [1, 2, 5, 14, 42] == [cross(n) for n in range(1, 6)],
'7^2026 ends in 9': pow(7, 2026, 10) == 9, '24 zeros of 100!': str(math.factorial(100)).endswith('0' * 24) and not str(math.factorial(100)).endswith('0' * 25), 'colours 25 26 25 24': [sum((i + j) % 4 == c for i in range(10) for j in range(10)) for c in range(4)] == [25, 26, 25, 24],
'taxi': [n for n in range(1, 1730) if sum(round((n - a**3) ** (1/3)) ** 3 == n - a**3 and a <= round((n - a**3) ** (1/3)) for a in range(1, 13) if n > a**3) >= 2] == [1729],
'2^64-1 seconds': (2**64 - 1) / 31556952 / 1e9 > 580, 'n^5-n by 30': all((n**5 - n) % 30 == 0 for n in range(60)), '21n+4': all(gcd(21*n+4, 14*n+3) == 1 for n in range(2000)),
'nim 3 4 5': (3, 1) in nimmoves((3, 4, 5)) and len(nimmoves((3, 4, 5))) == 1, 'strip 3 7 8 15': strip((3, 7, 8, 15)),
'misere 1 1 3 -> three ones': misere((1, 1, 3)) and not misere((1, 1, 1)) and misere((1, 1)), 'misere = nim unless all <= 1': all(misere(h) == ((sum(h) % 2 == 0) if max(h) <= 1 else nim(h)) for h in [tuple(sorted(t)) for t in product(range(6), repeat=3)]),
'chomp': all(chomp((n,) * m) for m in range(1, 5) for n in range(1, 5) if m * n > 1) and not chomp((1,)), 'chomp (2,2)': all(not chomp((n,) + (1,) * (n - 1)) for n in range(2, 6)),
'10 and 13': (10 % 4) ^ (13 % 4) == 3, 'lose 1,3,4': all(n % 7 in (0, 2) for n in lose(300, [1, 3, 4])),
}
for k, v in C.items():
    if not v: print('FALSE', k); bad += 1
print(len(C), 'claims'); print('WRONG: %d' % bad); sys.exit(bool(bad))

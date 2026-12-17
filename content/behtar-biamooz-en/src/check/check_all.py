#!/usr/bin/env python3
"""check_all.py: the numeric answers and the main numbers of the text, computed again by direct search."""
import os, sys
from functools import lru_cache
from itertools import permutations, product, combinations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools')); sys.setrecursionlimit(100000)
from ccmd import *
def subtract(n, k, last_wins=True):
    w = [not last_wins]
    for i in range(1, n + 1): w.append(any(not w[i - t] for t in range(1, min(k, i) + 1)))
    return w
def wyt(N=40):
    L = set()
    for s in range(2 * N):
        for a in range(N):
            b = s - a
            if 0 <= b < N and not any((a - t, b) in L or (a - t, b - t) in L for t in range(1, a + 1)) and not any((a, b - t) in L for t in range(1, b + 1)): L.add((a, b))
    return L
L = wyt()
def wmoves(a, b): return sum((a - t, b) in L for t in range(1, a + 1)) + sum((a, b - t) in L for t in range(1, b + 1)) + sum((a - t, b - t) in L for t in range(1, min(a, b) + 1))
@lru_cache(None)
def fib(n, m): return any(n == t or not fib(n - t, 2 * t) for t in range(1, min(n, m) + 1))
def second_wins(rows):
    @lru_cache(None)
    def w(s):
        for i, r in enumerate(s):
            for t in (1, 2):
                for a in range(r - t + 1):
                    if not w(tuple(sorted([x for x in s[:i] + s[i + 1:] + (a, r - t - a) if x]))): return True
        return False
    return not w(rows)
def egypt(a, b):
    o = []
    while a: q = -(-b // a); o.append(q); a, b = a * q - b, b * q
    return o
def golomb(n):
    l = n
    while True:
        for c in combinations(range(1, l), n - 2):
            p = (0,) + c + (l,); d = [y - x for x, y in combinations(p, 2)]
            if len(set(d)) == len(d): return l
        l += 1
def jugs():
    S = {(0, 0)}; F = S; k = 0
    while not any(4 in s for s in F):
        k += 1; F = {t for a, b in F for t in ((3, b), (a, 5), (0, b), (a, 0), (a - min(a, 5 - b), b + min(a, 5 - b)), (a + min(b, 3 - a), b - min(b, 3 - a)))} - S; S |= F
    return k
inv = lambda p: sum(a > b for a, b in combinations(p, 2))
R = {'b0117': 2026 % 5, 'b0118': 1 if subtract(50, 6, False)[50] else 2, 'b0119': wmoves(23, 28), 'b0120': wmoves(20, 30),
 'b0121': [t for t in range(1, 20) if not fib(20 - t, 2 * t)], 'b0232': max(n for n in range(200) if not any((n - 7 * a) % 11 == 0 for a in range(n // 7 + 1))),
 'b0160': next(d for d in range(1, 999) if not d % 4 and not d % 6 and not d % 9), 'b0161': next(d for d in range(1, 999) if d % 5 == 1 and d % 7 == 0),
 'b0233': sum(a + b + c <= 10 for a, b, c in product(range(11), repeat=3)), 'b0234': sum(all(x != i for i, x in enumerate(p)) for p in permutations(range(5))), 'b0301': (20 + 100) % 24,
 'b0303': sum(abs(x) + abs(y) == 10 for x in range(-10, 11) for y in range(-10, 11)), 'b0304': sum(abs(x) + abs(y) <= 10 for x in range(-10, 11) for y in range(-10, 11)),
 'b0385': egypt(3, 7)[-1], 'b0389': golomb(5), 'b0428': len(bin(999)) - 2, 'b0429': inv((4, 1, 3, 5, 2)), 'b0430': inv(range(6, 0, -1)), 'b0431': jugs(), 'b0468': sum(range(201)),
 'b0469': 2 if second_wins((9,)) is False and second_wins((8,)) is False else 1, 'b0506': sum(a + b == 8 for a, b in product(range(1, 7), repeat=2)), 'b0507': sum(sum(d) == 10 for d in product(range(1, 7), repeat=3)),
 'b0508': 28 // 4, 'b0509': 21 // 3, 'b0536': sum(10 * 2 ** (k - 1) for k in range(1, 8)), 'b0566': round(.4 * 200 - .6 * 100), 'b0567': 100 * 150 // 600, 'b0568': round(1000 * 1.1 ** 3), 'b0569': round(1331 / 1.21)}
A = {b['id']: b['lock']['answer'] for l in ('fa', 'en') for p in PARTS for b in parse(open(f'{SRC}/{l}/{l}-{p}.md').read())['blocks'] if b['lock'].get('answer')}; bad = 0
for i, a in A.items():
    if i not in R: print(i, 'answer', a, 'not computed here'); continue
    r = R[i] if isinstance(R[i], list) else [R[i]]
    if float(a) not in r: bad += 1; print(i, 'WRONG', a, R[i])
c = [sum((i + j) % 4 == k for i in range(10) for j in range(10)) for k in range(4)]; assert c[1] == 26 and c[3] == 24, c   # b0470
assert (23 - 15, 28 - 15) in L and sum(sum(d) == 9 for d in product(range(1, 7), repeat=3)) == 25
print(len(R), 'answers computed,', bad, 'wrong'); sys.exit(bad > 0)

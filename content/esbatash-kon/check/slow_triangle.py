# slow, run by hand (about 20 minutes for n=8): for r=4 boxes and two copies of each card, searches all 6^n labellings for a sum whose host sets fail only by the triangle condition; prints 0 for every n<=8
from itertools import combinations,permutations,product
E=list(combinations(range(1,5),2))
# host set by Hall-free direct matching; precompute host for each multiset of 3 edges
P=list(permutations(range(3)))
def host(es):
    H=set()
    for j in range(1,5):
        boxes=[i for i in range(1,5) if i!=j]
        if any(all(boxes[p[k]] not in es[k] for k in range(3)) for p in P): H.add(j)
    return frozenset(H)
HC={es:host(es) for es in product(E,repeat=3)}
import sys
for n in range(6,int(sys.argv[1]) if len(sys.argv)>1 else 9):
    cnt=0; ex=None
    Ds=list(combinations(range(n),3))
    for lt in product(range(6),repeat=n):
        by={}
        for D in Ds:
            h=HC[(E[lt[D[0]]],E[lt[D[1]]],E[lt[D[2]]])]
            if h: by.setdefault(D[0]+D[1]+D[2],set()).add(h)
        for s,F in by.items():
            if any(len(h)==1 for h in F): continue
            edges=[h for h in F if len(h)==2]
            if len(edges)>=3 and all(a&b for a,b in combinations(F,2)) and not frozenset.intersection(*edges):
                cnt+=1; ex=ex or (lt,s+3,sorted(sorted(h) for h in F)); break
    print(n,cnt,ex,flush=True)

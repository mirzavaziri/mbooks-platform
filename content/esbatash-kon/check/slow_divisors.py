# a one-off search, not run by build.sh: D(p^5 q^2) has a Langford sequence (81 s); D(p^4 q^3) is expected to have none (the run did not finish in 15 minutes; the book quotes it)
import time
from langpos import product_chains,fast,dvals,comp_matrix,hall_ok
for ms,want in [((6,3),True),((5,4),False)]:
    t=time.time(); E,D=product_chains(*ms); w=fast(list(range(len(E))),dvals(D),comp_matrix(D))
    assert (w is not None)==want,ms
    if ms==(5,4): assert hall_ok(D)
    print(ms,'found' if w else 'none',round(time.time()-t),'s',flush=True)

import json,copy
from fixes import *
def load(): return [json.loads(x) for f in('part1.jsonl','part2.jsonl') for x in open(f)]
def apply(L):
    L=copy.deepcopy(L); bad=[]
    for k,i,R,why in FIX:
        for f,a,b in R:
            if a not in L[i][f]: bad.append((i,f,a)); continue
            L[i][f]=L[i][f].replace(a,b)
    for q in L:
        for a,b in NAMES:
            if q['who_fa']==a:q['who_fa']=b
        for f in('en','who_en','source','ctx_en','life_en'):
            for a,b in GLOBAL:q[f]=q[f].replace(a,b)
        q['source']=q['source'].replace('(London 1941)','(Cambridge 1940)')
    return L,bad
if __name__=='__main__':
    L=load();N,b=apply(L);print(b);print(len(L),len(FIX));print({n for n in{q['who_fa'] for q in L}&{a for a,_ in NAMES}},[q['source'] for q in L if 'Gordon' in q['source']][:3])

"""Bounded finite-state local return versus basin membership."""
from itertools import product
from collections import Counter
import json
def outcome(f,x):
    seen=set();t=0
    while x not in seen:
        if x in (0,5):return x,t
        seen.add(x);x=f[x];t+=1
    return 'cycle',None
def census():
    h=Counter();examples={};n=0;other=0
    for mid in product(range(6),repeat=3):
        f=(0,0,*mid,5)
        s=[outcome(f,x) for x in range(6)]
        if any(x[0]=='cycle' for x in s):other+=1;continue
        n+=1;k=sum(x[0]==0 for x in s);h[k]+=1
        examples.setdefault(k,dict(map=f,outcomes=s))
    return dict(maps=216,two_fixed_attractors=n,excluded_other_cycles=other,basin_histogram=dict(h),smallest=examples[min(h)],largest=examples[max(h)])
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

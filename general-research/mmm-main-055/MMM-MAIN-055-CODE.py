"""Artificial role-lens witness comparison; no literary excerpts or annotations."""
from itertools import product
from collections import Counter
import json
def bounds(a,b):
    known=sum(x!=y for x,y in zip(a,b) if x!=2 and y!=2)
    unresolved=sum(x==2 or y==2 for x,y in zip(a,b))
    return known,known+unresolved
def run():
    p=list(product(range(3),repeat=3))
    h=Counter(); ambiguity=0; na_false_zero=0
    for a,b in product(p,repeat=2):
        lo,hi=bounds(a,b);h[lo,hi]+=1
        ambiguity+=lo==0<hi
        na_false_zero+=tuple(0 if i==2 else i for i in a)==tuple(0 if i==2 else i for i in b) and hi>0
    return dict(fixtures=len(p)**2,zero_disagreement_unresolved=ambiguity,unknown_as_absent_false_certainty=na_false_zero,bounds_histogram={f'{l}:{h}':v for (l,h),v in sorted(h.items())})
if __name__=='__main__':print(json.dumps(run(),indent=2))

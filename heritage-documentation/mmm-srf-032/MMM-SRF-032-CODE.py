"""Toy evidence-placement model, not historical inference."""
from itertools import combinations,product
import json
def gap(known):
    return max(b-a-1 for a,b in zip(known,known[1:]))
rows=[]
for m in range(7):
    best=None;worst=None
    for extra in combinations(range(1,7),m):
        known=(0,*extra,7);g=gap(known)
        free=set(range(8))-set(known);completions=0;continuous=0;max_absence=0
        for vals in product((0,1),repeat=len(free)):
            a=[1]*8
            for i,v in zip(sorted(free),vals):a[i]=v
            completions+=1;continuous+=all(a)
            cur=longest=0
            for v in a:cur=(cur+1) if not v else 0;longest=max(cur,longest)
            max_absence=max(max_absence,longest)
        assert max_absence==g
        row={'m':m,'known':known,'largest_unobserved_run':g,'completions':completions,'discontinuous_completions':completions-continuous}
        if best is None or g<best['largest_unobserved_run']:best=row
        if worst is None or g>worst['largest_unobserved_run']:worst=row
    rows.append({'m':m,'best':best,'worst':worst})
print(json.dumps(rows,indent=2))

"""Nominal modular count versus distinct rectangle sizes in 8-cell decorative masks."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
import json
rects=[]
for a,b in combinations(range(5),2):
 for c,d in combinations(range(5),2):
  rects.append((sum(1<<(4*y+x) for x in range(a,b) for y in range(c,d)),tuple(sorted((b-a,d-c)))))
adj=[sum(1<<j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1) for i in range(16)]
def connected(m):
 seen=m&-m
 while True:
  n=seen
  for i in range(16):
   if seen>>i&1:n|=adj[i]&m
  if n==seen:return seen==m
  seen=n
def partition(m):
 legal=[(r,k) for r,k in rects if r&m==r]
 @lru_cache(None)
 def solve(left):
  if not left:return {(0,frozenset())}
  anchor=left&-left; out=set()
  for r,k in legal:
   if r&anchor and r&left==r:
    out.update((n+1,s|{k}) for n,s in solve(left^r))
  return out
 return solve(m)
hist=Counter();witness=None
for cells in combinations(range(16),8):
 m=sum(1<<i for i in cells)
 if not connected(m):continue
 p=partition(m);minimum=min(n for n,s in p);one=min(n for n,s in p if len(s)==1)
 hist[minimum,one]+=1
 if one>minimum and (witness is None or one-minimum>witness['one_type_parts']-witness['min_parts']):
  pts=sorted({(n,len(s)) for n,s in p})
  witness={'cells':cells,'min_parts':minimum,'one_type_parts':one,'pareto':[(a,b) for a,b in pts if not any(c<=a and d<=b and (a,b)!=(c,d) for c,d in pts)]}
print(json.dumps({'total_masks':12870,'connected_masks':sum(hist.values()),'histogram':{f'{a},{b}':v for (a,b),v in sorted(hist.items())},'penalty_masks':sum(v for (a,b),v in hist.items() if b>a),'max_extra_parts':max(b-a for a,b in hist),'witness':witness},indent=2))

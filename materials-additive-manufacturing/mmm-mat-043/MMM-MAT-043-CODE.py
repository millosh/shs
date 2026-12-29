"""Exact nonoverlapping rectangular modular decomposition vs overlapping cover."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
import json
R=[sum(1<<(4*y+x) for y in range(y1,y2) for x in range(x1,x2)) for y1,y2 in combinations(range(5),2) for x1,x2 in combinations(range(5),2)]
adj=[sum(1<<(4*v+u) for v in range(4) for u in range(4) if abs(u-i%4)+abs(v-i//4)==1) for i in range(16)]
def connected(mask):
 seen=mask&-mask
 while True:
  k=seen| (mask & sum_or(adj[i] for i in range(16) if seen>>i&1))
  if k==seen:return k==mask
  seen=k
def sum_or(items):
 a=0
 for m in items:a|=m
 return a
def optimum(mask,overlap):
 legal=[r for r in R if r&mask==r]
 @lru_cache(None)
 def solve(left):
  if not left:return 0
  anchor=left&-left
  return 1+min(solve(left&~r) for r in legal if r&anchor and (overlap or r&left==r))
 return solve(mask)
hist=Counter(); witness=None
for x in combinations(range(16),6):
 mask=sum(1<<i for i in x)
 if not connected(mask):continue
 c,p=optimum(mask,True),optimum(mask,False)
 hist[c,p]+=1
 if p>c and witness is None:witness={'cells':list(x),'cover':c,'partition':p}
print(json.dumps({'total_masks':8008,'connected_masks':sum(hist.values()),'histogram':{f'{c},{p}':n for (c,p),n in sorted(hist.items())},'gap_masks':sum(n for (c,p),n in hist.items() if c<p),'witness':witness},indent=2))

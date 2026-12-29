"""Independent set-partition census on indexed occupied cells."""
from itertools import combinations
from collections import Counter
import json
def parts(i,blocks):
 if i==8:
  yield tuple(blocks);return
 for j in range(len(blocks)):
  copy=blocks[:];copy[j]|=1<<i;yield from parts(i+1,copy)
 yield from parts(i+1,blocks+[1<<i])
P=list(parts(0,[]));assert len(P)==4140
r=json.load(open('MMM-MAT-044-RESULTS.json')); hist=Counter()
for cells in combinations([(x,y) for y in range(4) for x in range(4)],8):
 seen={cells[0]}
 for _ in range(7):seen|={p for p in cells if any(abs(p[0]-q[0])+abs(p[1]-q[1])==1 for q in seen)}
 if len(seen)!=8:continue
 sizes={}
 for bm in range(1,256):
  pts=[cells[i] for i in range(8) if bm>>i&1]; a=max(x for x,y in pts)-min(x for x,y in pts)+1;b=max(y for x,y in pts)-min(y for x,y in pts)+1
  if a*b==len(pts):sizes[bm]=tuple(sorted((a,b)))
 feasible=[(len(z),len({sizes[x] for x in z})) for z in P if all(x in sizes for x in z)]
 a=min(n for n,k in feasible);b=min(n for n,k in feasible if k==1);hist[f'{a},{b}']+=1
assert dict(hist)==r['histogram'] and sum(hist.values())==r['connected_masks']
assert sum(v for k,v in hist.items() if k.split(',')[0]!=k.split(',')[1])==r['penalty_masks']
print('PASS: independent Bell(8) set partitions and rectangle bounding-box test')

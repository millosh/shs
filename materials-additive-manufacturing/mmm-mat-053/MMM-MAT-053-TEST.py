from itertools import combinations,product
from collections import defaultdict,Counter
import json
d=json.load(open('MMM-MAT-053-RESULTS.json'));g=defaultdict(Counter)
for x in combinations(list(product(range(2),range(2),range(3))),6):
 edges=[(a,b) for a,b in combinations(x,2) if sum(abs(u-v) for u,v in zip(a,b))==1];seen={x[0]}
 for _ in x:
  for a,b in edges:
   if a in seen or b in seen:seen.update([a,b])
 if len(seen)!=6 or any(min(a[k] for a in x)!=0 or max(a[k] for a in x)!=m for k,m in enumerate((1,1,2))):continue
 area=36-2*len(edges);M=min(sum(a[k]==b for a in x) for k,m in enumerate((1,1,2)) for b in (0,m));g[area][M]+=1
assert {str(k):{str(a):b for a,b in v.items()} for k,v in g.items()}==d['contact_counts_by_exposed_faces']
assert sum(map(lambda v:sum(v.values()),g.values()))==d['eligible_masks'] and sum(len(v)>1 for v in g.values())==d['mixed_min_contact_classes']
print('PASS pair adjacency and face incidence oracle.')

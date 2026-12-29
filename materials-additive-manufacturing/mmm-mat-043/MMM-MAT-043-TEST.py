import json
from collections import Counter
from itertools import combinations
r=json.load(open('MMM-MAT-043-RESULTS.json')); hist=Counter()
# independent connectedness by iterative Manhattan-distance closure; independent
# optimum via exhaustive subset combinations in increasing cardinality (no DP).
rects=[frozenset((x,y) for x in range(a,b) for y in range(c,d)) for a,b in combinations(range(5),2) for c,d in combinations(range(5),2)]
for cells in combinations([(x,y) for x in range(4) for y in range(4)],6):
 S=frozenset(cells);seen={cells[0]}
 for _ in range(5):seen|={p for p in S if any(abs(p[0]-q[0])+abs(p[1]-q[1])==1 for q in seen)}
 if seen!=S:continue
 legal=[x for x in rects if x<=S]; cover=partition=None
 for k in range(1,7):
  for A in combinations(legal,k):
   if set.union(set(),*A)!=S:continue
   if cover is None:cover=k
   if sum(map(len,A))==6:partition=k;break
  if partition is not None:break
 hist[f'{cover},{partition}']+=1
assert dict(hist)==r['histogram'] and sum(hist.values())==r['connected_masks']
assert sum(n for cp,n in hist.items() if cp.split(',')[0]!=cp.split(',')[1])==r['gap_masks']
print('PASS: independent exhaustive rectangle subsets and Manhattan closure census')

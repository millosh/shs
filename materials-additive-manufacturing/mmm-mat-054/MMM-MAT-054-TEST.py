from itertools import combinations
from collections import defaultdict,Counter
import json
from pathlib import Path
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text());h=defaultdict(Counter)
for a in combinations(range(16),6):
 s=set(a);groups=[{i} for i in a]
 pairs=[(i,j) for i,j in combinations(a,2) if abs(i//4-j//4)+abs(i%4-j%4)==1]
 for i,j in pairs:
  x=next(g for g in groups if i in g);y=next(g for g in groups if j in g)
  if x is not y:groups.remove(x);groups.remove(y);groups.append(x|y)
 if len(groups)!=1:continue
 p=24-2*len(pairs);runs=6-sum(i//4==j//4 for i,j in pairs);h[str(p)][str(runs)]+=1
assert {k:dict(v) for k,v in h.items()}==r['perimeter_row_run_histogram']
print('PASS: merge components, shared-edge perimeter and horizontal adjacency oracle.')

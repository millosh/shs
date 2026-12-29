from itertools import product
from collections import defaultdict,Counter
import json
g=defaultdict(list); N=8
# Fixed anonymous panel, three observation times; transitions counted between times.
# At each transition u=0->1,v=1->0; total count updated.
for start in range(N+1):
 for u,v in product(range(N+1),repeat=2):
  if u>N-start or v>start:continue
  mid=start+u-v
  for w,z in product(range(N+1),repeat=2):
   if w>N-mid or z>mid:continue
   end=mid+w-z
   g[start,mid,end].append((u,v,w,z,u+v+w+z))
amb={k:v for k,v in g.items() if len({r[-1] for r in v})>1}
w=g[4,4,4]
print(json.dumps({'N':N,'histories':sum(map(len,g.values())),'count_trajectories':len(g),'turnover_ambiguous':len(amb),'witness_trajectory':[4,4,4],'witness_turnover_histogram':dict(sorted(Counter(x[-1] for x in w).items())),'examples':[min(w,key=lambda x:x[-1]),max(w,key=lambda x:x[-1])]},indent=2))

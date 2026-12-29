from itertools import product,permutations
from collections import defaultdict
import json
def census():
 g=defaultdict(set)
 for rank in permutations(range(3)):
  for m in product(range(1,8),repeat=3):
   y=tuple(next(x for x in rank if b>>x&1) for b in m)
   g[y].add(m)
 k=max(sorted(g),key=lambda k:len(g[k]))
 return dict(models=6*7**3,traces=len(g),ambiguous=sum(len(v)>1 for v in g.values()),max_compatible=len(g[k]),witness=dict(trace=k,menus=sorted(g[k])[:2]),constant_trace_menus=len(g[(0,0,0)]))
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

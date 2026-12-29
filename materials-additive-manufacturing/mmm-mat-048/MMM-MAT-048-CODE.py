from itertools import product,combinations
from collections import defaultdict
import json
V=list(product(range(4),repeat=3))
def boundary(v):return any(i in (0,3) for i in v)
def near(a,b):return sum(abs(x-y) for x,y in zip(a,b))==1
def exposed(s):
 reached={v for v in s if boundary(v)};remaining=set(s)-reached
 while True:
  nxt={v for v in remaining if any(near(v,w) for w in reached)}
  if not nxt:return len(reached)
  reached|=nxt;remaining-=nxt
def run():
 groups=defaultdict(dict)
 for s in combinations(V,3):
  k=sum(map(boundary,s));groups[k].setdefault(exposed(s),s)
 witness=max(groups,key=lambda k:max(groups[k])-min(groups[k]));d=groups[witness]
 return {'sets':41664,'groups':{k:sorted(v) for k,v in groups.items()},'ambiguous_groups':sum(len(v)>1 for v in groups.values()),'witness_boundary_count':witness,'witness_low':d[min(d)],'witness_high':d[max(d)],'max_connected_void_count_gap':max(d)-min(d)}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

from itertools import product
from collections import defaultdict
import json
T=(0,3,6)
def bounds(obs,L=1):
 lo=[max(0,max(y-L*abs(t-u) for u,y in zip(T,obs))) for t in range(7)]
 hi=[min(3,min(y+L*abs(t-u) for u,y in zip(T,obs))) for t in range(7)]
 return sum(lo),sum(hi)
def census():
 g=defaultdict(list)
 for a in product(range(4),repeat=7):
  if max(abs(x-y) for x,y in zip(a,a[1:]))<=1:g[tuple(a[t] for t in T)].append(sum(a))
 assert all(bounds(k)==(min(v),max(v)) for k,v in g.items())
 k,v=max(g.items(),key=lambda kv:max(kv[1])-min(kv[1]))
 return dict(histories=sum(map(len,g.values())),observations=len(g),ambiguous=sum(min(v)!=max(v) for v in g.values()),max_gap=max(v)-min(v),witness=dict(observed=k,total_bounds=bounds(k)))
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

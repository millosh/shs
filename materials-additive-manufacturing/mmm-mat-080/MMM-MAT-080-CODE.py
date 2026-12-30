"""Finite grid edge-bridge audit, no physical print model."""
from itertools import combinations,product
from collections import defaultdict
import json
P=list(product(range(4),repeat=2))
def adj(x):return [(x[0]+dx,x[1]+dy) for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]]
def connected(m,cut=None):
 if not m:return True
 seen={min(m)};todo=list(seen)
 for x in todo:
  for y in adj(x):
   if y in m and y not in seen and frozenset((x,y))!=cut:seen.add(y);todo.append(y)
 return seen==m
def audit(n):
 groups=defaultdict(dict);N=0
 for p in combinations(P,n):
  m=set(p)
  if not connected(m):continue
  N+=1
  edges=[frozenset((x,y)) for x in m for y in adj(x) if y in m and x<y]
  a=sum(not connected(m-{x}) for x in m)
  key=(4*n-2*len(edges),*sorted(max(x[k] for x in m)-min(x[k] for x in m)+1 for k in (0,1)),a)
  b=sum(not connected(m,e) for e in edges)
  groups[key].setdefault(b,p)
 v=[(max(g)-min(g),k,g) for k,g in groups.items() if len(g)>1]
 gap,k,g=max(v,key=lambda a:a[0]) if v else (0,None,{})
 return dict(cells=n,connected=N,groups=len(groups),ambiguous=len(v),gap=gap,descriptor=k,min_bridges=min(g) if g else None,max_bridges=max(g) if g else None,min_witness=g[min(g)] if g else None,max_witness=g[max(g)] if g else None)
if __name__=='__main__':print(json.dumps([audit(n) for n in range(7,11)],indent=2))

from itertools import combinations,product
from collections import defaultdict
import json
P=list(product(range(4),repeat=2))
def adj(x):return [(x[0]+dx,x[1]+dy) for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]]
def connected(m):
 seen={min(m)};todo=list(seen)
 for x in todo:
  for y in adj(x):
   if y in m and y not in seen:seen.add(y);todo.append(y)
 return seen==m
square=[{(i,j),(i+1,j),(i,j+1),(i+1,j+1)} for i,j in product(range(3),repeat=2)]
res=[]
for n in range(7,11):
 groups=defaultdict(dict);N=0
 for p in combinations(P,n):
  m=set(p)
  if not connected(m):continue
  N+=1;ss=[a for a in square if a<=m]
  key=(sum(y not in m for x in m for y in adj(x)),*sorted(max(x[k] for x in m)-min(x[k] for x in m)+1 for k in (0,1)),len(ss))
  worst=max(sum(x in a for a in ss) for x in m)
  groups[key].setdefault(worst,p)
 v=[(max(g)-min(g),k,g) for k,g in groups.items() if len(g)>1]
 gap,k,g=max(v,key=lambda a:a[0]) if v else (0,None,{})
 res.append(dict(cells=n,connected=N,groups=len(groups),ambiguous=len(v),gap=gap,descriptor=k,min_loss=min(g) if g else None,max_loss=max(g) if g else None,min_witness=g[min(g)] if g else None,max_witness=g[max(g)] if g else None))
print(json.dumps(res,indent=2))

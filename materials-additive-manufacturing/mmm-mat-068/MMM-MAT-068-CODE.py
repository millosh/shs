from itertools import combinations
from collections import defaultdict,Counter
import json
V=tuple((i,j) for i in range(4) for j in range(4))
def adjacent(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def conn(s):
 seen={min(s)}
 while True:
  n=seen|{a for a in s if any(adjacent(a,b) for b in seen)}
  if n==seen:return len(n)==len(s)
  seen=n
def convex(s):
 for axis in (0,1):
  for j in range(4):
   v=[a[1-axis] for a in s if a[axis]==j]
   if v and max(v)-min(v)+1!=len(v):return False
 return True
def cases():
 for t in combinations(V,6):
  s=set(t)
  if not conn(s):continue
  k=(4*6-2*sum(adjacent(a,b) for a,b in combinations(t,2)),max(a[0] for a in s)-min(a[0] for a in s)+1,max(a[1] for a in s)-min(a[1] for a in s)+1)
  for n in range(6,0,-1):
   if any(conn(u) and convex(u) for u in combinations(t,n)):break
  yield k,6-n,t
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 return dict(cases=sum(sum(v.values()) for v in g.values()),groups=len(g),ambiguous=sum(len(v)>1 for v in g.values()),distributions=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items())],witnesses=[(k,[(v,w[k,v]) for v in sorted(g[k])]) for k in sorted(g) if len(g[k])>1])
if __name__=='__main__':print(json.dumps(run(),indent=2))

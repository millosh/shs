from itertools import combinations
from collections import defaultdict,Counter
import json
V=tuple((x,y) for x in range(4) for y in range(4))
def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def cases():
 for s in combinations(V,8):
  u=set(s);c=0
  while u:
   stack=[u.pop()];c+=1
   while stack:
    a=stack.pop();n={b for b in u if adj(a,b)};u-=n;stack.extend(n)
  p=32-2*sum(adj(a,b) for a,b in combinations(s,2))
  b=sum({(x,y),(x+1,y),(x,y+1),(x+1,y+1)}<=set(s) for x in range(3) for y in range(3))
  yield (p,c),b,s
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 k=max(sorted(g),key=lambda k:max(g[k])-min(g[k]))
 return {'cases':sum(sum(v.values()) for v in g.values()),'groups':len(g),'ambiguous':sum(len(v)>1 for v in g.values()),'max_spread':max(g[k])-min(g[k]),'witness':{'key':k,'distribution':dict(sorted(g[k].items())),'examples':[(v,w[k,v]) for v in sorted(g[k])]}}
if __name__=='__main__':print(json.dumps(run(),indent=2))

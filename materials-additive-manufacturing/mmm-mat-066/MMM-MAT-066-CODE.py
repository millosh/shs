from itertools import combinations
from collections import Counter,defaultdict
import json
V=tuple((x,y) for x in range(4) for y in range(4))
def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
SLOTS=[frozenset((x+i,y) for i in range(3)) for x in range(2) for y in range(4)]+[frozenset((x,y+i) for i in range(3)) for x in range(4) for y in range(2)]
def cases():
 for s in combinations(V,6):
  seen={s[0]}
  while True:
   z=seen|{b for b in s if any(adj(a,b) for a in seen)}
   if z==seen:break
   seen=z
  if len(seen)!=6:continue
  p=24-2*sum(adj(a,b) for a,b in combinations(s,2))
  spans=tuple(sorted(max(z[i] for z in s)-min(z[i] for z in s)+1 for i in range(2)))
  slots=[x for x in SLOTS if x<=set(s)]
  n=2 if any(not a&b for a,b in combinations(slots,2)) else int(bool(slots))
  yield (p,spans),n,s
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 k=max(sorted(g),key=lambda k:max(g[k])-min(g[k]))
 return {'cases':sum(sum(v.values()) for v in g.values()),'groups':len(g),'ambiguous':sum(len(v)>1 for v in g.values()),'max_spread':max(g[k])-min(g[k]),'witness':{'key':k,'distribution':dict(sorted(g[k].items())),'examples':[(v,w[k,v]) for v in sorted(g[k])]}}
if __name__=='__main__':print(json.dumps(run(),indent=2))

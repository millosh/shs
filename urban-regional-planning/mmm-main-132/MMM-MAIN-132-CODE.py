from itertools import combinations
from collections import defaultdict,Counter
import json
V=tuple((x,y) for x in range(4) for y in range(4))
def dist(a,b): return abs(a[0]-b[0])+abs(a[1]-b[1])
def cases():
 for s in combinations(V,6):
  r=set(V)-set(s)
  d=[min(dist(a,b) for b in s) for a in r]
  yield (sum(dist(a,b)==1 for a in r for b in s),sum(x<=1 for x in d)),sum(x<=2 for x in d),s
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 k=max(sorted(g),key=lambda k:max(g[k])-min(g[k]))
 return {'cases':sum(sum(v.values()) for v in g.values()),'groups':len(g),'ambiguous':sum(len(v)>1 for v in g.values()),'max_spread':max(g[k])-min(g[k]),'witness':{'key':k,'distribution':dict(sorted(g[k].items())),'examples':[(v,w[k,v]) for v in sorted(g[k])]}}
if __name__=='__main__':print(json.dumps(run(),indent=2))

from itertools import combinations
from collections import defaultdict,Counter
import json
E=list(combinations(range(5),2))
def cases():
 for em in range(1<<len(E)):
  edges=[e for i,e in enumerate(E) if em>>i&1]
  for pm in range(1,32):
   s={i for i in range(5) if pm>>i&1}
   es=[(a,b) for a,b in edges if a in s and b in s]
   n=len(s);u=set(s);c=0
   while u:
    q=[u.pop()];c+=1
    while q:
     a=q.pop()
     ns={v for e in es if a in e for v in e if v in u};u-=ns;q.extend(ns)
   roots=n-len({b for a,b in es})
   yield (n,len(es),c),roots,(em,pm)
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 k=max(sorted(g),key=lambda k:max(g[k])-min(g[k]))
 return {'cases':sum(sum(v.values()) for v in g.values()),'groups':len(g),'ambiguous':sum(len(v)>1 for v in g.values()),'max_spread':max(g[k])-min(g[k]),'witness':{'key':k,'distribution':dict(sorted(g[k].items())),'examples':[(v,w[k,v]) for v in sorted(g[k])]},'edge_order':E}
if __name__=='__main__':print(json.dumps(run(),indent=2))

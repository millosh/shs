from itertools import product,combinations
from collections import defaultdict,Counter
import json
B=list(product(range(2),range(2),range(3)))
def nb(p):return [tuple(x+(s if i==k else 0) for i,x in enumerate(p)) for k in range(3) for s in (-1,1)]
def run():
 g=defaultdict(Counter);n=0
 for xs in combinations(B,6):
  S=set(xs);reached={xs[0]}
  while True:
   nxt=reached|{q for p in reached for q in nb(p) if q in S}
   if nxt==reached:break
   reached=nxt
  if reached!=S:continue
  if tuple(len({p[k] for p in S}) for k in range(3))!=(2,2,3):continue
  area=sum(q not in S for p in S for q in nb(p))
  contacts=[sum(p[k]==b for p in S) for k in range(3) for b in (min(p[k] for p in S),max(p[k] for p in S))]
  g[area][min(contacts)]+=1;n+=1
 return {'eligible_masks':n,'exposed_face_classes':len(g),'mixed_min_contact_classes':sum(len(v)>1 for v in g.values()),'contact_counts_by_exposed_faces':{str(k):dict(sorted(v.items())) for k,v in sorted(g.items())}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

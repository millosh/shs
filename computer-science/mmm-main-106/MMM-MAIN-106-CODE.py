from itertools import product
from collections import Counter
import json
parents=((0,1),(2,0),(2,1),(3,4))
def op(k,a,b):return (a&b,a|b,a^b)[k]
def full(f,x):
 v=list(x)
 for k,(a,b) in zip(f,parents):v.append(op(k,v[a],v[b]))
 return v
def run():
 h=Counter()
 for f in product(range(3),repeat=4):
  for x in product(range(2),repeat=2):
   old=full(f,x)
   for flip in range(2):
    v=old.copy();v[flip]^=1;visited=0
    for i,(k,(a,b)) in enumerate(zip(f,parents),2):
     if v[a]!=old[a] or v[b]!=old[b]:
      visited+=1;v[i]=op(k,v[a],v[b])
    assert v==full(f,v[:2])
    h[visited]+=1
 return {'fixtures':sum(h.values()),'static_reachable_gates':4,'value_sensitive_visits':dict(sorted(h.items())),'total_gate_evaluations':sum(k*n for k,n in h.items())}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

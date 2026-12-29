from itertools import permutations
from collections import Counter
import json
def census():
 h=Counter();w={}
 for b in permutations(range(5)):
  k=(sum(a<x for a,x in enumerate(b)),sum(abs(a-x)<=1 for a,x in enumerate(b)))
  h[k]+=1;w.setdefault(k,b)
 return dict(couplings=sum(h.values()),joint_classes=len(h),order_histogram=dict(Counter({k:sum(n for (a,c),n in h.items() if a==k) for k in range(5)})),near_histogram={k:sum(n for (a,c),n in h.items() if c==k) for k in range(6)},order_min=min(a for a,c in h),order_max=max(a for a,c in h),near_min=min(c for a,c in h),near_max=max(c for a,c in h),witnesses={str(k):v for k,v in w.items() if k in [(0,5),(4,4),(2,0)]})
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

"""Benign abstract decorative tile ray-clearance fixture; not physical fabrication."""
from itertools import product
from collections import Counter
import json
def calculate():
 hist=Counter();by_near={i:set() for i in range(5)}
 for bits in product(range(2),repeat=12):
    rays=[bits[3*i:3*i+3] for i in range(4)]
    n=sum(x[0] for x in rays);b=min(sum(x) for x in rays)
    hist[(n,b)]+=1;by_near[n].add(b)
 return dict(fixtures=4096,min_blocker_hist={str(k):sum(v for (n,b),v in hist.items() if b==k) for k in range(4)},near_occupancy_ranges={str(k):sorted(v) for k,v in by_near.items()},histogram={f'{a},{b}':v for (a,b),v in sorted(hist.items())})
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))

"""Ideal nonplanar unit patch, two triangular interpolants."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
def solve():
 hist=Counter();w={}
 for a,b,c,d in product(range(4),repeat=4):
  vx=F(a+b+c,6)+F(a+c+d,6);vy=F(a+b+d,6)+F(b+c+d,6)
  delta=vx-vy;hist[delta]+=1;w.setdefault(str(delta),{'corners':[a,b,c,d],'ac_volume':str(vx),'bd_volume':str(vy)})
 return {'corner_assignments':sum(hist.values()),'unequal':sum(v for k,v in hist.items() if k),'difference_histogram':{str(k):v for k,v in sorted(hist.items())},'max_abs_difference':str(max(map(abs,hist))),'witnesses':w}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

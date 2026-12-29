import runpy
from fractions import Fraction as F
from itertools import product
s=runpy.run_path('MMM-MAIN-095-CODE.py')['solve']()
for k,r in s.items():
 a=F(k); ranges=[]
 for u in product((0,1),repeat=8):
  if sum(u)!=4:continue
  xs=[(1-a)*sum(a**j*u[(t-j)%8] for j in range(8))/(1-a**8) for t in range(8)]
  assert sum(xs)==4
  ranges.append(max(xs)-min(xs))
 assert len(ranges)==70 and min(ranges)==F(r['min_range']) and max(ranges)==F(r['max_range']) and len(set(ranges))==r['distinct_ranges']
print('PASS independent cyclic convolution, periodic mean conservation and all extrema')

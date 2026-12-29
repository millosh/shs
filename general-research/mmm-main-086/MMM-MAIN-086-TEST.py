from collections import defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from itertools import product
import json
r=json.load(open('MMM-MAIN-086-RESULTS.json')); groups=defaultdict(set); n=0
for depth in range(2,11):
 for h,a,b in product(range(1,6),repeat=3):
  k=depth-h
  if not 1<=k<=5 or not a<b:continue
  n+=1
  # equivalent rational time from a common denominator
  groups[depth,F(h*b+k*a,a*b)].add(h*a+k*b)
assert (n,len(groups),sum(len(s)>1 for s in groups.values()))==(r['profiles'],r['groups'],r['ambiguous_groups'])
with localcontext() as c:
 c.prec=50;p=D('0.000001')
 for a,b,h,k,s in r['example']['profiles']:
  x=sum(D(d)*p*v/(1-(p*v)**2).sqrt() for d,v in [(h,a),(k,b)])
  t=sum(D(d)/v/(1-(p*v)**2).sqrt() for d,v in [(h,a),(k,b)])
  t0=D(h)/a+D(k)/b
  assert abs(2*(t-t0)/x**2-1/D(s))<D('1e-10')
print('PASS: independent depth-first census and high precision ray curvature limit')

"""Independent difference identity and sum convolution; integrates center-fan interpolants."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
import json
j=json.load(open('MMM-MAT-039-RESULTS.json'))
s=Counter(a+c for a,c in product(range(4),repeat=2));h=Counter()
for u,m in s.items():
 for v,n in s.items():h[str(F(u-v,6))]+=m*n
assert h==j['difference_histogram'] and j['corner_assignments']==256 and j['unequal']==256-h['0']
for k,w in j['witnesses'].items():
 a,b,c,d=w['corners']
 # Split square into four equal-area triangles at center; along diagonal center is mean of endpoints.
 base=F(a+b+c+d,6)
 x=base+F(a+c,6);y=base+F(b+d,6)
 assert (x,y,x-y)==(F(w['ac_volume']),F(w['bd_volume']),F(k))
assert j['max_abs_difference']=='1'
print('PASS: independent pair-sum convolution; center-fan integration; extremal bound')

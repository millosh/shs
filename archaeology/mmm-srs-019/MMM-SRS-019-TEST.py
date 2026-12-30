from fractions import Fraction as F
from itertools import product
import json
r=json.load(open('MMM-SRS-019-RESULTS.json'))
for e in (1,2,4,8):
 p=F(e,e+1);tail=sum(p**sum(s)*(1-p)**(5-sum(s)) for s in product((0,1),repeat=5) if sum(s)>=4)
 assert r['exposure_scenarios'][str(e)]=={'rate_ratio':str(F(4,e)),'conditional_tail_if_equal_rates':str(tail)}
s=(0,1,1,1,1)
assert {str(F(sum(s)-x,4)) for x in s}==set(r['leave_one_out_late_fraction'])
assert F(4,4)==1 and F(4,8)<1
print('PASS enumeration of 32 conditional Bernoulli outcomes and deletion arithmetic')

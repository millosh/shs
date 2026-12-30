import json,subprocess,sys
from fractions import Fraction as F
d=json.loads(subprocess.check_output([sys.executable,'MMM-SRL-026-CODE.py']))
assert d['tagged']==4750 and d['total_three_pos']==26277
for t,k in d['minimal_included_adjective_pass_for_threshold'].items():
 x=F(t);a=3656
 # ceil of x*a/(1-x) via integer arithmetic
 r=x*a/(1-x);assert k==-(-r.numerator//r.denominator)
 assert F(k,a+k)>=x>F(k-1,a+k-1)
assert F(d['pass_tagged_share'])==F(1094,4750)
assert F(d['pass_three_pos_share'])==F(1094,26277)
print('PASS cross-products and independent threshold ceiling formula')

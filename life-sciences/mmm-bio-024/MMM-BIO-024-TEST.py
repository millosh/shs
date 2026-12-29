from itertools import product
import json
r=json.load(open('MMM-BIO-024-RESULTS.json'))
def closed(B):
 n=groups=amb=sign=0
 for u,v in product(range(-6,7),repeat=2):
  lo=max(-B,u-3,v-3);hi=min(B,u+3,v+3)
  if hi<lo:continue
  n+=hi-lo+1;groups+=1;amb+=hi>lo;sign+=u-hi<0<u-lo
 return {'parameter_triples':n,'prediction_groups':groups,'age_ambiguous':amb,'opposite_age_signs':sign}
assert closed(3)==r['unrestricted_integer_grid'] and closed(1)==r['restricted_period_grid']
for key,B in [('unrestricted',3),('restricted',1)]:
 lo=max(-B,-2);hi=min(B,4)
 assert {tuple(x) for x in r['witness'][key]}=={(1-p,p,1-p) for p in range(lo,hi+1)}
print('PASS: independent combined-slope interval counts and witness null-space')

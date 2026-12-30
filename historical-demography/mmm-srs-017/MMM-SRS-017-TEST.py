import json,sys,subprocess
from fractions import Fraction as F
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRS-017-CODE.py']))
assert r['settlement_count_change']==349
for P in [54454,54544]:
 x=r['interpretations_of_2022_total'][str(P)]
 assert P*968<45758*1317
 assert F(x['mean_change'])<0 and F(x['count_component'])>0 and F(x['mean_component'])<0
 # Independent average of two ordering decompositions (change count first or mean first).
 a,b=F(45758,968),F(P,1317)
 assert F(x['count_component'])==(349*a+349*b)/2
 assert F(x['mean_component'])==(968*(b-a)+1317*(b-a))/2
 assert F(x['component_sum'])==P-45758
print('PASS: independent cross-products and two orderings of exact product decomposition; both source readings.')

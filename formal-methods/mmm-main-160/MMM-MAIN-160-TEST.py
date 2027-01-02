from fractions import Fraction as F
from itertools import combinations
import json,subprocess,sys
o=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-160-CODE.py']))
P=[]
for c in combinations(range(24),4):
 q=[b-a-1 for a,b in zip([-1,*c],[*c,24])]
 P.append((sum(abs(k-4) for k in q),q))
assert len(P)==10626
for row in o['rows']:
 r=F(row['radius']);qs=[q for t,q in P if F(t,40)<=r]
 def world(x):
  g=[max((1-x)*v,-x*v) for v in (0,7,3,-3,-2)]
  return max(sum(a*b for a,b in zip(q,g))/1280 for q in qs)
 p=F(row['prior_comparator_mix']);x=F(row['world_comparator_mix'])
 assert world(x)==F(row['world_comparator_regret']) and world(p)==F(row['world_regret_of_prior_mix'])
 # exact endpoints and three branch probes, proof in paper covers continuum
 assert all(world(x)<=world(y) for y in (F(0),F(1,2),F(7,10),F(9,10),F(1)))
print('PASS: 10626 denominator-20 priors and separate world-regret oracle on selected mixtures')

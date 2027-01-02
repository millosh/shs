from fractions import Fraction as F
from itertools import combinations
import json,subprocess,sys
o=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-158-CODE.py']))
# All 5-part prior integer compositions of denominator 20, explicit probabilities.
pri=[]
for cuts in combinations(range(24),4):
 a=[-1]+list(cuts)+[24];p=[a[i+1]-a[i]-1 for i in range(5)]
 assert sum(p)==20
 tv=sum(abs(x-4) for x in p)
 gain=F(sum(x*y for x,y in zip(p,[0,7,3,-3,-2])),1280)
 pri.append((tv,gain))
for r in o['rows']:
 eps=F(r['radius']); gs=[g for t,g in pri if F(t,40)<=eps]
 lo,hi=min(gs),max(gs);assert (lo,hi)==(F(r['min_gain']),F(r['max_gain']))
 x=F(r['adaptive_probability'])
 R=lambda y:max(max(-g*y,g*(1-y)) for g in (lo,hi))
 assert R(x)==F(r['mixed_regret'])<=min(R(0),R(1))
 assert all(R(F(j,100))>=R(x) for j in range(101))
print('PASS: 10626 exact simplex lattice points; endpoints attain analytic bounds and 101 mixture comparisons per radius')

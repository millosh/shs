"""Periodic one-box response; dimensionless constructed forcing, no planetary observations."""
from fractions import Fraction as F
from itertools import combinations
import json
def solve():
 out={}
 for a in (F(1,2),F(3,4),F(7,8)):
  amps=[]
  for inds in combinations(range(8),4):
   u=[int(i in inds) for i in range(8)]
   x=sum((1-a)*a**(7-i)*v for i,v in enumerate(u))/(1-a**8)
   xs=[]
   for v in u:x=a*x+(1-a)*v;xs.append(x)
   amps.append((max(xs)-min(xs),u))
  lo=min(amps);hi=max(amps)
  out[str(a)]={'sequences':len(amps),'min_range':str(lo[0]),'min_example':lo[1],'max_range':str(hi[0]),'max_example':hi[1],'distinct_ranges':len({x for x,_ in amps})}
 return out
if __name__=='__main__':print(json.dumps(solve(),indent=2))

from itertools import combinations
from fractions import Fraction as F
def solve():
 rows=[]
 for t in combinations(range(8),4):
  state=[F(0),F(0)]; d=[F(3,4),F(1,2)]
  for k in range(8):
   state=[a*b for a,b in zip(state,d)]
   i=0 if k in t else 1;state[i]=(1+state[i])/2
  word="".join("A" if k in t else "B" for k in range(8))
  rows.append((word,state))
 out={}
 for h in (0,3):
  xs=[(w,a*d[0]**h,b*d[1]**h) for w,(a,b) in rows]
  bestsum=max(a+b for w,a,b in xs);bestmin=max(min(a,b) for w,a,b in xs)
  out[str(h)]={"sum_optimum":str(bestsum),"sum_schedules":[w for w,a,b in xs if a+b==bestsum],"min_optimum":str(bestmin),"min_schedules":[w for w,a,b in xs if min(a,b)==bestmin]}
 return {"schedules":len(rows),"objectives_by_delay":out}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))

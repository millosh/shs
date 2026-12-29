"""Ideal straight-chord uniform-star transit family; exact squared contact ratios."""
from fractions import Fraction as F
import json
def run():
 rows=[]
 for k in (F(1,10),F(1,5),F(1,4)):
  for b in (F(0),F(1,16),F(1,4),F(9,25),F(1,2)):
   v=(1+k)**2-b
   q=((1-k)**2-b)/v
   rows.append(dict(radius_ratio=str(k),impact_squared=str(b),speed_squared=str(v),depth=str(k*k),total_duration_squared='4',flat_duration_ratio_squared=str(q)))
 return {'cases':len(rows),'groups':3,'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

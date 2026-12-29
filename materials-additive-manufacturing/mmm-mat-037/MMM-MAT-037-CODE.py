"""Ideal same-area decorative tiles and nearest-neighbor damage footprints."""
from fractions import Fraction as F
from collections import Counter
import json
layouts={'square':(2,2),'horizontal':(4,1),'vertical':(1,4)}
def solve():
 rows={};N=8
 for name,(w,h) in layouts.items():
  dirs={}
  for label,(dx,dy) in [('horizontal',(1,0)),('vertical',(0,1))]:
   c=Counter()
   for y in range(N-dy):
    for x in range(N-dx):
     blocks={(x//w,y//h),((x+dx)//w,(y+dy)//h)};c[len(blocks)*w*h]+=1
   dirs[label]={'footprint_histogram':dict(c),'mean_area_cells':str(F(sum(a*n for a,n in c.items()),sum(c.values())))}
  rows[name]=dirs
 means={n:[F(v[d]['mean_area_cells']) for d in ('horizontal','vertical')] for n,v in rows.items()}
 winners={}
 for i in range(13):
  p=F(i,12); scores={n:p*a+(1-p)*b for n,(a,b) in means.items()};m=min(scores.values())
  winners[str(p)]={'winners':[n for n,s in scores.items() if s==m],'means':{n:str(s) for n,s in scores.items()}}
 return {'grid':N,'area_per_module':4,'layout_directions':rows,'direction_mixture':winners}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

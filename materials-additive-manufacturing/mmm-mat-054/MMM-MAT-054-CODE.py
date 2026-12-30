from itertools import combinations
from collections import Counter,defaultdict
import json
def run():
 h=defaultdict(Counter);w={}
 for a in combinations(range(16),6):
  cells={(i//4,i%4) for i in a};seen={min(cells)}
  while True:
   nex=seen|{(x+dx,y+dy) for x,y in seen for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if (x+dx,y+dy) in cells}
   if nex==seen:break
   seen=nex
  if seen!=cells:continue
  r=sum((x,y-1) not in cells for x,y in cells);c=sum((x-1,y) not in cells for x,y in cells);p=2*(r+c)
  h[p][r]+=1;w.setdefault((p,r),list(a))
 return {'connected_masks':sum(sum(x.values()) for x in h.values()),'perimeter_row_run_histogram':{str(p):dict(v) for p,v in sorted(h.items())},'ambiguous_perimeters':sum(len(v)>1 for v in h.values()),'witnesses':{str(k):v for k,v in w.items()}}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

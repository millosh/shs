"""4x4 benign planar pixels; run-count orientation bound."""
import json
from collections import defaultdict
def connected(s):
 if not s:return False
 seen={next(iter(s))}
 while True:
  t=seen|{(x+dx,y+dy) for x,y in seen for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)) if (x+dx,y+dy) in s}
  if t==seen:return t==s
  seen=t
def stats(s):
 row=sum((x-1,y) not in s for x,y in s)
 col=sum((x,y-1) not in s for x,y in s)
 perimeter=sum((x+dx,y+dy) not in s for x,y in s for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)))
 return len(s),perimeter,row,col
def run():
 d=defaultdict(list); n=0; unequal=0
 for mask in range(1,1<<16):
  s={(i%4,i//4) for i in range(16) if mask>>i&1}
  if not connected(s):continue
  n+=1;a,p,r,c=stats(s);assert p==2*(r+c)
  unequal+=r!=c
  d[a,p].append((min(r,c),mask,r,c))
 amb={k:v for k,v in d.items() if len({x[0] for x in v})>1}
 k,v=max(amb.items(),key=lambda z:max(x[0] for x in z[1])-min(x[0] for x in z[1]))
 lo=min(v);hi=max(v)
 def witness(x):
  best,mask,r,c=x
  return dict(mask=mask,row_runs=r,column_runs=c,minimum=best,grid=[''.join('#' if mask>>(y*4+i)&1 else '.' for i in range(4)) for y in range(4)])
 return dict(connected_masks=n,area_perimeter_cells=len(d),orientation_unequal_masks=unequal,minimum_run_ambiguous_cells=len(amb),masks_in_ambiguous_cells=sum(map(len,amb.values())),max_gap=hi[0]-lo[0],witness_area_perimeter=k,low=witness(lo),high=witness(hi))
if __name__=='__main__':print(json.dumps(run(),indent=2))

"""Finite packing of benign decorative planar grid shapes, no printer instructions."""
from itertools import combinations
import json
def norm(s):
 a=min(x for x,y in s);b=min(y for x,y in s)
 return frozenset((x-a,y-b) for x,y in s)
def rots(s):
 for _ in range(4):
  yield norm(s);s={(y,-x) for x,y in s}
def shapes():
 s={frozenset({(0,0)})}
 for _ in range(4):
  s={norm(p|{(x+dx,y+dy)}) for p in s for x,y in p for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if (x+dx,y+dy) not in p}
 return sorted({min(tuple(sorted(t)) for t in rots(p)) for p in s})
def feasible(s,rot,clear):
 for t in rots(s) if rot else [s]:
  for i in range(-4,5):
   for j in range(-4,5):
    q={(x+i,y+j) for x,y in t};u=set(s)|q
    if max(x for x,y in u)-min(x for x,y in u)>=5 or max(y for x,y in u)-min(y for x,y in u)>=5:continue
    if all(abs(x-a)+abs(y-b)>clear for x,y in s for a,b in q):return True
 return False
def solve():
 ss=shapes();out={'rotation_classes':len(ss),'board':[5,5]}
 for c in (0,1):
  a=[s for s in ss if feasible(s,False,c)];b=[s for s in ss if feasible(s,True,c)]
  out[str(c)]={'translation_only':len(a),'quarter_rotation':len(b),'rotation_enables':[s for s in b if s not in a]}
 return out
if __name__=='__main__': print(json.dumps(solve(),indent=2))

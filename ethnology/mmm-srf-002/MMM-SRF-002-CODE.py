from itertools import combinations
from collections import Counter
import json
def trans(s,k):
 t=set(s)
 if k>=4:t={(3-x,y) for x,y in t};k-=4
 for _ in range(k):t={(3-y,x) for x,y in t}
 return frozenset(t)
def census():
 h=Counter();orbits=set();mirror=0;allref=0;w=None
 for ix in combinations(range(16),8):
  s=frozenset((i//4,i%4) for i in ix);orb={trans(s,k) for k in range(8)}
  h[len(orb)]+=1;orbits.add(min(tuple(sorted(t)) for t in orb))
  mirror+=trans(s,4)==s;allref+=any(trans(s,k)==s for k in range(4,8))
  if len(orb)==8 and w is None:w=sorted(s)
 return dict(masks=sum(h.values()),orbit_sizes=dict(h),orbits=len(orbits),fixed_one_mirror=mirror,fixed_any_mirror=allref,witness_no_planar_symmetry=w)
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

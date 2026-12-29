from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F
import json
def neighbors(p):
 x,y=p;return ((x+1,y),(x-1,y),(x,y+1),(x,y-1))
def run():
 groups=defaultdict(list);n=6
 for pts in combinations([(x,y) for x in range(4) for y in range(4)],n):
  s=set(pts);seen={pts[0]};front=list(seen)
  while front:
   for v in neighbors(front.pop()):
    if v in s-seen:seen.add(v);front.append(v)
  if seen!=s:continue
  per=sum(v not in s for p in s for v in neighbors(p))
  xs,ys=zip(*pts); key=(per,max(xs)-min(xs)+1,max(ys)-min(ys)+1)
  # Scaled central second moments of cell centers, n*sum(x^2)-sum(x)^2
  moments=tuple(n*sum(v*v for v in axis)-sum(axis)**2 for axis in (xs,ys))
  groups[key].append((moments,pts))
 amb=[(k,v) for k,v in sorted(groups.items()) if len({m for m,p in v})>1]
 k,v=max(amb,key=lambda kv:max(m[0] for m,p in kv[1])-min(m[0] for m,p in kv[1]))
 return dict(n_connected=sum(map(len,groups.values())),classes=len(groups),ambiguous_classes=len(amb),max_x_moment_gap_scaled=max(m[0] for m,p in v)-min(m[0] for m,p in v),witness={'summary':k,'low':min(v),'high':max(v)},class_table=[{'summary':k,'count':len(v),'distinct_moments':len({m for m,p in v})} for k,v in sorted(groups.items())])
if __name__=='__main__':print(json.dumps(run(),indent=2))

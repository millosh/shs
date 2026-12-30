from itertools import combinations
from collections import defaultdict
import json
cells=list((x,y) for x in range(4) for y in range(4))
def metric(s):
 q=[next(iter(s))];seen=set(q)
 for a,b in q:
  for z in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
   if z in s-seen:seen.add(z);q.append(z)
 if len(seen)!=6:return
 p=sum((a+dx,b+dy) not in s for a,b in s for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))
 spans=tuple(sorted((max(x for x,y in s)-min(x for x,y in s)+1,max(y for x,y in s)-min(y for x,y in s)+1)))
 diameter=0
 for a in s:
  dist={a:0};q=[a]
  for x,y in q:
   for b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if b in s and b not in dist:dist[b]=dist[(x,y)]+1;q.append(b)
  diameter=max(diameter,max(dist.values()))
 return (p,*spans),diameter
d=defaultdict(list)
for s in combinations(cells,6):
 r=metric(set(s))
 if r:d[r[0]].append(r[1])
print(json.dumps({'masks':sum(map(len,d.values())),'classes':{'/'.join(map(str,k)):{'n':len(v),'diameter_min':min(v),'diameter_max':max(v)} for k,v in sorted(d.items())},'ambiguous_classes':sum(min(v)<max(v) for v in d.values())},indent=2))

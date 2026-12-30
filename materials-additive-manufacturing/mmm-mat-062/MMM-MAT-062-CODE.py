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
 u=[x+y for x,y in s];v=[x-y for x,y in s]
 return (p,*spans),(max(u)-min(u)+2)*(max(v)-min(v)+2)
d=defaultdict(list)
for s in combinations(cells,6):
 r=metric(set(s))
 if r:d[r[0]].append(r[1])
print(json.dumps({'masks':sum(map(len,d.values())),'classes':{'/'.join(map(str,k)):{'n':len(v),'twice_diagonal_box_area_min':min(v),'twice_diagonal_box_area_max':max(v)} for k,v in sorted(d.items())},'ambiguous_classes':sum(min(v)<max(v) for v in d.values())},indent=2))

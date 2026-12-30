from itertools import combinations
from collections import defaultdict
import json
cells=list((x,y) for x in range(4) for y in range(4))
def neighbors(x,y):return {(x+1,y),(x-1,y),(x,y+1),(x,y-1)}
def metrics(s):
 q=[next(iter(s))];seen=set(q)
 for a in q:
  for b in neighbors(*a)&s-seen:seen.add(b);q.append(b)
 if len(seen)!=6:return
 p=sum(len(neighbors(*a)-s) for a in s);sp=sorted(max(a[i] for a in s)-min(a[i] for a in s)+1 for i in (0,1))
 def grow(a,visited):
  if len(visited)==6:return True
  return any(grow(b,visited|{b}) for b in neighbors(*a)&s-visited)
 return (p,*sp),any(grow(a,{a}) for a in s)
d=defaultdict(list)
for c in combinations(cells,6):
 r=metrics(set(c))
 if r:d[r[0]].append(r[1])
print(json.dumps({'masks':sum(map(len,d.values())),'classes':{'/'.join(map(str,k)):[len(v),sum(v)] for k,v in sorted(d.items())},'ambiguous':sum(0<sum(v)<len(v) for v in d.values())},indent=2))

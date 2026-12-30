import json,itertools,subprocess,sys
from collections import Counter,defaultdict
d=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-070-CODE.py']))
h=defaultdict(Counter)
for c in itertools.combinations(range(16),6):
 s=set(c);front=[c[0]];seen=set(front)
 while front:
  u=front.pop()
  for v in s-seen:
   if abs(u//4-v//4)+abs(u%4-v%4)==1:seen.add(v);front.append(v)
 if len(seen)!=6:continue
 pts=[divmod(x,4) for x in c]
 p=24-2*sum(abs(a//4-b//4)+abs(a%4-b%4)==1 for a,b in itertools.combinations(c,2))
 w=max(x for x,y in pts)-min(x for x,y in pts)+1;t=max(y for x,y in pts)-min(y for x,y in pts)+1
 diff=Counter((x+v,y-u) for x,y in pts for u,v in pts)
 h[str((p,w,t))][str(max(diff.values()))]+=1
assert dict(h)==d['groups'] and d['masks']==496
print('PASS flood-fill plus translation-difference multiset oracle for all 496 masks')

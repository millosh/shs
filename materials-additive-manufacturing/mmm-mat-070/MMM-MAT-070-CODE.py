from itertools import combinations
from collections import Counter,defaultdict
import json
grid=list((x,y) for x in range(4) for y in range(4))
def nb(p):x,y=p;return {(x+1,y),(x-1,y),(x,y+1),(x,y-1)}
def connected(s):
 seen={min(s)}
 while True:
  a=seen|set.union(*(nb(p) for p in seen))&s
  if a==seen:return len(a)==len(s)
  seen=a
def metric(s):
 r={(-y,x) for x,y in s}
 return max(sum((x+dx,y+dy) in s for x,y in r) for dx in range(-3,7) for dy in range(-3,4))
h=defaultdict(Counter)
for c in combinations(grid,6):
 s=set(c)
 if not connected(s):continue
 p=sum(len(nb(q)-s) for q in s)
 w=max(x for x,y in s)-min(x for x,y in s)+1
 t=max(y for x,y in s)-min(y for x,y in s)+1
 h[(p,w,t)][metric(s)]+=1
print(json.dumps({'masks':sum(sum(v.values()) for v in h.values()),'classes':len(h),'ambiguous':sum(len(v)>1 for v in h.values()),'groups':{str(k):dict(sorted(v.items())) for k,v in sorted(h.items())}},indent=2))

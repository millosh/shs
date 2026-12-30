import itertools,json
from collections import defaultdict,Counter
grid=list(itertools.product(range(4),repeat=2))
def connected(s):
 seen={min(s)}
 while True:
  new=seen | {q for q in s if any(abs(q[0]-p[0])+abs(q[1]-p[1])==1 for p in seen)}
  if new==seen:return len(seen)==len(s)
  seen=new
def feature(s):
 p=sum((x+dx,y+dy) not in s for x,y in s for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
 span=(max(x for x,y in s)-min(x for x,y in s)+1,max(y for x,y in s)-min(y for x,y in s)+1)
 turns=0
 for x,y in itertools.product(range(5),repeat=2):
  a,b,c,d=[(x+dx,y+dy) in s for dx,dy in [(-1,-1),(-1,0),(0,-1),(0,0)]]
  n=sum((a,b,c,d));turns+=(n in (1,3))+2*(n==2 and (a and d or b and c))
 return (p,*span),turns
classes=defaultdict(dict);n=0
for s in map(set,itertools.combinations(grid,6)):
 if not connected(s):continue
 n+=1;k,v=feature(s);classes[k].setdefault(v,sorted(s))
a={str(k):{'turn_counts':sorted(v),'witnesses':[v[min(v)],v[max(v)]]} for k,v in sorted(classes.items()) if len(v)>1}
print(json.dumps({'connected_masks':n,'summary_classes':len(classes),'ambiguous_classes':len(a),'ambiguity':a},indent=2,sort_keys=True))

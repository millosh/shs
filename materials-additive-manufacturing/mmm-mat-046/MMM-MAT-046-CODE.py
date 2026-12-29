from itertools import combinations,product
from collections import Counter,defaultdict
import json
def loss(s,a,b):
 c=Counter(((x-a)//2,(y-b)//2) for x,y in s)
 return sum(min(n,4-n) for n in c.values())
def sig(s):
 return sum((x+a,y+b) not in s for x,y in s for a,b in [(1,0),(-1,0),(0,1),(0,-1)]),max(x for x,y in s)-min(x for x,y in s),max(y for x,y in s)-min(y for x,y in s)
def census():
 g=defaultdict(dict);h=Counter()
 for s in combinations(list(product(range(4),repeat=2)),8):
  s=set(s);k=min(loss(s,a,b) for a,b in product(range(2),repeat=2));g[sig(s)].setdefault(k,sorted(s));h[k]+=1
 z,v=max(g.items(),key=lambda p:max(p[1])-min(p[1]))
 return dict(masks=sum(h.values()),classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),histogram=dict(h),gap=max(v)-min(v),witness=dict(summary=z,losses=v))
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

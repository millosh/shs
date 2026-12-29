from itertools import combinations
from collections import defaultdict,Counter
import json
P=list(__import__('itertools').product(range(5),repeat=2))
def signature(s):return (sum(x for x,y in s),sum(y for x,y in s),min(x for x,y in s),max(x for x,y in s),min(y for x,y in s),max(y for x,y in s))
def radius(s):return max(min(abs(x-u)+abs(y-v) for u,v in s) for x,y in P)
def census():
 g=defaultdict(dict);h=Counter()
 for s in combinations(P,4):
  r=radius(s);g[signature(s)].setdefault(r,s);h[r]+=1
 k,v=max(g.items(),key=lambda kv:max(kv[1])-min(kv[1]))
 return dict(layouts=sum(h.values()),classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),histogram=dict(h),gap=max(v)-min(v),witness=dict(signature=k,radii=v))
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

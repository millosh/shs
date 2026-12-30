from itertools import combinations
from collections import defaultdict,Counter
import json
V=tuple((x,y) for x in range(4) for y in range(4))
def adjacent(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def conn(s):
 visited={min(s)}
 while True:
  nxt=visited|{v for v in s if any(adjacent(v,u) for u in visited)}
  if nxt==visited:return len(nxt)==len(s)
  visited=nxt
def cases():
 for t in combinations(V,6):
  s=set(t)
  if not conn(s):continue
  w=max(x for x,y in s)-min(x for x,y in s)+1;h=max(y for x,y in s)-min(y for x,y in s)+1
  p=24-2*sum(adjacent(a,b) for a,b in combinations(t,2))
  # Consecutive copies only vs arbitrary periodic train: all multiples of pitch must be disjoint.
  pair=min(k for k in range(1,w+1) if not s&{(x+k,y) for x,y in s})
  period=min(k for k in range(1,w+1) if len({(x%k,y) for x,y in s})==len(s))
  yield (p,w,h),pair,period,t
def run():
 g=defaultdict(Counter);w={}
 for k,a,b,t in cases():g[k][(a,b)]+=1;w.setdefault((k,a,b),t)
 return dict(cases=sum(sum(c.values()) for c in g.values()),groups=len(g),pair_period_gap=sum(n for c in g.values() for (a,b),n in c.items() if a<b),period_ambiguous=sum(len({b for a,b in c})>1 for c in g.values()),distributions=[(k,[(z,n) for z,n in sorted(c.items())]) for k,c in sorted(g.items())],witnesses=[(k,a,b,t) for (k,a,b),t in sorted(w.items()) if a<b])
if __name__=='__main__':print(json.dumps(run(),indent=2))

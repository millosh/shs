"""Finite virtual noncritical decorative grid; identical 1x2 rectangular modules."""
from itertools import combinations
from collections import Counter,defaultdict
import json
V=tuple((r,c) for r in range(4) for c in range(4))
def near(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def connected(m):
 seen={min(m)}
 while True:
    nxt=seen|{x for x in m if any(near(x,y) for y in seen)}
    if nxt==seen:return seen==m
    seen=nxt
def tile(m):
 if not m:return True
 a=min(m)
 return any(tile(m-{a,b}) for b in m if near(a,b))
def run():
 n=balanced=0;summary=defaultdict(dict);hist=Counter()
 for points in combinations(V,8):
    m=set(points)
    if not connected(m):continue
    n+=1
    if sum((r+c)%2 for r,c in m)!=4:continue
    balanced+=1
    p=4*len(m)-2*sum(near(a,b) for a,b in combinations(m,2))
    spans=(max(r for r,c in m)-min(r for r,c in m)+1,max(c for r,c in m)-min(c for r,c in m)+1)
    ok=tile(m);hist[str(ok)]+=1;summary[(p,*spans)].setdefault(str(ok),points)
 mixed={str(k):v for k,v in summary.items() if len(v)>1}
 return {'connected':n,'checkerboard_balanced':balanced,'tileability_histogram':dict(hist),'summary_classes':len(summary),'mixed_summary_classes':len(mixed),'mixed_witnesses':mixed}
if __name__=='__main__':print(json.dumps(run(),indent=2))

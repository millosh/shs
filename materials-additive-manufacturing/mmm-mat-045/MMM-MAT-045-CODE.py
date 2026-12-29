"""Ideal one-cell geometric margin area, exact planar digital motifs."""
from itertools import combinations
from collections import defaultdict,Counter
import json
C=list(range(16)); D=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
def cells(ix):return {(i%4,i//4) for i in ix}
def dil(a):return {(x+dx,y+dy) for x,y in a for dx,dy in D}
def connected(a):
    seen={min(a)}
    while (new:=(dil(seen)&a)-seen):seen|=new
    return seen==a
def summary(a):
    p=sum((x+dx,y+dy) not in a for x,y in a for dx,dy in D[1:])
    return (p,max(x for x,y in a)-min(x for x,y in a)+1,max(y for x,y in a)-min(y for x,y in a)+1)
def census():
    g=defaultdict(dict);h=Counter()
    for ix in combinations(C,8):
        a=cells(ix)
        if not connected(a):continue
        k=summary(a);m=len(dil(a))-8
        g[k].setdefault(m,ix);h[m]+=1
    d,v=max(g.items(),key=lambda item:max(item[1])-min(item[1]))
    return dict(connected=sum(h.values()),histogram=dict(h),classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),maximum_gap=max(v)-min(v),witness=dict(summary=d,margins=v))
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

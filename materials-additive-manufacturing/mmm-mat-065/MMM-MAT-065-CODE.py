from itertools import combinations
from collections import defaultdict,Counter
import json
V=tuple((x,y) for x in range(4) for y in range(4))
def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def cases():
    for s in combinations(V,6):
        seen={s[0]}
        while True:
            z=seen|{b for b in s if any(adj(a,b) for a in seen)}
            if z==seen:break
            seen=z
        if len(seen)!=6:continue
        p=24-2*sum(adj(a,b) for a,b in combinations(s,2))
        spans=tuple(sorted(max(z[i] for z in s)-min(z[i] for z in s)+1 for i in range(2)))
        d=next(k for k in range(1,7) if any(all(any(a==b or adj(a,b) for a in c) for b in s) for c in combinations(s,k)))
        yield (p,spans),d,s
def run():
    g=defaultdict(Counter);w={}
    for k,d,s in cases():g[k][d]+=1;w.setdefault((k,d),s)
    a=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items())]
    k,v=max(a,key=lambda kv:max(kv[1])-min(kv[1]))
    return {'cases':sum(sum(v.values()) for v in g.values()),'groups':a,'ambiguous':sum(len(v)>1 for k,v in a),'witness':(k,[(d,w[k,d]) for d in v])}
if __name__=='__main__':print(json.dumps(run(),indent=2))

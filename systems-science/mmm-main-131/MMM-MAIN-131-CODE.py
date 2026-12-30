from itertools import product
from collections import defaultdict
import json
edges=((0,1),(0,2),(1,0),(1,2),(2,0),(2,1))
def cases():
    for w in product(range(3),repeat=6):
        net=[0]*3
        for (i,j),v in zip(edges,w):net[i]-=v;net[j]+=v
        crossing=sum(v for (i,j),v in zip(edges,w) if (i==2)!=(j==2))
        yield (tuple(net),sum(w)),crossing,w
def run():
    g=defaultdict(dict)
    for k,v,w in cases():g[k].setdefault(v,w)
    a=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items()) if len(v)>1]
    return {'cases':729,'groups':len(g),'ambiguous':len(a),'witness':max(a,key=lambda kv:max(kv[1])-min(kv[1])),'max_gap':max(max(v)-min(v) for k,v in a)}
if __name__=='__main__':print(json.dumps(run(),indent=2))

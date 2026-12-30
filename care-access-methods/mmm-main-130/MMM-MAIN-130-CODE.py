from itertools import product
from collections import defaultdict,Counter
import json
def cases():
    for cols in product(range(1,8),repeat=4):
        margins=tuple(sum(c>>i&1 for c in cols) for i in range(3))
        cover=tuple(c.bit_count() for c in cols)
        d={i:0 for i in range(3) if cols[0]>>i&1}
        for c in cols[1:]:
            d={i:min(v+(i!=j) for j,v in d.items()) for i in range(3) if c>>i&1}
        yield (margins,cover),min(d.values()),cols
def run():
    g=defaultdict(dict);h=Counter()
    for k,v,c in cases():
        g[k].setdefault(v,c);h[v]+=1
    a=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items()) if len(v)>1]
    return {'cases':sum(h.values()),'groups':len(g),'ambiguous':len(a),'switch_hist':dict(sorted(h.items())), 'max_gap':max(max(v)-min(v) for k,v in a),'witness':max(a,key=lambda kv:max(kv[1])-min(kv[1]))}
if __name__=='__main__':print(json.dumps(run(),indent=2))

from itertools import product,combinations
from collections import defaultdict
import json
def cases():
    xs=[(a,b,4-a-b) for a in range(5) for b in range(5-a)]
    for rows in product(xs,repeat=3):
        pool=tuple(map(sum,zip(*rows)))
        d=tuple(sum(abs(x-y) for x,y in zip(a,b)) for a,b in combinations(rows,2))
        common=sum(map(min,zip(*rows)))
        yield (pool,d),common,rows
def run():
    groups=defaultdict(dict)
    for k,v,r in cases():groups[k].setdefault(v,r)
    a=[(k,dict(sorted(v.items()))) for k,v in sorted(groups.items()) if len(v)>1]
    return {'cases':15**3,'groups':len(groups),'ambiguous':len(a),'witness':max(a,key=lambda kv:max(kv[1])-min(kv[1])) if a else None,'max_gap':max((max(v)-min(v) for k,v in a),default=0)}
if __name__=='__main__':print(json.dumps(run(),indent=2))

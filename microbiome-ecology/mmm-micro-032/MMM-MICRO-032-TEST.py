from itertools import combinations_with_replacement,product,combinations
from collections import Counter,defaultdict
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MICRO-032-CODE.py')))
actual={(k,r):v for k,v,r in m['cases']()}
xs=[Counter(s) for s in combinations_with_replacement(range(3),4)]
g=defaultdict(set)
for cs in product(xs,repeat=3):
    pooled=cs[0]+cs[1]+cs[2]
    k=(tuple(pooled[i] for i in range(3)),tuple(8-2*sum((a&b).values()) for a,b in combinations(cs,2)))
    r=tuple(tuple(c[i] for i in range(3)) for c in cs);v=sum((cs[0]&cs[1]&cs[2]).values())
    assert actual.pop((k,r))==v;g[k].add(v)
assert not actual and len(g)==m['run']()['groups'] and sum(len(v)>1 for v in g.values())==m['run']()['ambiguous']
print('PASS independent multiset intersection enumeration, 3375 triples')

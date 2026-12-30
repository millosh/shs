from itertools import product
from runpy import run_path
from pathlib import Path
from collections import defaultdict
m=run_path(str(Path(__file__).with_name('MMM-MAIN-130-CODE.py')))
actual={(k,c):v for k,v,c in m['cases']()}
g=defaultdict(set)
for bits in product((0,1),repeat=12):
    a=[bits[i*4:i*4+4] for i in range(3)]
    opts=[[i for i in range(3) if a[i][t]] for t in range(4)]
    if not all(opts):continue
    k=(tuple(map(sum,a)),tuple(map(len,opts)));cols=tuple(sum(2**i for i in o) for o in opts)
    v=min(sum(x!=y for x,y in zip(p,p[1:])) for p in product(*opts))
    assert actual.pop((k,cols))==v;g[k].add(v)
assert not actual and len(g)==m['run']()['groups'] and sum(len(v)>1 for v in g.values())==m['run']()['ambiguous']
print('PASS exhaustive independent Cartesian assignment oracle for all 2401 matrices')

from itertools import product
from collections import defaultdict
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-131-CODE.py')))
actual={(k,w):v for k,v,w in m['cases']()};g=defaultdict(set)
for a,b,c,d,e,f in product(range(3),repeat=6):
    k=((c+e-a-b,a+f-c-d,b+d-e-f),a+b+c+d+e+f);v=b+d+e+f
    assert actual.pop((k,(a,b,c,d,e,f)))==v;g[k].add(v)
assert not actual and len(g)==m['run']()['groups'] and sum(len(v)>1 for v in g.values())==m['run']()['ambiguous']
print('PASS independent explicit incidence and cut formulas, 729 directed flows')

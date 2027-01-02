import importlib.util
from itertools import product,combinations
from pathlib import Path
from collections import Counter
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-MAIN-144-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Independent explicit enumeration of all simple 0→3 forward paths.
paths=((0,3),(0,1,3),(0,2,3),(0,1,2,3))
h=Counter()
for labels in product('0LAI',repeat=6):
    g=dict(zip(combinations(range(4),2),labels))
    words=[''.join(g[u,v] for u,v in zip(p,p[1:])) for p in paths]
    a=min((len(w) for w in words if '0' not in w),default=None)
    b=min((len(w) for w in words if w[-1]=='I' and set(w[:-1])<={'L'}),default=None)
    assert m.distances(labels)==(a,b)
    assert b is None or (a is not None and a<=b)
    h[a,b]+=1
g=m.calc();assert h=={(x['untyped'],x['typed']):x['count'] for x in g['histogram']} and sum(h.values())==4096
print('PASS: 4096 exact graph assignments checked against path-word oracle; all typed paths subset of untyped.')

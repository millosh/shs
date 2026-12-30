"""Direct enumeration of fixed coordinate subsets and all reduced decision tree shapes."""
import importlib.util
from itertools import combinations,product
from functools import lru_cache
from pathlib import Path
s=importlib.util.spec_from_file_location('ref',Path(__file__).with_name('MMM-MAIN-142-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
X=range(8)
@lru_cache(None)
def trees(bits):
    out=[0,1]
    for i in bits:
        for a,b in product(trees(tuple(j for j in bits if j!=i)),repeat=2):out.append((i,a,b))
    return tuple(out)
def ev(tree,x):
    if isinstance(tree,int):return tree,0
    i,a,b=tree;y,d=ev(b if x&(1<<i) else a,x);return y,d+1
best={}
for tree in trees((0,1,2)):
    yd=[ev(tree,x) for x in X];t=sum(y<<x for x,(y,d) in enumerate(yd));w=max(d for y,d in yd);p=sum(d for y,d in yd)
    a,b=best.get(t,(99,99));best[t]=(min(a,w),min(b,p))
assert len(best)==256
for t in range(256):
    f=[(t>>x)&1 for x in X]
    fixed=min(len(S) for k in range(4) for S in combinations(range(3),k) if all(f[x]==f[y] or any((x^y)&(1<<i) for i in S) for x in X for y in X))
    assert m.solve(t)==(fixed,*best[t]),t
print('PASS: all 256 functions; direct exhaustive labelled binary trees and fixed subsets; both adaptive objective optima independently checked.')

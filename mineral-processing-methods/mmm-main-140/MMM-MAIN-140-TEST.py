import itertools,json,subprocess,sys
from fractions import Fraction as F
from collections import Counter
d=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-140-CODE.py']))
# Alternative recursive assignment and explicit twenty-five unit-cell bookkeeping
def pairings(pool):
    if not pool:yield ()
    for x in pool:
        for q in pairings(tuple(v for v in pool if v!=x)):yield (x,)+q
counts=Counter()
for p in pairings((1,2,3,4)):
    # Each packet 25 cells, g rows of component, p columns of accepted product
    cells=[(i,j,i<g,j<y) for g,y in zip((1,2,3,4),p) for i in range(5) for j in range(5)]
    assert sum(x[3] for x in cells)==50 and sum(x[2] for x in cells)==50
    counts[str(F(sum(x[2] and x[3] for x in cells),50))]+=1
assert counts==d['recovery_counts']
assert d['component_recovery_bounds']==['2/5','3/5']
print('PASS recursive pairing and 100-cell component/product conservation; rearrangement endpoints')

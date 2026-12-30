"""Alternate enumeration of labelled destination allocations."""
import json,itertools,collections
from pathlib import Path
r=json.loads(Path('MMM-MAIN-114-RESULTS.json').read_text())
ms=set()
for a in itertools.combinations(range(9),3):
    rem=set(range(9))-set(a)
    for b in itertools.combinations(sorted(rem),3):
        c=rem-set(b)
        ms.add(tuple(tuple(len(set(range(3*i,3*i+3))&set(v)) for v in (a,b,c)) for i in range(3)))
d=collections.defaultdict(set)
for m in ms:
    d[sum(m[i][i] for i in range(3))].add(sum(m[i][j] for i,j in [(0,2),(2,0)]))
assert len(ms)==r['tables'];assert {str(k):sorted(v) for k,v in d.items()}=={k:v['long_counts'] for k,v in r['classes'].items()}
for k,v in r['classes'].items():
    for w,n in [(v['min_witness'],min(v['long_counts'])),(v['max_witness'],max(v['long_counts']))]:
        assert tuple(map(tuple,w)) in ms and sum(w[i][i] for i in range(3))==int(k) and w[0][2]+w[2][0]==n
print('PASS: labelled allocations recover all table classes and validate witnesses')

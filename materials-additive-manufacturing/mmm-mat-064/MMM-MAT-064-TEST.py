from itertools import permutations
from collections import defaultdict
import json
cells={(x,y) for x in range(4) for y in range(4)}
def adj(x,y):return sum(abs(a-b) for a,b in zip(x,y))==1
s={frozenset([a]) for a in cells}
for _ in range(5):s={p|{a} for p in s for a in cells-p if any(adj(a,b) for b in p)}
d=defaultdict(list)
for p in s:
 perimeter=24-sum(adj(a,b) for a in p for b in p);sp=sorted(max(a[i] for a in p)-min(a[i] for a in p)+1 for i in (0,1))
 d['/'.join(map(str,(perimeter,*sp)))].append(any(all(adj(a,b) for a,b in zip(q,q[1:])) for q in permutations(p)))
r=json.load(open('MMM-MAT-064-RESULTS.json'))
assert r['masks']==len(s) and r['classes']=={k:[len(v),sum(v)] for k,v in d.items()} and r['ambiguous']==sum(0<sum(v)<len(v) for v in d.values())
print('PASS connected growth and full permutation oracle')

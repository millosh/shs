import runpy
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
from math import comb
m=runpy.run_path('MMM-MICRO-023-CODE.py');s=m['solve']()
ps=list(m['parts'](12));assert len(ps)==77
g={q:defaultdict(list) for q in (1,10,100)}
for p in ps:
 labels=[j for j,a in enumerate(p) for _ in range(a)]
 sums=[0]*13
 for k in range(1,13):
  sums[k]=sum(len({labels[i] for i in t}) for t in combinations(range(12),k))
 c=tuple(F(sums[k],comb(12,k)) for k in range(1,13))
 assert c==m['curve'](p)
 for q in g:g[q][tuple(round(q*v) for v in c)].append(p)
for q,d in g.items():
 r=s[str(q)]
 assert (len(d),sum(len(v)>1 for v in d.values()),max(map(len,d.values())))==(r['classes'],r['ambiguous_classes'],r['max_preimage'])
print('PASS all 77 profiles and every nonempty labeled subset, each rounded class independently reproduced')

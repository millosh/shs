from itertools import product
from collections import defaultdict,Counter
from fractions import Fraction as F
import subprocess,sys,json,math
r=json.loads(subprocess.check_output([sys.executable,'MMM-MICRO-038-CODE.py']))
# Independently generate integer profiles through cuts; exact ordered 4^5 sequences.
profiles=set()
for i in range(1,10):
 for j in range(i+1,11):
  for k in range(j+1,12):profiles.add(tuple(sorted((i,j-i,k-j,12-k))))
g=defaultdict(list)
for a in profiles:
    p=sum(a[i]*a[j] for i,j in product(range(4),repeat=2) if i==j)
    mass=sum(math.prod(a[i] for i in seq) for seq in product(range(4),repeat=5) if max(Counter(seq).values())>=3)
    g[F(p,144)].append((F(mass,12**5),a))
assert len(profiles)==r['profiles'] and len(g)==r['group_count']
for row in r['rows']:
    z=g[F(row['pair_match'])];lo=min(z);hi=max(z)
    assert row['profiles']==len(z) and F(row['min_majority_probability'])==lo[0] and F(row['max_majority_probability'])==hi[0]
    assert tuple(row['min_profile'])==lo[1] and tuple(row['max_profile'])==hi[1]
    assert F(row['spread'])==hi[0]-lo[0]
assert r['ambiguous_groups']==sum(len({q for q,a in v})>1 for v in g.values())
assert F(r['max_spread'])==max(max(q for q,a in v)-min(q for q,a in v) for v in g.values())
print('PASS: independent positive compositions via cuts, all 1024 ordered samples per profile.')

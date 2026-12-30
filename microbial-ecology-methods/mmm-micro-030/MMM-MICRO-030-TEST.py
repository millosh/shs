from itertools import combinations,product
from fractions import Fraction as F
import sys,subprocess,json
r=json.loads(subprocess.check_output([sys.executable,'MMM-MICRO-030-CODE.py']))
P=set(tuple(sorted(x)) for x in product(range(1,10),repeat=4) if sum(x)==12)
o=[]
for s in sorted(P):
 a=[j for j,k in enumerate(s) for _ in range(k)]
 samples=[set(a[i] for i in x) for x in combinations(range(12),3)]
 e=F(sum(len(x) for x in samples),len(samples))
 c=F(sum(sum(j in x for j in a) for x in samples),12*len(samples))
 o.append([list(s),str(e),str(c)])
assert o==r['all_profiles']
v=[(F(x[1]),F(x[2])) for x in o]
assert sum((a[0]-b[0])*(a[1]-b[1])<0 for a,b in combinations(v,2))==r['strict_opposite_rankings']
assert sum(a[0]==b[0] and a[1]!=b[1] for a,b in combinations(v,2))==r['richness_ties_different_coverage']
print('PASS: explicit three-unit subsets and independent reference coverage over all profiles.')

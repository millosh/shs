from itertools import combinations,accumulate
from fractions import Fraction as F
from collections import Counter
import subprocess,json,sys
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-121-CODE.py']))
for s in [(1,1,4),(1,2,3),(2,2,2)]:
 ends=list(accumulate(s));starts=[0]+ends[:-1]
 c={tuple(sum(x in selected for x in range(a,b)) for a,b in zip(starts,ends)) for selected in combinations(range(6),3)}
 d=Counter(str(sum(F(n,k) for n,k in zip(t,s))/3) for t in c)
 assert r['partitions'][str(s)]['group_mean_distribution']==d
 assert all(F(sum(t),6)==F(1,2) for t in c)
assert r['partitions']['(2, 2, 2)']['min']=='1/2'
print('PASS: explicit marked-member subsets, deduplicated count vectors, exact partition extrema.')

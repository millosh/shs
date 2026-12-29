import runpy,itertools
from collections import defaultdict
m=runpy.run_path('MMM-MAIN-098-CODE.py');r=m['run']();g=defaultdict(set)
for mask in range(512):
 if mask.bit_count()!=3:continue
 current={i for i in range(9) if mask>>i&1};dist={i:0 for i in current};t=0
 while len(dist)<9:
  t+=1;current={j for i in current for j in (i-1,i+1) if 0<=j<9 and j not in dist}
  for j in current:dist[j]=t
 g[sum(dist.values())].add((sum(x>1 for x in dist.values()),max(dist.values())))
assert r['sum_classes']==len(g) and r['mixed_unserved_classes']==sum(len({q[0] for q in v})>1 for v in g.values()) and r['mixed_max_classes']==sum(len({q[1] for q in v})>1 for v in g.values())
assert max(max(v[0] for v in w)-min(v[0] for v in w) for w in g.values())==r['max_unserved_gap']
print('PASS: independent multi-source path expansion on 84 facility masks; grouped distances verified.')

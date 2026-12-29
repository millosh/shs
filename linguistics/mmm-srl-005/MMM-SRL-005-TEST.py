import runpy,itertools
from collections import defaultdict
m=runpy.run_path('MMM-SRL-005-CODE.py');r=m['run']();W=m['W'];g=defaultdict(set)
# Each site falls into observed agreement, observed discrepancy, or unresolved, regardless of bit values.
for v in itertools.product(range(3),repeat=5):
 j=sum(x!=2 for x in v);d=v.count(1);unc=[i for i,x in enumerate(v) if x==2]
 vals=[sum(w for i,w in enumerate(W) if v[i]==1)+sum(W[i]*b for i,b in zip(unc,choice)) for choice in itertools.product((0,1),repeat=len(unc))]
 g[j,d].add((min(vals),max(vals)))
assert len(g)==r['unweighted_classes'] and sum(len(v)>1 for v in g.values())==r['mixed_weighted_interval_classes'] and sorted(g[3,1])==r['example_weighted_intervals']
print('PASS: status-pattern completion oracle over 243 patterns; weighted bounds verified.')

import runpy,itertools
from collections import defaultdict
m=runpy.run_path('MMM-SRF-005-CODE.py');R=m['run']();g=defaultdict(set)
for v in itertools.product(range(3),repeat=6):
 # Mentor crossing detected via unequal-channel pairs, not category-set accumulation.
 crossing={v[i] for i,j in itertools.combinations(range(6),2) if v[i]==v[j] and m['CH'][i]!=m['CH'][j]}
 g[len(set(v))].add(len(crossing))
assert {k:sorted(v) for k,v in g.items()}==R['mentor_count_to_multichannel_counts']
assert sum(len(v)>1 for v in g.values())==R['ambiguous_classes']
print('PASS: independent pairwise crossing oracle on 729 synthetic event assignments.')

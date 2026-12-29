import runpy
from itertools import combinations
s=runpy.run_path('MMM-SRL-003-CODE.py')['solve']()
assert s['partitions']==5 and s['ordered_pairs']==25
# Equivalence relation is a set of indistinguishable pairs. Valid partitions have 0,1,or 3 pair edges.
p=list(combinations(range(3),2)); rel=[set(),*[{x} for x in p],set(p)]
for a in (1,2,3):
 for b in (1,2,3):
  aa=[x for x in rel if len(x)=={1:3,2:1,3:0}[a]];bb=[x for x in rel if len(x)=={1:3,2:1,3:0}[b]]
  assert s['classes'][f'{a},{b}']=={'pairs':len(aa)*len(bb),'fully_distinguish':sum(not x&y for x in aa for y in bb)}
print('PASS independent equivalence-pair intersection oracle, all 25 cases')

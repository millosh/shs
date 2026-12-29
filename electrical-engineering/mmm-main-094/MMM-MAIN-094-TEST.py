import runpy
from itertools import product
s=runpy.run_path('MMM-MAIN-094-CODE.py')['solve']()
assert s['disjoint']['classes']==3**4 and s['disjoint']['max_preimage']==2**4
# Invert all possible length-eight sum words by recurrence from each initial bit.
hist=[]
for y in product(range(3),repeat=8):
 n=0
 for first in (0,1):
  x=first
  for a in y:
   x=a-x
   if x not in (0,1):break
  else:n+=x==first
 if n:hist.append(n)
assert len(hist)==s['overlap']['classes'] and hist.count(2)==s['overlap']['ambiguous']==1 and sum(hist)==256
assert s['overlap']['max_transition_gap']==0 and s['disjoint']['max_transition_gap']==4
print('PASS recurrence inversion, class counts and alternating witness; exact binary fixture')

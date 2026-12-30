import json,itertools,subprocess,sys
from fractions import Fraction as F
from collections import Counter
d=json.loads(subprocess.check_output([sys.executable,'MMM-BIO-037-CODE.py']))
# Label groups via 3-subset assignments and deduplicate by dividing by 3!; within SS pair differences / n.
h=Counter()
for a in itertools.combinations(range(9),3):
 r=set(range(9))-set(a)
 for b in itertools.combinations(sorted(r),3):
  c=tuple(r-set(b))
  w=sum(F(sum((x-y)**2 for x,y in itertools.combinations(g,2)),3) for g in (a,b,c))
  h[str(60-w)]+=1
assert all(v%6==0 for v in h.values())
assert {k:v//6 for k,v in h.items()}==d['between_ss_histogram']
assert d['partitions']==280
print('PASS 1680 labeled assignments with pair-difference within sum of squares; all histograms')

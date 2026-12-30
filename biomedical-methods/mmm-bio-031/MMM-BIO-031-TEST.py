import itertools,json,collections
from fractions import Fraction as F
r=json.load(open('MMM-BIO-031-RESULTS.json'));d=collections.defaultdict(set);n=0
for b in itertools.product(range(4),repeat=4):
 if len(set(b))!=4:continue
 for c in itertools.product(range(4),repeat=4):
  if len(set(c))!=4:continue
  n+=1;a=range(4)
  # correlation equals 1 minus squared rank-difference sum/10, identical fixed margins
  q=[20-2*sum((x-y)**2 for x,y in zip(u,v)) for u,v in [(a,b),(a,c),(b,c)]]
  d[str(sum(q))].add(min(q))
assert n==r['fixtures'] and {k:sorted(v) for k,v in d.items()}=={k:v['min_pair_numerators'] for k,v in r['classes'].items()}
print('PASS: independent repeated-label enumeration and squared-distance identity')

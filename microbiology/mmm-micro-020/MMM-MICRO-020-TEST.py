"""Independent ordered integer vector differences, divide ordered counts by two."""
import json
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
x=json.loads(Path('MMM-MICRO-020-RESULTS.json').read_text())
h=defaultdict(Counter)
for i in range(1,64):
 a=(i//16,i//4%4,i%4)
 for j in range(1,64):
  if i==j:continue
  b=(j//16,j//4%4,j%4);r=3-a.count(0)
  if r!=3-b.count(0):continue
  den=sum(a)+sum(b); d=[u-v for u,v in zip(a,b)]
  h[r,F(sum(map(abs,d)),den)][F(abs(sum(d)),den)]+=1
ref={(r,F(k)):Counter({F(z):v//2 for z,v in c.items()}) for (r,k),c in h.items()}
assert all(v%2==0 for c in h.values() for v in c.values())
assert ref=={(r['richness'],F(r['bray_curtis'])):Counter({F(z):v for z,v in r['gradient_histogram'].items()}) for r in x['rows']}
assert x['pairs']==sum(sum(c.values()) for c in ref.values()) and x['ambiguous']==sum(len(c)>1 for c in ref.values())
print('PASS: independent integer-vector signed and absolute difference tallies, all classes')

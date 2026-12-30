from itertools import combinations
from collections import Counter
from fractions import Fraction
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MICRO-033-CODE.py')))
actual={p:(k,v,b,u) for k,v,p,b,u in m['cases']()}
for cuts in combinations(range(1,18),4):
 p=tuple(b-a for a,b in zip((0,)+cuts,cuts+(18,)))
 if p!=tuple(sorted(p)):continue
 labels=[i for i,n in enumerate(p) for _ in range(n)];b=u=0
 for t in combinations(range(18),4):
  c=sorted(Counter(labels[i] for i in t).values())
  b+=c==[2,2];u+=c==[1,3]
 assert actual.pop(p)==(sum(n*n for n in p),Fraction(b,b+u),b,u)
assert not actual and m['run']()['cases']==57
print('PASS 57 anonymous spectra via cut compositions and all 3060 indexed subsets each')

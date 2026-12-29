from math import comb
from fractions import Fraction as F
from itertools import product,combinations
from collections import defaultdict
import json
for r in json.load(open('MMM-MICRO-021-RESULTS.json')):
 N,m=r['N'],r['m']; D=comb(N,m); g=defaultdict(set); n=0
 for a,b,c in product(range(1,N),repeat=3):
  d=N-a-b-c
  if not a<=b<=c<=d:continue
  p=[a,b,c,d]; n+=1
  absence=[F(comb(N-x,m),D) for x in p]
  E=sum(1-q for q in absence)
  E2=E+2*sum(1-absence[i]-absence[j]+F(comb(N-p[i]-p[j],m),D) for i,j in combinations(range(4),2))
  g[E].add(E2-E*E)
 assert (n,len(g),sum(len(v)>1 for v in g.values()))==(r['profiles'],r['means'],r['ambiguous_means'])
 for ex in r['examples']:
  for _,var,cnt in ex['profiles']:
   E=F(ex['mean']); assert F(var) in g[E] and sum(cnt)==D
   assert sum(F((i+1)**2*c,D) for i,c in enumerate(cnt))-E**2==F(var)
print('PASS: independent inclusion-exclusion moment census, witness distributions')

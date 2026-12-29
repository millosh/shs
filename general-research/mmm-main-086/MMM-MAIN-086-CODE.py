"""Exact vertical time and small-offset curvature in ideal two-layer reflection."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict
import json
g=defaultdict(list)
for a,b in combinations(range(1,6),2):
 for h,k in product(range(1,6),repeat=2):
  # one-way down to prescribed reflector
  t=F(h,a)+F(k,b); s=h*a+k*b
  g[(h+k,t)].append((a,b,h,k,s))
amb=[(key,v) for key,v in sorted(g.items()) if len({r[-1] for r in v})>1]
key,v=max(amb,key=lambda p:len({r[-1] for r in p[1]}))
print(json.dumps({'profiles':sum(map(len,g.values())),'groups':len(g),'ambiguous_groups':len(amb),'example':{'depth':key[0],'t0':str(key[1]),'profiles':v,'curvature_one_way':[str(F(1,r[-1])) for r in v]}},indent=2))

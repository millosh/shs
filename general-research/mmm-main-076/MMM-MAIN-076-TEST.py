"""Independent dynamic state-count and analytic envelope oracle."""
import json
from collections import Counter
from math import comb
j=json.load(open('MMM-MAIN-076-RESULTS.json'))
assert j['path_count']==sum(comb(6,k)*comb(6-k,k) for k in range(4))==141
for r in j['pairs']:
 s,t=r['s'],r['t'];d=Counter({(0,None,None):1})
 for k in range(7):
  if k:
   nxt=Counter()
   for (x,a,b),n in d.items():
    for u in (-1,0,1):nxt[(x+u,a,b)]+=n
   d=nxt
  if k in (s,t):
   d=Counter({(x,x if k==s else a,x if k==t else b):n for (x,a,b),n in d.items()})
 h=Counter()
 for (x,a,b),n in d.items():
  if x==0:h[str(b-a)]+=n
 assert dict(h)==r['histogram']
 w=min(s,6-s)+min(t,6-t)
 assert (r['separate_max'],r['joint_max'])==(w,min(w,t-s))
assert j['strictly_tighter_pairs']==sum(r['joint_max']<r['separate_max'] for r in j['pairs'])
print('PASS: combinatorial path count; independent dynamic histograms; analytic joint envelope')

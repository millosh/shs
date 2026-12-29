"""Toy daily soil-water storage with fixed potential ET, overflow then ET."""
from itertools import product
from collections import defaultdict
import json
C=3; L=6; S0=0; E=1
def simulate(p):
 s=S0; q=a=0
 for rain in p:
  s+=rain; runoff=max(0,s-C); s-=runoff
  et=min(s,E); s-=et; q+=runoff; a+=et
 assert S0+sum(p)==s+q+a
 return s,q,a
groups=defaultdict(list)
for p in product(range(4),repeat=L):
 s,q,a=simulate(p)
 groups[(tuple(sorted(p)),s)].append((p,q,a))
amb=[(k,v) for k,v in sorted(groups.items()) if len({r[1] for r in v})>1]
k,v=max(amb,key=lambda pair:max(r[1] for r in pair[1])-min(r[1] for r in pair[1]))
low=min(v,key=lambda r:r[1]);high=max(v,key=lambda r:r[1])
print(json.dumps({'inputs':4**L,'groups':len(groups),'runoff_ambiguous_groups':len(amb),'max_runoff_gap':high[1]-low[1],'witness':{'rain_multiset':k[0],'final_storage':k[1],'low':low,'high':high}},indent=2))

"""Ideal spherical particles and thickness-zero random planar sections."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from collections import defaultdict
import json
def run():
 g=defaultdict(list)
 for r in combinations_with_replacement(range(1,6),4):
  s=sum(r);c=sum(v**3 for v in r)
  g[F(2*c,3*s)].append(dict(radii=r,normalized_mean_volume=str(F(c,4))))
 keys=[k for k in sorted(g) if len({z['normalized_mean_volume'] for z in g[k]})>1]
 k=F(14,3)
 return {'profiles':sum(map(len,g.values())),'classes':len(g),'ambiguous':len(keys),'rows':[dict(normalized_mean_section_area=str(k),profiles=g[k]) for k in sorted(g)],'witness':dict(normalized_mean_section_area=str(k),profiles=g[k])}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

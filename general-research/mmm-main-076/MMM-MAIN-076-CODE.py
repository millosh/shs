"""Dimensionless non-biological measurement drift fixture."""
from itertools import product,combinations
from collections import Counter
import json
def solve():
 paths=[]
 for u in product((-1,0,1),repeat=6):
  if sum(u):continue
  x=[0]
  for v in u:x.append(x[-1]+v)
  paths.append(x)
 pairs=[]
 for s,t in combinations(range(7),2):
  h=Counter(x[t]-x[s] for x in paths);a=max(abs(x[s]) for x in paths);b=max(abs(x[t]) for x in paths)
  pairs.append({'s':s,'t':t,'joint_max':max(map(abs,h)),'separate_max':a+b,'histogram':dict(sorted(h.items()))})
 return {'path_count':len(paths),'pairs':pairs,'strictly_tighter_pairs':sum(x['joint_max']<x['separate_max'] for x in pairs),'witness_pair':next(x for x in pairs if (x['s'],x['t'])==(2,4))}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

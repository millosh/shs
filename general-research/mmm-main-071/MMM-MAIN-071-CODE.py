from itertools import product
from collections import defaultdict
import json
def run():
 n=6;rows=[]
 for a,b in product(range(n+1),repeat=2):
  trace=tuple(int(x>=a)+int(x>=b) for x in range(n))
  rows.append(dict(thresholds=(a,b),aggregate=trace,history0_at_mid=int(3>=a)))
 g=defaultdict(list);h=defaultdict(list)
 for r in rows:
  g[r['aggregate']].append(r);h[(r['aggregate'],r['history0_at_mid'])].append(r)
 amb=lambda groups:sum(len(v) for v in groups.values() if len(v)>1)
 witness=next(v for v in g.values() if len(v)>1 and len({r['history0_at_mid'] for r in v})==2)
 return dict(n_models=len(rows),aggregate_classes=len(g),additional_observation_classes=len(h),aggregate_ambiguous_models=amb(g),additional_ambiguous_models=amb(h),witness=witness,rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))

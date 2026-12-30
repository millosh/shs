from itertools import product
from collections import Counter
import json
F=list(product(range(3),repeat=3));h=Counter()
for f,g in product(F,repeat=2):
 # fixed P={0}, Q={0,1}, R={2}
 if g[f[0]]==2:
  a=f[0] in (0,1);b=all(g[x]==2 for x in (0,1))
  h[f'{int(a)},{int(b)}']+=1
print(json.dumps({'map_pairs':len(F)**2,'composite_success':sum(h.values()),'contract_group_counts':dict(sorted(h.items())),'both_local_contracts':h['1,1']},indent=2))

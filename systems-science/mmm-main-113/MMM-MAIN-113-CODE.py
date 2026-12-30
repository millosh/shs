from itertools import permutations
from collections import defaultdict
def solve():
 g=defaultdict(set);rows=defaultdict(list)
 for p in permutations(range(4)):
  c=sum(i*j for i,j in enumerate(p));tail=sum(i+j>=5 for i,j in enumerate(p))
  g[c].add(tail);rows[c].append((p,tail))
 amb={c:v for c,v in g.items() if len(v)>1};k=min(amb)
 return {"pairings":24,"cross_product_classes":len(g),"tail_ambiguous_classes":len(amb),"first_ambiguous_cross_product":k,"tail_values":sorted(amb[k]),"witness_pairings":[{"permutation":list(p),"tail":t} for p,t in rows[k]]}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))

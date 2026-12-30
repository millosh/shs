"""Formal precedence constraints on abstract labels, not Serbian grammar data."""
from itertools import permutations,combinations
from collections import Counter
import json
def compute():
 p=list(permutations(range(5)));positions=[{v:i for i,v in enumerate(x)} for x in p];hist=Counter()
 for e in combinations(permutations(range(5),2),3):
  n=sum(all(pos[a]<pos[b] for a,b in e) for pos in positions);hist[n]+=1
 return {'constraint_sets':sum(hist.values()),'infeasible':hist[0],'feasible':sum(hist.values())-hist[0],'linear_extension_histogram':dict(sorted(hist.items()))}
if __name__=='__main__':print(json.dumps(compute(),indent=2,sort_keys=True))

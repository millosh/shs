"""Dimensionless independent-cell excess, not a hydrological calibration."""
from itertools import combinations_with_replacement,permutations
from collections import Counter
import json
def excess(r,c):return sum(max(0,x-y) for x,y in zip(r,c))
def compute():
 h=list(combinations_with_replacement(range(4),4)); classes=Counter(); spread=Counter(); tested=0
 for r in h:
  for c in h:
   vals=[excess(r,p) for p in sorted(set(permutations(c)))]
   tested+=len(vals); lo,hi=min(vals),max(vals)
   classes['variable' if lo<hi else 'constant']+=1;spread[hi-lo]+=1
   assert lo==excess(r,c) and hi==excess(r,c[::-1])
 witness=(0,1,2,3)
 return {'histogram_pairs':len(h)**2,'assignments':tested,'class_counts':dict(classes),'spread_histogram':dict(sorted(spread.items())),'witness_excess_histogram':dict(sorted(Counter(excess(witness,p) for p in permutations(witness)).items())),'witness_mean_model_excess':0}
if __name__=='__main__':print(json.dumps(compute(),indent=2,sort_keys=True))

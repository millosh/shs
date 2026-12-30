"""Anonymous binary marker pairing; no real cells or disease data."""
from itertools import combinations
from collections import Counter
from fractions import Fraction
import json
def compute():
 n=8;groups=Counter();extremes={};pairs=0
 for a in range(2,7):
  A=set(range(a))
  for b in range(2,7):
   values=Counter(len(A&set(B)) for B in combinations(range(n),b));pairs+=sum(values.values())
   signs={0 if n*k==a*b else 1 if n*k>a*b else -1 for k in values}
   groups['both_signs' if signs>={-1,1} else 'other']+=1
   if a==b==4:
    extremes={'overlap_counts':dict(sorted(values.items())),'opposite_perfect_signs':2,'two_sided_extreme_probability':str(Fraction(values[0]+values[4],sum(values.values())))}
 return {'n':n,'marginal_pairs':25,'pairing_assignments':pairs,'sign_classes':dict(groups),'balanced_fixture':extremes}
if __name__=='__main__': print(json.dumps(compute(),indent=2,sort_keys=True))

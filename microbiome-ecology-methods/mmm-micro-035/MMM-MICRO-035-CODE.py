"""Finite without-replacement conditional discovery; no biological data."""
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
import json
PROFILES=((8,3,1),(6,4,2),(4,4,4))
def calc(profile):
    pop=tuple(i for i,n in enumerate(profile) for _ in range(n));groups={}
    for ix in combinations(range(12),3):
        seen={pop[i] for i in ix};u=sum(n for i,n in enumerate(profile) if i not in seen)
        groups.setdefault(len(seen),Counter())[u]+=1
    return {str(k):{'samples':sum(h.values()),'unseen_mass_hist':dict(sorted(h.items())),'next_discovery_range':list(map(str,[F(min(h),9),F(max(h),9)])),'conditional_mean':str(F(sum(u*c for u,c in h.items()),9*sum(h.values())))} for k,h in sorted(groups.items())}
def main():print(json.dumps({'scope':'synthetic finite 12-label frame, sample size 3 without replacement','profiles':{str(p):calc(p) for p in PROFILES}},indent=2))
if __name__=='__main__':main()

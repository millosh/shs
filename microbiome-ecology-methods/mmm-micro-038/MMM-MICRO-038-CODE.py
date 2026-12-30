"""Finite iid anonymous compositional sampling: pair match versus majority tail."""
from itertools import combinations_with_replacement
from fractions import Fraction as F
from math import comb
from collections import defaultdict
import json
groups=defaultdict(list)
for a in combinations_with_replacement(range(1,13),4):
    if sum(a)!=12:continue
    p=[F(x,12) for x in a];s=sum(x*x for x in p)
    # A strict majority on 5 trials is unique, so disjoint events.
    q=sum(sum(comb(5,j)*x**j*(1-x)**(5-j) for j in range(3,6)) for x in p)
    groups[s].append((q,a))
rows=[]
for s,vals in sorted(groups.items()):
    lo=min(vals);hi=max(vals)
    rows.append({'pair_match':str(s),'profiles':len(vals),'min_majority_probability':str(lo[0]),'max_majority_probability':str(hi[0]),'min_profile':lo[1],'max_profile':hi[1],'spread':str(hi[0]-lo[0])})
print(json.dumps({'profiles':sum(len(vals) for vals in groups.values()),'group_count':len(rows),'ambiguous_groups':sum(F(x['spread'])>0 for x in rows),'max_spread':str(max(F(x['spread']) for x in rows)),'rows':rows},indent=2))

import json,itertools
from fractions import Fraction as F
from math import comb
# 12 anonymous units distributed among exactly four positive categories.
n=12;d=3;P=[]
for s in itertools.combinations_with_replacement(range(1,10),4):
 if sum(s)!=n:continue
 h=[1-F(comb(n-k,d),comb(n,d)) for k in s]
 P.append((s,sum(h),sum(F(k,n)*a for k,a in zip(s,h))))
rev=[(a,b) for a,b in itertools.combinations(P,2) if (a[1]-b[1])*(a[2]-b[2])<0]
ties=[(a,b) for a,b in itertools.combinations(P,2) if a[1]==b[1] and a[2]!=b[2]]
def row(x):return [list(x[0]),str(x[1]),str(x[2])]
print(json.dumps({'profiles':len(P),'pairs':len(P)*(len(P)-1)//2,'strict_opposite_rankings':len(rev),'richness_ties_different_coverage':len(ties),'first_opposite_witness':[row(x) for x in rev[0]],'all_profiles':[row(x) for x in P]},indent=2,sort_keys=True))

from itertools import combinations,combinations_with_replacement
from math import comb
from fractions import Fraction as F
import json
def tails(a,b):
    x=a+b;k=sum(a);t=sum(x)
    site=F(sum(sum(x[i] for i in idx)>=k for idx in combinations(range(6),3)),20)
    obs=F(sum(comb(t,i)*comb(24-t,12-i) for i in range(k,min(t,12)+1) if 0<=12-i<=24-t),comb(24,12))
    return site,obs
def run():
    profiles=list(combinations_with_replacement(range(5),3))
    diffs=[];less=equal=greater=0
    for a in profiles:
        for b in profiles:
            s,o=tails(a,b);diffs.append((abs(s-o),a,b,s,o))
            less+=o<s;equal+=o==s;greater+=o>s
    d,a,b,s,o=max(diffs)
    return dict(profiles=len(diffs),observation_tail_smaller=less,equal=equal,observation_tail_larger=greater,maximum_absolute_gap=str(d),witness_group_a=a,witness_group_b=b,site_tail=str(s),observation_tail=str(o),homogeneous_witness=[str(v) for v in tails((4,4,4),(0,0,0))])
if __name__=='__main__':print(json.dumps(run(),indent=2))

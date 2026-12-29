from itertools import combinations_with_replacement
from fractions import Fraction as F
import json
def deff(m,r):
    n=sum(m);return 1+r*F(sum(x*(x-1) for x in m),n)
def run():
    ms=[m for m in combinations_with_replacement(range(1,8),4) if sum(m)==16]
    cases={}
    for r in (F(0),F(1,4),F(1,2)):
        vals=[(deff(m,r),m) for m in ms];lo=min(vals);hi=max(vals)
        cases[str(r)]=dict(minimum=str(lo[0]),maximum=str(hi[0]),minimum_sizes=lo[1],maximum_sizes=hi[1],gap=str(hi[0]-lo[0]),distinct_values=len({v for v,m in vals}))
    return dict(size_profiles=len(ms),total_units=16,clusters=4,correlation_cases=cases)
if __name__=='__main__':print(json.dumps(run(),indent=2))

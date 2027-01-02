"""Exact regret fixture; abstract evidence policies only."""
from fractions import Fraction as F
import json,itertools
def solve(lo,hi):
    tables=[]
    for k in range(lo,hi+1):
        x=F(7,2); y=F(5,2)+F(3*k,8); z=min(x,y)
        tables.append((k,x-z,y-z))
    candidates={F(0),F(1)}
    for (_,a,b),(_,c,d) in itertools.combinations(tables,2):
        if b-a!=d-c:
            p=(c-a)/(b-a-d+c)
            if 0<=p<=1:candidates.add(p)
    def regret(p):return max(a+(b-a)*p for _,a,b in tables)
    p=min(candidates,key=lambda p:(regret(p),p))
    return {'range':[lo,hi],'mixed_p_second':str(p),'mixed_regret':str(regret(p)), 'pure_regret':str(min(regret(F(0)),regret(F(1)))),'minimax_cost_single':str(F(7,2)), 'minimax_cost_two':str(F(5,2)+F(3*hi,8))}
if __name__=='__main__': print(json.dumps([solve(lo,hi) for lo in range(5) for hi in range(lo,5)],indent=2))

"""Exact null distance of independent anonymous count profiles; synthetic only."""
from fractions import Fraction as F
from math import factorial
import json
PROFILES=((F(1,3),)*3,(F(1,2),F(1,4),F(1,4)),(F(3,4),F(1,8),F(1,8)))
def distribution(n,p):
    for a in range(n+1):
        for b in range(n-a+1):
            c=n-a-b
            v=(a,b,c)
            pr= F(factorial(n),factorial(a)*factorial(b)*factorial(c))
            for x,q in zip(v,p):pr*=q**x
            yield v,pr
def metrics(n,p):
    dist=list(distribution(n,p)); expected=F(0);zero=F(0);large=F(0)
    for a,pa in dist:
        for b,pb in dist:
            d=F(sum(abs(x-y) for x,y in zip(a,b)),2*n)
            w=pa*pb;expected+=w*d
            if d==0:zero+=w
            if d>=F(1,2):large+=w
    return expected,zero,large
def run():
    rows=[]
    for p in PROFILES:
        for n in (2,4,8):
            e,z,l=metrics(n,p);rows.append({'profile':list(map(str,p)),'depth':n,'mean_null_TV':str(e),'mean_decimal':round(float(e),6),'identical_probability':str(z),'probability_TV_at_least_half':str(l),'tail_decimal':round(float(l),6)})
    return {'fixtures':len(rows),'rows':rows,'ground_truth_TV':0}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

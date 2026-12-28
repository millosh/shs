"""Exact two-binary-loss joint-table enumeration; no financial recommendation."""
from itertools import product,combinations
from fractions import Fraction as F
import json
N=8
def table(a,b,q):
    p=(N-a-b+q,a-q,b-q,q)
    mean=F(a+b,N)
    second=F(a+b+2*q,N)
    return {"cells":p,"mean":mean,"variance":second-mean*mean,"any":F(a+b-q,N),"both":F(q,N)}
def run():
    hist={};pairs=0;tables=0;opposite=0
    for a,b in product(range(1,N),repeat=2):
        qs=range(max(0,a+b-N),min(a,b)+1)
        vals=[table(a,b,q) for q in qs];tables+=len(vals)
        for x,y in combinations(vals,2):
            pairs+=1
            opposite+=x["any"]>y["any"] and x["both"]<y["both"] and x["variance"]<y["variance"] and x["mean"]==y["mean"]
        hist[str(a)+","+str(b)]=len(vals)
    def display(x):return {k:str(v) if isinstance(v,F) else v for k,v in x.items()}
    return {"denominator":N,"marginal_pairs":49,"joint_tables":tables,"within_marginal_unordered_pairs":pairs,"strict_opposite_order_pairs":opposite,"table_counts":hist,"witness":[display(table(2,3,q)) for q in (0,2)]}
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))

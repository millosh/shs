"""Finite certificate-dependence fixture; no real permissions or telemetry."""
import json
from fractions import Fraction as F
def optimal(counts,available,d=4):
    total=sum(counts)
    if not total:return F(0),'none'
    opts=[(F(d),'direct')]
    for i in available:
        yes=sum(n for j,n in enumerate(counts) if j & (1<<i))
        no=tuple(n if not j & (1<<i) else 0 for j,n in enumerate(counts))
        # A verified positive route then needs one unit for target payload.
        value=1+F(yes,total)+F(total-yes,total)*optimal(no,tuple(x for x in available if x!=i),d)[0]
        opts.append((value,f'route{i+1}'))
    return min(opts)
def table():
    out=[]
    for k in range(5):
        # margins exactly 4/8 for both routes
        c=(k,4-k,4-k,k)
        v,act=optimal(c,(0,1))
        nv,na=optimal((k,0,4-k,0),(1,))
        out.append({'joint_valid_count':k,'counts_00_01_10_11':c,'optimum_cost':str(v),'first':act,'after_first_invalid_cost':str(nv),'after_first_invalid_action':na,'single_route_cost':'7/2'})
    return out
if __name__=='__main__':print(json.dumps(table(),indent=2))

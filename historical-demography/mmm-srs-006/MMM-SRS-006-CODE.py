"""SORS Statistical release G20231179 table 2 annual-average estimates, not census headcounts."""
from fractions import Fraction as F
import json
DATA={2002:(7500031,(362224,401359,441912,497864)),2022:(6664449,(314177,321409,323806,338466))}
def solve():
    years={}
    for y,(n,groups) in DATA.items():
        lo=sum(groups[:3]);hi=lo+groups[3]
        years[y]={'total':n,'groups_0_4_to_15_19':groups,'under18_count_bounds':[lo,hi],'share_bounds':[str(F(lo,n)),str(F(hi,n))],'share_percent':[round(100*lo/n,4),round(100*hi/n,4)]}
    a,b=years[2002],years[2022]
    lo=F(b['share_bounds'][0])-F(a['share_bounds'][1]);hi=F(b['share_bounds'][1])-F(a['share_bounds'][0])
    return {'years':years,'change_percentage_point_bounds':[round(100*float(lo),4),round(100*float(hi),4)],'change_sign_identified':lo>0 or hi<0}
if __name__=='__main__':print(json.dumps(solve(),indent=2))

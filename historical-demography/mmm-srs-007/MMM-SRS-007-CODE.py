"""Official private-household aggregate table, conditional conventional rounding."""
from fractions import Fraction as F
import json,math
DATA={2011:(2487886,555467,F(288,100)),2022:(2589344,773945,F(255,100))}
def run():
 rows={}
 for year,(h,s,m) in DATA.items():
    low=math.ceil(h*(m-F(1,200)));high=math.ceil(h*(m+F(1,200)))-1
    rows[year]={'households':h,'singleton_households':s,'mean_reported':str(m),'implied_member_count_bounds':[low,high],'household_singleton_percent':round(100*s/h,6),'member_singleton_percent_bounds':[round(100*s/high,6),round(100*s/low,6)]}
 a,b=rows[2011],rows[2022]
 a0,a1=a['implied_member_count_bounds'];b0,b1=b['implied_member_count_bounds']
 lo=100*(F(b['singleton_households'],b1)-F(a['singleton_households'],a0));hi=100*(F(b['singleton_households'],b0)-F(a['singleton_households'],a1))
 return {'years':rows,'change_pp_bounds':[round(float(lo),6),round(float(hi),6)],'positive_change_certified':lo>0}
if __name__=='__main__':print(json.dumps(run(),indent=2))

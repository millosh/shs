"""Published split marginal date intervals, conditional interval arithmetic."""
from fractions import Fraction as F
import json
def solve():
 # BCE values expressed older to younger; source reported probabilities in tenths percent.
 start=(4742,4678);ends=[(4705,4648,621),(4641,4634,61)]
 intervals=[]
 for old,new,m in ends:
  low=max(0,start[1]-old);high=start[0]-new
  intervals.append({'end_interval_BCE':[old,new],'end_mass_tenths_percent':m,'duration_if_ordered':[low,high]})
 jointlo=max(0,683+sum(x[2] for x in ends)-1000);jointhi=min(683,sum(x[2] for x in ends))
 return {'start_interval_BCE':start,'start_mass_tenths_percent':683,'end_components':intervals,'gap_length_years':ends[0][1]-ends[1][0],'hull_span':ends[0][0]-ends[1][1],'union_span':sum(x[0]-x[1] for x in ends),'conditional_joint_mass_bounds_tenths_percent':[jointlo,jointhi]}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

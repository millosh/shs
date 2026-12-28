"""Rounded rectangle digital area bounds, exact rational pi brackets."""
from fractions import Fraction as F
import json
PI_LO,PI_HI=F(333,106),F(355,113)
def estimate(w,h,r):
 if 2*r>min(w,h):return {'feasible':False}
 losslo=(4-PI_HI)*r*r; losshi=(4-PI_LO)*r*r
 return {'feasible':True,'area_loss_mm2_bracket':[str(losslo),str(losshi)],'relative_loss_percent_bracket':[str(100*losslo/(w*h)),str(100*losshi/(w*h))],
         'relative_loss_percent_decimal':[round(float(100*losslo/(w*h)),6),round(float(100*losshi/(w*h)),6)]}
def run():
 r=F(2,5)
 return {'assumed_radius_mm':str(r),'cases':[{'width_mm':str(w),'height_mm':str(h),**estimate(w,h,r)} for w,h in [(F(8),F(4)),(F(4),F(2)),(F(2),F(1)),(F(1),F(1,2))]],'model':'nominal rounded rectangle only, no process prediction'}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

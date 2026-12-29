"""Nominal planar cutout clearance under stipulated bounded errors; no physical predictions."""
from fractions import Fraction as F
import json
def bounds(d,r,e,b):
    return d-2*r-2*b, d-2*r-2*b-2*e
def run():
    rows=[]
    for scale in [F(1),F(1,2),F(1,4),F(1,8)]:
        d=4*scale;r=F(3,2)*scale;g=d-2*r
        common,ind=bounds(d,r,F(1,10),F(1,20))
        rows.append({'scale':str(scale),'distance_mm':str(d),'radius_mm':str(r),'nominal_gap_mm':str(g),'common_center_shift_lower_mm':str(common),'independent_shift_lower_mm':str(ind),'independent_geometric_separation_guaranteed':ind>0})
    return {'position_bound_mm':'1/10','radius_increase_bound_mm':'1/20','cases':rows}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

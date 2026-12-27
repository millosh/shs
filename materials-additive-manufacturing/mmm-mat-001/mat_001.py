"""Geometric feasibility bound for an unfabricated passive square frame."""
from fractions import Fraction as F
import json
W=F('0.45'); L0=F(20); T0=F('1.8'); H=F(2); AP=F(2)
def vol(l,t):return H*(l*l-(l-2*t)**2)
def run():
    rows=[]
    for k in (1,2,3,4):
      t=k*W
      # uniform in-plane scale: t >= k*w and opening >= AP
      s=max(t/T0,AP/(L0-2*T0))
      lu=L0*s;tu=T0*s
      lf=2*t+AP
      rows.append({'perimeters':k,'wall_mm':str(t),'minimum_uniform_outer_mm':str(lu),'uniform_wall_mm':str(tu),
        'minimum_wall_preserving_outer_mm':str(lf),'uniform_volume_mm3':str(vol(lu,tu)),'wall_preserving_volume_mm3':str(vol(lf,t)),
        'wall_preserving_volume_fraction':str(vol(lf,t)/vol(L0,T0))})
    return {'classification':'unprinted planar geometry, not measured printability or cost','reference_extrusion_width_mm':str(W),'baseline_outer_mm':str(L0),'baseline_wall_mm':str(T0),'fixed_height_mm':str(H),'stipulated_aperture_min_mm':str(AP),'baseline_volume_mm3':str(vol(L0,T0)),'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

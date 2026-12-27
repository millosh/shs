"""Diameter tolerance stack, ideal benign passive geometry; not print data."""
from fractions import Fraction as F
import json
def run():
    rows=[]
    for err in map(F,('0.05','0.10','0.20')):
      for scale in (F(1),F(1,2),F(1,4)):
        diameter=8*scale;uniform=F('0.6')*scale;fixed=F('0.3')
        rows.append(dict(per_part_error_mm=str(err),pin_diameter_mm=str(diameter),scaled_gap_mm=str(uniform),uniform_min_gap_mm=str(uniform-2*err),fixed_min_gap_mm=str(fixed-2*err),required_gap_mm=str(F('0.1')+2*err),uniform_meets_target=uniform-2*err>=F('0.1'),fixed_meets_target=fixed-2*err>=F('0.1'),required_gap_fraction=str((F('0.1')+2*err)/diameter)))
    return dict(rows=rows,target_minimum_diametral_clearance_mm='0.1',error_model='independent sign choices, bounded diametral deviation, worst case')
if __name__=='__main__':print(json.dumps(run(),indent=2))

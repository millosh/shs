"""Nominal decorative alignment: angle plus translation, no manufacturing prediction."""
from fractions import Fraction as F
import json
def run():
    rows=[]
    for L in map(F,('8','4','2','1','1/2')):
        rot=L/10;shift=F(1,10);bound=rot+shift;criterion=3*L/20
        rows.append({'lever_mm':str(L),'rotation_displacement_mm':str(rot),'translation_bound_mm':str(shift),'combined_bound_mm':str(bound),'relative_bound':str(bound/L),'illustrative_criterion_mm':str(criterion),'passes_assumed_geometric_criterion':bound<=criterion})
    return {'cos_angle_bound':'199/200','translation_bound_mm':'1/10','relative_criterion':'3/20','results':rows,'minimum_nominal_length_for_criterion_mm':'2'}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

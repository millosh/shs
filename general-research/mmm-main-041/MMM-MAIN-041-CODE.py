"""Two-channel synthetic observation evidence; no people or psychological inference."""
from itertools import product
from fractions import Fraction as F
import json
def values(report):
    return [F(sum(c[2:])-sum(c[:2]),2) for c in product(*[(0,1) if x is None else (x,) for x in report])]
def run():
    n=0;both=0;point=0
    for report in product((0,1,None),repeat=4):
        v=values(report);n+=1;both+=min(v)<0<max(v);point+=min(v)==max(v)
    v=values((0,None,0,None))
    return {'report_patterns':n,'both_signs_possible':both,'point_identified':point,'example_report':[0,None,0,None],'example_completions':len(v),'example_possible_contrasts':sorted(map(str,set(v))),'example_zero_imputation_contrast':'0'}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

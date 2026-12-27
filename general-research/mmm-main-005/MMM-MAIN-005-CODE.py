"""Disjoint prediction intervals for two stipulated power-law models."""
from fractions import Fraction as F
import json
def run():
    rows=[]
    for d in (1,2,4,8):
        p,q=F(1,d),F(1,d*d);gap=p-q
        rows.append(dict(distance=d,model_1=str(p),model_2=str(q),gap=str(gap),strict_epsilon_threshold=str(gap/2),separable_at_epsilon_1_16=gap>F(1,8)))
    return dict(rows=rows,assumptions=['normalized fixed amplitude','absolute bounded error','exact distances','two fixed exponents'])
if __name__=='__main__':print(json.dumps(run(),indent=2))

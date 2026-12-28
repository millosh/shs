"""Dimensionless two-step reversible linear toy; no real biomolecules/data."""
from fractions import Fraction as F
import json
def state(k1,k2):
    if k1<=0 or k2<=0: raise ValueError("positive coefficients required")
    x=k1/(k1+k2); j=k2*x
    return x,j,k2/(k1+k2),k1/(k1+k2)
def main():
    rows=[]
    for k1 in (F(5,4),F(3,2),F(2),F(3),F(5)):
        k2=k1/(k1-1)
        x,j,c1,c2=state(k1,k2)
        rows.append(dict(zip(("k1","k2","internal_x","net_flux","control1","control2"),map(str,(k1,k2,x,j,c1,c2)))))
    return {"scope":"synthetic mathematical states, not real enzymes, intervention or biological data",
            "fixed_boundary_values":["1","0"],"rows":rows,"identical_flux":"1",
            "control1_range":[str(min(F(r["control1"]) for r in rows)),str(max(F(r["control1"]) for r in rows))]}
if __name__=="__main__": print(json.dumps(main(),indent=2,sort_keys=True))

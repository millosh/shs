"""Conditional occupancy bounds for hypothetical equal-lifetime structures."""
from fractions import Fraction
from math import ceil
import json
def solve():
    rows=[]
    for h in (600,800):
        for l in (20,40):
            k=h//l;N=700
            q,b=divmod(N,k)
            balanced=[q+1]*b+[q]*(k-b)
            rows.append({'horizon_years':h,'stipulated_lifetime':l,'slots':k,'mean_concurrency':str(Fraction(N*l,h)),'minimum_peak':ceil(Fraction(N*l,h)),'maximum_peak':N,'balanced_counts':balanced,'clustered_counts':[N]+[0]*(k-1)})
    return {'source_approximate_structures':700,'source_nominal_phase_bounds_BC':[5300,4700,4500],'cases':rows}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))

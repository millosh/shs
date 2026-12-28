"""Ideal one-dimensional dimensional stack; not print measurements."""
from fractions import Fraction as F
from math import comb
import json
def metrics(n,t,b):
    # Sequential n errors versus two positional errors referred to a common datum.
    seq_pass=sum(comb(n,k) for k in range(n+1) if abs((2*k-n)*t)<=b)/F(2**n)
    datum_pass=sum(comb(2,k) for k in range(3) if abs((2*k-2)*t)<=b)/F(4)
    return (n*t,2*t,n*t*t,2*t*t,seq_pass,datum_pass)
def main():
    t=F(1,10);b=F(1,5)
    rows=[]
    for n in [2,3,5,8]:
        a,d,v,w,p,q=metrics(n,t,b)
        rows.append(dict(zip(['n','nominal_segment_mm','sequential_bound_mm','shared_datum_bound_mm','sequential_variance_mm2','shared_datum_variance_mm2','sequential_pass_fraction','shared_datum_pass_fraction'],[n,'2',*map(str,[a,d,v,w,p,q])])))
    return {'classification':'modeled one-dimensional independent two-point errors; not actual print performance','stipulated_error_mm':str(t),'stipulated_acceptance_mm':str(b),'rows':rows}
if __name__=='__main__':print(json.dumps(main(),indent=2))

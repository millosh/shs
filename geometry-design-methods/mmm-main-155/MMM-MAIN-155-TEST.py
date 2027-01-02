from fractions import Fraction as F
from math import factorial
import json,subprocess,sys
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-155-CODE.py']))
# Independent finite power-series rational interval; t<=3, first omitted n=25.
def cosh_minus_one_bounds(u):
    a=sum(u**(2*j)/factorial(2*j) for j in range(1,25))
    next=u**50/factorial(50)
    # Subsequent term ratio <= 9/(51*52), then decays.
    return a,a+next/(1-F(9,51*52))
for row in r:
    t=F(row['t']);lo,hi=cosh_minus_one_bounds(t);bounds=[]
    for i,reported in enumerate(row['gaps']):
        x=F(i,10);p,q=cosh_minus_one_bounds(t*x)
        a=x*x-q/lo;b=x*x-p/hi;bounds.append((a,b))
        z=F(reported);eps=F(1,10**18)
        assert a-eps<=z<=b+eps
        if 0<i<10:assert a>0
    j=int(F(row['max_grid_x'])*10)
    assert all(bounds[j][0]>b for i,(a,b) in enumerate(bounds) if i!=j)
    assert abs(F(row['max_grid_gap'])-F(row['gaps'][j]))<=F(1,10**18)
    a=sum(x for x,y in bounds)/11;b=sum(y for x,y in bounds)/11
    assert a-eps<=F(row['mean_grid_gap'])<=b+eps
print('PASS: rational truncated-series tail bounds, 44 curve points, strict interior inequality and maximum/mean checks.')

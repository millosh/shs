from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRL-021-CODE.py')));r=m['run']()
with localcontext() as c:
    c.prec=45
    for name,tot in zip(m['rows'],r['integer_distance_totals']):
        for (n,s),t in zip(m['rows'][name],tot):
            ds=D(s);q=D(1).scaleb(ds.as_tuple().exponent)
            good=[k for k in range(max(0,t-3),t+4) if (D(k)/n).quantize(q)==ds]
            assert good==[t]
a,b=m['rows'].values();u,v=r['integer_distance_totals']
p=lambda ns,ts:F(sum(ts),sum(n for n,s in ns))
cross=lambda ns,ts,other:sum(F(n,sum(x for x,s in ns))*F(t,k) for (n,_),t,(k,_) in zip(ns,ts,other))
within=(p(a,u)-cross(a,v,b)+cross(b,u,a)-p(b,v))/2
mix=(p(a,u)-cross(b,u,a)+cross(a,v,b)-p(b,v))/2
assert [str(within),str(mix)]==r['exact_components']
print('PASS decimal rounding reconstruction and two counterfactual paths')

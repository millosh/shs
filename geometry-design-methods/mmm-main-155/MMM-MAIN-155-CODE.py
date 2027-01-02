"""Abstract normalized curve comparison, no physical design or structural calculation."""
from decimal import Decimal as D,localcontext
import json
def cosh(t):return (t.exp()+(-t).exp())/2
with localcontext() as ctx:
    ctx.prec=60
    rows=[]
    for t in map(D,['0.5','1','2','3']):
        gaps=[]
        for i in range(11):
            x=D(i)/10
            c=(cosh(t*x)-1)/(cosh(t)-1)
            gap=x*x-c;gaps.append(gap)
        j=max(range(11),key=lambda i:gaps[i])
        rows.append({'t':str(t),'gaps':[str(x.quantize(D('1e-18'))) for x in gaps],'max_grid_x':str(D(j)/10),'max_grid_gap':str(gaps[j].quantize(D('1e-18'))),'mean_grid_gap':str((sum(gaps)/11).quantize(D('1e-18')))})
    print(json.dumps(rows,indent=2))

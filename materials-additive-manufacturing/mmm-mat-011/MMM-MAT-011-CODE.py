"""Ideal cuboid orientation feasibility; no printer commands or ratings."""
from itertools import product
import json
DIMS=[(4,6,10),(6,8,12),(8,8,15),(4,4,4),(3,4,5),(4,5,5)]
def run():
    fixtures=[];tot=0;bad=0;both=0;one=0;two=0;three=0
    for d,s,p in product(DIMS,(1,2,4),(1,2,3)):
        a=tuple(v*s for v in d)
        points=[(a[(i+1)%3]*a[(i+2)%3],(a[i]+p-1)//p) for i in range(3)]
        uniq=set(points);front={x for x in uniq if not any(y!=x and y[0]<=x[0] and y[1]<=x[1] for y in uniq)}
        one+=len(front)==1;two+=len(front)==2;three+=len(front)==3
        rows=[]
        for area,layer in product(sorted({x[0] for x in points}),sorted({x[1] for x in points})):
            yes=any(x<=area and y<=layer for x,y in points)
            tot+=1;bad+=not yes;both+=yes
            rows.append([area,layer,yes])
        fixtures.append({"dims":a,"pitch":p,"points":points,"pareto":sorted(front),"budgets":rows})
    return {"fixtures":len(fixtures),"budget_pairs":tot,"joint_infeasible_despite_separate_feasibility":bad,"joint_feasible":both,"pareto_counts":{"one":one,"two":two,"three":three},"rows":fixtures}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))

"""Exact finite value-of-information example; no empirical inputs."""
from fractions import Fraction as F
import json

def values(p,q,c):
    # p=probability of favorable payoff; q=symmetric diagnostic accuracy
    before=max(F(0),6*p-4*(1-p))
    positive=6*p*q-4*(1-p)*(1-q)
    negative=6*p*(1-q)-4*(1-p)*q
    informed=max(F(0),positive)+max(F(0),negative)
    return before,informed,informed-before,informed-before-c

def main():
    rows=[]
    for p in map(F,['1/10','1/4','2/5','1/2','3/4','9/10']):
        for q in map(F,['1/2','3/5','3/4','9/10','1']):
            for c in map(F,['0','1/4','1','2']):
                a,b,v,n=values(p,q,c)
                rows.append((p,q,c,a,b,v,n))
    p,q,c=F(2,5),F(3,4),F(1,4)
    a,b,v,n=values(p,q,c)
    return {'classification':'finite stipulated utility model, no estimated parameters','cells':len(rows),
            'strictly_beneficial':sum(r[-1]>0 for r in rows),'ties':sum(r[-1]==0 for r in rows),
            'strictly_costly':sum(r[-1]<0 for r in rows),
            'maximum_gross_information_value':str(max(r[-2] for r in rows)),
            'example':dict(zip(['p','q','c','immediate','informed_before_cost','gross_value','net_gain'],map(str,[p,q,c,a,b,v,n]))),
            'all_cells':[list(map(str,r)) for r in rows]}
if __name__=='__main__':print(json.dumps(main(),indent=2))

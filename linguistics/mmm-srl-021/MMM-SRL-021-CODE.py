from fractions import Fraction as F
from math import ceil,floor
import json
rows={'SET':[(750,'8.972'),(1314,'5.66742770167428')],'ParCoLab':[(1165,'8.14334763948498'),(791,'4.1921618204804')]}
def bounds(n,s):
    x=F(s);e=F(1,2*10**len(s.split('.')[1]))
    return ceil(n*(x-e)),floor(n*(x+e))
def run():
    a,b=[[ (n,bounds(n,s)) for n,s in v] for v in rows.values()]
    assert all(lo==hi for n,(lo,hi) in a+b)
    totals=[[lo for n,(lo,hi) in v] for v in (a,b)]
    w=[[F(n,sum(x for x,_ in v)) for n,_ in v] for v in (a,b)]
    ms=[[F(lo,n) for n,(lo,hi) in v] for v in (a,b)]
    pool=[sum(x*y for x,y in zip(wi,mi)) for wi,mi in zip(w,ms)]
    macro=[sum(v)/2 for v in ms]
    within=sum((w[0][j]+w[1][j])*(ms[0][j]-ms[1][j])/2 for j in range(2))
    mix=sum((ms[0][j]+ms[1][j])*(w[0][j]-w[1][j])/2 for j in range(2))
    assert within+mix==pool[0]-pool[1]
    return {'relations':['advcl','ccomp'],'rows':rows,'integer_distance_totals':totals,'pooled':list(map(float,pool)),'equal_relation':list(map(float,macro)),'pooled_diff':float(pool[0]-pool[1]),'within_component':float(within),'mix_component':float(mix),'exact_components':[str(within),str(mix)]}
if __name__=='__main__':print(json.dumps(run(),indent=2))

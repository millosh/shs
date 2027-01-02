"""Finite-horizon calibration stopping, abstract cost units and stipulated prior only."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import json
K=range(5);S=F(7,2);T=lambda k:F(5,2)+F(3*k,8);H=6
prior=[F(1,5)]*5
def weights(n,h):
    return [p*F(k,4)**h*F(4-k,4)**(n-h) for k,p in zip(K,prior)]
def cost(w):
    m=sum(w);return min(S*m,sum(x*T(k) for k,x in zip(K,w)))/m
def solve(c):
    @lru_cache(None)
    def v(n,h):
        w=weights(n,h);m=sum(w)
        if not m:return F(0),F(0),'unreachable'
        stop=cost(w)
        if n==H:return stop,F(0),'S' if S<=sum(x*T(k) for k,x in zip(K,w))/m else 'T'
        p=sum(w[k]*F(k,4) for k in K)/m
        va,na,_=v(n+1,h);vb,nb,_=v(n+1,h+1)
        go=c+(1-p)*va+p*vb
        if stop<=go:return stop,F(0),'S' if S<=sum(x*T(k) for k,x in zip(K,w))/m else 'T'
        return go,1+(1-p)*na+p*nb,'continue'
    a,b,_=v(0,0)
    fixed=[]
    for n in range(H+1):
        z=sum(comb(n,h)*sum(w)*cost(w) for h in range(n+1) if sum(w:=weights(n,h)))
        fixed.append(z+c*n)
    j=min(range(H+1),key=lambda n:(fixed[n],n))
    return {'charge':str(c),'optimal_adaptive_cost':str(a),'expected_draws':str(b),'best_fixed_n':j,'best_fixed_cost':str(fixed[j]),'adaptive_gain':str(fixed[j]-a),'rules':[{'n':n,'h':h,'action':v(n,h)[2]} for n in range(H+1) for h in range(n+1)]}
if __name__=='__main__':
    print(json.dumps({'horizon':H,'rows':[solve(c) for c in map(F,['0','1/128','1/64','1/32','1/24','1/16','1/8'])]},indent=2))

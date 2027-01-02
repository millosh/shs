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

def risk(k,rule,n=0,h=0):
    action=rule[n,h]
    if action!='continue':return S if action=='S' else T(k)
    p=F(k,4)
    return F(1,32)+(1-p)*risk(k,rule,n+1,h)+p*risk(k,rule,n+1,h+1)
c=F(1,32)
a=solve(c)
r={(x['n'],x['h']):x['action'] for x in a['rules']}
fixed={(0,0):'continue'}
for h in (0,1):
    w=weights(1,h);fixed[1,h]='S' if S*sum(w)<=sum(x*T(k) for k,x in zip(K,w)) else 'T'
ar=[risk(k,r) for k in K];fr=[risk(k,fixed) for k in K]
d=[f-a for a,f in zip(ar,fr)];mean=sum(d)/5
# move probability away from maximum advantage toward minimum; exact while room.
span=max(d)-min(d);radius=mean/span
assert 0<=radius<=F(1,5)
p=prior[:];p[d.index(max(d))]-=radius;p[d.index(min(d))]+=radius
assert sum(a*b for a,b in zip(p,d))==0
print(json.dumps({'charge':str(c),'adaptive_world_risks':list(map(str,ar)),'fixed_one_world_risks':list(map(str,fr)),'advantage_by_world':list(map(str,d)),'uniform_advantage':str(mean),'span':str(span),'TV_break_even_radius':str(radius),'break_even_prior':list(map(str,p)),'policy':a['rules'],'fixed_rule':[{ 'n':n,'h':h,'action':v} for (n,h),v in fixed.items()]},indent=2))

"""Exact Bayesian value of information in an abstract five-state model."""
from fractions import Fraction as F
from math import comb
import json
S=F(7,2)
T=lambda k:F(5,2)+F(3*k,8)
states=range(5)
prior=F(1,5)
base=min(S,sum(prior*T(k) for k in states))
perfect=sum(prior*min(S,T(k)) for k in states)
def calc(n):
    exp=F(0); rules=[]
    for h in range(n+1):
        weights=[prior*comb(n,h)*F(k,4)**h*F(4-k,4)**(n-h) for k in states]
        mass=sum(weights)
        s=mass*S;t=sum(w*T(k) for w,k in zip(weights,states))
        exp+=min(s,t)
        if mass:rules.append({'concordant':h,'predictive_mass':str(mass),'posterior_mean_k':str(sum(w*k for w,k in zip(weights,states))/mass),'choice':'T' if t<s else 'S' if t>s else 'tie'})
    return {'n':n,'expected_min_cost':str(exp),'evsi':str(base-exp),'break_even_charge_per_draw':str((base-exp)/n) if n else None,'rules':rules}
if __name__=='__main__':
    print(json.dumps({'prior_min_cost':str(base),'perfect_information_cost':str(perfect),'evpi':str(base-perfect),'rows':[calc(n) for n in range(7)]},indent=2))

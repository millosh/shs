"""Two frozen rules, uncertain prior, randomised selection only; exact arithmetic."""
from fractions import Fraction as F
import json
d=[F(x,64) for x in [0,7,3,-3,-2]]
mu=sum(d)/5; span=max(d)-min(d); out=[]
for i in range(5):
 r=F(i,20); lo=mu-r*span;hi=mu+r*span
 L=max(-lo,0);U=max(hi,0)
 # regret versus better of these same two frozen policies
 x=U/(L+U) if L+U else F(0)
 v=max(x*L,(1-x)*U)
 out.append(dict(radius=str(r),min_gain=str(lo),max_gain=str(hi),
                 adaptive_probability=str(x),mixed_regret=str(v),best_pure_regret=str(min(L,U))))
print(json.dumps({'conditional_gains':list(map(str,d)),'rows':out},indent=2))

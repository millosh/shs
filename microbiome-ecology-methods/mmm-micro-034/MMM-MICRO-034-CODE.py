from math import comb
from fractions import Fraction as F
import json
def C(n,k):return comb(n,k) if 0<=k<=n else 0
def cases():
 for a in range(1,11):
  for b in range(a,11):
   c=12-a-b
   if c<b:continue
   t=(a,b,c)
   q=[F(C(12-x,3),C(12,3)) for x in t]
   ind=sum((1-p)**2 for p in q)
   dis=sum(1-2*p+F(C(12-x,6),C(12,6)) for x,p in zip(t,q))
   yield t,ind,dis
def run():
 a=list(cases());g=[(t,str(i),str(d),str(i-d)) for t,i,d in a]
 return dict(cases=len(a),strict_gap_count=sum(i>d for _,i,d in a),gap_min=str(min(i-d for _,i,d in a)),gap_max=str(max(i-d for _,i,d in a)),profiles=g)
if __name__=='__main__':print(json.dumps(run(),indent=2))

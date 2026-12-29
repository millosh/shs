"""Two-lump linear passive thermal chain, exact unit-step outlet deficit."""
from itertools import permutations
from fractions import Fraction as F
import json
def run():
 rows=[]
 for a,b,c in permutations((1,2,4)):
  for u,v in permutations((1,2)):
   s=a+b+c
   g,h,j=F(1,a),F(1,b),F(1,c)
   x,y=F(b+c,s),F(c,s)
   # integrate G*(x_inf-x) = C*x_inf
   det=(g+h)*(h+j)-h*h
   I2=(h*u*x+(g+h)*v*y)/det
   deficit=j*I2
   rows.append(dict(R=[a,b,c],C=[u,v],steady=str(F(1,s)),integrated_deficit=str(deficit),normalized_delay=str(deficit*s)))
 return {'rows':rows,'minimum_delay':str(min(F(x['normalized_delay']) for x in rows)),'maximum_delay':str(max(F(x['normalized_delay']) for x in rows))}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

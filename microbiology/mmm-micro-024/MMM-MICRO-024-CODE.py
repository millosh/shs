from fractions import Fraction as F
from math import factorial
from collections import Counter
import json
def compositions(n):
 for a in range(n+1):
  for b in range(n-a+1):yield (a,b,n-a-b)
def case(p,n):
 C=sum(x*x for x in p);eu=ep=mu=mp=mass=F(0)
 for c in compositions(n):
  w=F(factorial(n))
  for i,x in enumerate(c):w=w*p[i]**x/factorial(x)
  u=F(sum(x*(x-1) for x in c),n*(n-1));v=F(sum(x*x for x in c),n*n)
  mass+=w;eu+=w*u;ep+=w*v;mu+=w*(u-C)**2;mp+=w*(v-C)**2
 assert mass==1 and eu==C and ep==C+(1-C)/n
 return C,mu,mp
def run():
 counts=Counter();w={}
 for p0 in compositions(6):
  p=tuple(F(x,6) for x in p0)
  for n in range(2,7):
   c,u,v=case(p,n);k='unbiased' if u<v else 'plugin' if v<u else 'tie'
   counts[k]+=1;w.setdefault(k,[p0,n,str(c),str(u),str(v)])
 return {'cases':140,'mse_winners':dict(counts),'witnesses':w}
if __name__=='__main__': print(json.dumps(run(),sort_keys=True,indent=2))

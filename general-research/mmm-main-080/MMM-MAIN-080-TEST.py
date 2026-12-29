"""Independent integer weight polynomial computation, exact acceptance-set check."""
import json
from math import comb
from fractions import Fraction as F
j=json.load(open('MMM-MAIN-080-RESULTS.json'))
def weights(n,a,b):
 v=[1]
 for _ in range(n):
  w=[0]*(len(v)+1)
  for i,c in enumerate(v):w[i]+=b*c;w[i+1]+=a*c
  v=w
 return v
for n in (4,8,12):
 for k,interval in enumerate(j['intervals_count_scale'][str(n)]):
  d=weights(n,k,n-k);assert sum(d)==n**n
  q=[]
  for qn in (1,19):
   q.append(next(i for i in range(n+1) if 20*sum(d[:i+1])>=qn*n**n))
  assert q==interval
for r in j['rows']:
 n=r['n'];p=F(r['p']);a,b=p.numerator,p.denominator;d=weights(n,a,b-a);den=b**n
 boot=sum(d[k] for k,(l,u) in enumerate(j['intervals_count_scale'][str(n)]) if l*b<=a*n<=u*b)
 exact=sum(d[k] for k in range(n+1) if 20*sum(d[:k+1])>=den and 20*sum(d[k:])>=den)
 assert F(boot,den)==F(r['bootstrap_coverage']) and F(exact,den)==F(r['equal_tail_membership_coverage'])>=F(9,10)
assert len(j['rows'])==57 and j['below_nominal']==sum(F(r['bootstrap_coverage'])<F(9,10) for r in j['rows'])
print('PASS: polynomial integer quantiles; all 57 coverage pairs; exact-tail lower bound')

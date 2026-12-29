"""Exact finite coverage comparison for anonymous Bernoulli samples."""
from math import comb
from fractions import Fraction as F
import json
N=(4,8,12);P=[F(i,20) for i in range(1,20)];alpha=F(1,20)
def pmf(n,p):return [F(comb(n,k))*p**k*(1-p)**(n-k) for k in range(n+1)]
def quantile(xs,q):return next(i for i in range(len(xs)) if sum(xs[:i+1])>=q)
def solve():
 rows=[];intervals={}
 for n in N:
  iv=[(quantile(pmf(n,F(k,n)),alpha),quantile(pmf(n,F(k,n)),1-alpha)) for k in range(n+1)]
  intervals[str(n)]=iv
  for p in P:
   d=pmf(n,p);boot=sum(d[k] for k,(l,u) in enumerate(iv) if F(l,n)<=p<=F(u,n))
   exact=sum(d[k] for k in range(n+1) if sum(d[:k+1])>=alpha and sum(d[k:])>=alpha)
   rows.append({'n':n,'p':str(p),'bootstrap_coverage':str(boot),'equal_tail_membership_coverage':str(exact)})
 return {'quantile_definition':'first cumulative mass >= q; inclusive endpoints','nominal':str(1-2*alpha),'rows':rows,'intervals_count_scale':intervals,'minimum_by_n':{str(n):str(min(F(r['bootstrap_coverage']) for r in rows if r['n']==n)) for n in N},'below_nominal':sum(F(r['bootstrap_coverage'])<1-2*alpha for r in rows)}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

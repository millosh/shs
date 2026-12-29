import runpy,itertools
from fractions import Fraction as F
from collections import Counter
m=runpy.run_path('MMM-MICRO-024-CODE.py');R=m['run']();wins=Counter()
for a,b in itertools.product(range(7),repeat=2):
 if a+b>6:continue
 p=[F(a,6),F(b,6),F(6-a-b,6)];c=sum(x*x for x in p)
 for n in range(2,7):
  eu=ep=mu=mp=mass=F(0)
  for seq in itertools.product(range(3),repeat=n):
   w=F(1)
   for i in seq:w*=p[i]
   u=F(sum(seq[i]==seq[j] for i in range(n) for j in range(i)),n*(n-1)//2)
   v=F(sum(i==j for i in seq for j in seq),n*n)
   mass+=w;eu+=w*u;ep+=w*v;mu+=w*(u-c)**2;mp+=w*(v-c)**2
  assert mass==1 and eu==c and ep==c+(1-c)/n and (c,mu,mp)==m['case'](p,n)
  wins['unbiased' if mu<mp else 'plugin' if mp<mu else 'tie']+=1
assert wins==R['mse_winners']
print('PASS: ordered draw oracle checks exact probability, means and MSE of 140 fixtures.')

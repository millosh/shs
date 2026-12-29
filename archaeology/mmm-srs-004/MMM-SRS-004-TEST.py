import runpy,itertools
from fractions import Fraction as F
from collections import Counter
m=runpy.run_path('MMM-SRS-004-CODE.py');R=m['run']();C={True:Counter(),False:Counter()};loss=0
for g,i,j in itertools.product(range(-600,601,50),range(5),range(5)):
 a,b=F(i,4),F(j,4); statuses=[]
 for shared in (True,False):
  v=[g-r*a+s*b for r,s in itertools.product((475,615),repeat=2) if not shared or r==s]
  assert (min(v),max(v))==m['bounds'](g,a,b,shared)
  k='positive' if all(x>0 for x in v) else 'negative' if all(x<0 for x in v) else 'uncertain';C[shared][k]+=1;statuses.append(k)
 assert not(statuses[0]=='uncertain' and statuses[1]!='uncertain')
 loss+=statuses[0]!='uncertain' and statuses[1]=='uncertain'
assert C[True]==R['counts']['common'] and C[False]==R['counts']['independent'] and loss==R['loss_under_independent_bounds']
print('PASS: independent corner enumeration and sign-set classification for all 625 cases.')

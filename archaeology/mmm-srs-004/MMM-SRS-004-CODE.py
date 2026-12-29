from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
def status(lo,hi):return 'positive' if lo>0 else 'negative' if hi<0 else 'uncertain'
def bounds(g,a,b,shared):
 if shared:
  x,y=g-475*(a-b),g-615*(a-b);return min(x,y),max(x,y)
 return g-615*a+475*b,g-475*a+615*b
def run():
 C={k:Counter() for k in ('common','independent')};loss=0;witness=None
 for g,a,b in product(range(-600,601,50),map(lambda i:F(i,4),range(5)),map(lambda i:F(i,4),range(5))):
  x,y=bounds(g,a,b,True),bounds(g,a,b,False);s,t=status(*x),status(*y)
  C['common'][s]+=1;C['independent'][t]+=1
  if s!='uncertain' and t=='uncertain':
   loss+=1
   if witness is None:witness=[g,str(a),str(b),list(map(str,x)),list(map(str,y))]
 return {'cases':625,'counts':C,'loss_under_independent_bounds':loss,'witness':witness}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

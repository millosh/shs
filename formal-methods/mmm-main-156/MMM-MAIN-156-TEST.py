import json,subprocess,sys,itertools
from fractions import Fraction as F
d=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-156-CODE.py']))
def check(rules,k):
 p=F(k,4);z=F(0);tot=F(0)
 for bits in itertools.product((0,1),repeat=6):
  weight=p**sum(bits)*(1-p)**(6-sum(bits))
  for n in range(7):
   action=rules[n,sum(bits[:n])]
   if action!='continue':
    tot+=weight;z+=weight*(F(n,32)+(F(7,2) if action=='S' else F(5,2)+F(3*k,8)));break
 assert tot==1
 return z
a={(x['n'],x['h']):x['action'] for x in d['policy']};b={(x['n'],x['h']):x['action'] for x in d['fixed_rule']}
g=[check(b,k)-check(a,k) for k in range(5)];assert g==list(map(F,d['advantage_by_world']))
p=list(map(F,d['break_even_prior']));rad=F(d['TV_break_even_radius']);assert sum(p)==1 and min(p)>=0 and sum(abs(x-F(1,5)) for x in p)/2==rad and sum(x*y for x,y in zip(p,g))==0
# all single donor/recipient moves of radius cannot produce negative advantage
for i,j in itertools.product(range(5),repeat=2):assert sum(g)/5+rad*(g[j]-g[i])>=0
print('PASS ordered six-draw strings, witness and all single transfers with sharp span bound.')

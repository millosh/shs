from itertools import product
from collections import Counter
import json
d=json.load(open('MMM-MAIN-106-RESULTS.json'));h=Counter()
fun=[lambda a,b:int(a and b),lambda a,b:int(a or b),lambda a,b:int(a!=b)]
def calc(f,a,b):
 c=f[0](a,b);e=f[1](c,a);g=f[2](c,b);return a,b,c,e,g,f[3](e,g)
for f in product(fun,repeat=4):
 for a,b in product(range(2),repeat=2):
  x=calc(f,a,b)
  for y in [calc(f,1-a,b),calc(f,a,1-b)]:
   c=[i!=j for i,j in zip(x,y)]
   h[sum((c[0] or c[1],c[2] or c[0],c[2] or c[1],c[3] or c[4]))]+=1
assert {str(k):v for k,v in h.items()}==d['value_sensitive_visits'] and sum(h.values())==d['fixtures']
assert sum(k*n for k,n in h.items())==d['total_gate_evaluations']
print('PASS full reevaluation oracle and changed-parent evaluation count.')

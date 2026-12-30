from itertools import product
from collections import Counter
import json
def cases():
 for a,b in product((0,1,3),(0,1,2)):
  f=(1,2,a,b);seen={2};s=2
  for _ in range(4):
   s=f[s];seen.add(s)
  yield f,(int(0 in seen),int(3 in seen))
def run():
 c=Counter(x for _,x in cases())
 return dict(cases=sum(c.values()),distribution=[(k,v) for k,v in sorted(c.items())],fixtures=list(cases()))
if __name__=='__main__':print(json.dumps(run(),indent=2))

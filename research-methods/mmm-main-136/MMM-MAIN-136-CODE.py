from itertools import combinations,product
from collections import Counter
import json
def cases():
 rows=list(combinations(range(4),2))
 for m in product(rows,repeat=4):
  if [sum(j in r for r in m) for j in range(4)]!=[2]*4:continue
  yield m,sum(len(set(a)&set(b))==2 for a,b in combinations(m,2))
def run():
 c=Counter();w={}
 for m,v in cases():c[v]+=1;w.setdefault(v,m)
 return dict(cases=sum(c.values()),distribution=dict(sorted(c.items())),witnesses=w)
if __name__=='__main__':print(json.dumps(run(),indent=2))

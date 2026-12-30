from itertools import combinations,product
from collections import defaultdict,Counter
import json
X=list(product((0,1),repeat=4))
def cost(x,order):
 for n,j in enumerate(order,1):
  if not x[j]:return n
 return 4
def cases():
 for s in combinations(X,4):
  if tuple(map(sum,zip(*s)))!=(2,2,2,2):continue
  k=int((1,1,1,1) in s)
  v=sum(cost(x,(0,1,2,3))-cost(x,(0,2,1,3)) for x in s)
  yield k,v,s
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 return dict(cases=sum(sum(v.values()) for v in g.values()),cost_difference_units='sum over four equiprobable inputs (divide by four)',distribution=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items())],witnesses=[(k,[(v,w[k,v]) for v in sorted(g[k])]) for k in sorted(g)])
if __name__=='__main__':print(json.dumps(run(),indent=2))

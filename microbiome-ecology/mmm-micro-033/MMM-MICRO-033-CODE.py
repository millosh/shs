from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F
from math import comb
import json
def ps(n,k,m=1):
 if k==0:
  if n==0:yield ()
  return
 for x in range(m,n//k+1):
  for y in ps(n-x,k-1,x):yield (x,)+y
def cases():
 for p in ps(18,5):
  b=sum(comb(a,2)*comb(c,2) for a,c in combinations(p,2))
  u=sum(comb(a,3)*c+comb(c,3)*a for a,c in combinations(p,2))
  yield sum(x*x for x in p),F(b,b+u),p,b,u
def run():
 g=defaultdict(list)
 for k,v,p,b,u in cases():g[k].append((v,p,b,u))
 key=max(sorted(g),key=lambda k:max(x[0] for x in g[k])-min(x[0] for x in g[k]))
 return {'cases':sum(map(len,g.values())),'groups':len(g),'ambiguous':sum(len({x[0] for x in v})>1 for v in g.values()),'witness_key':key,'witnesses':[(str(v),p,b,u) for v,p,b,u in sorted(g[key])],'max_spread':str(max(x[0] for x in g[key])-min(x[0] for x in g[key]))}
if __name__=='__main__':print(json.dumps(run(),indent=2))

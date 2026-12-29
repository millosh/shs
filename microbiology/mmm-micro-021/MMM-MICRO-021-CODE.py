from itertools import combinations_with_replacement,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
import json
def study(N,m):
 g=defaultdict(list)
 for p in combinations_with_replacement(range(1,N),4):
  if sum(p)!=N:continue
  labels=[i for i,n in enumerate(p) for _ in range(n)]
  c=Counter(len(set(labels[j] for j in sub)) for sub in combinations(range(N),m))
  total=sum(c.values()); mean=F(sum(k*v for k,v in c.items()),total)
  var=F(sum(k*k*v for k,v in c.items()),total)-mean**2
  g[mean].append((p,str(var),[c[k] for k in range(1,m+1)]))
 amb=[(k,r) for k,r in sorted(g.items()) if len({x[1] for x in r})>1]
 return {'N':N,'m':m,'profiles':sum(map(len,g.values())),'means':len(g),'ambiguous_means':len(amb),'examples':[{'mean':str(k),'profiles':r} for k,r in amb]}
print(json.dumps([study(20,4),study(24,3)],indent=2))

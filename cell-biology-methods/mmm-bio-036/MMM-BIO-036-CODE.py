from itertools import permutations,product,combinations
from collections import defaultdict,Counter
import json
def cases():
 for m in product(sorted(set(permutations((0,1,3)))),repeat=3):
  col=tuple(map(sum,zip(*m)))
  v=sum(a.index(3)==b.index(3) for a,b in combinations(m,2))
  yield col,v,m
def run():
 g=defaultdict(Counter);w={}
 for k,v,m in cases():g[k][v]+=1;w.setdefault((k,v),m)
 return dict(cases=sum(sum(v.values()) for v in g.values()),groups=len(g),ambiguous=sum(len(v)>1 for v in g.values()),distributions=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items())],witnesses=[(k,[(v,w[k,v]) for v in sorted(g[k])]) for k in sorted(g) if len(g[k])>1])
if __name__=='__main__':print(json.dumps(run(),indent=2))

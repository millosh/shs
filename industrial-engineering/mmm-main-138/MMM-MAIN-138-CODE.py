from itertools import product,permutations
from collections import defaultdict,Counter
import json
def finish(jobs,order):
 a=b=0
 for i in order:
  x,y=jobs[i];a+=x;b=max(a,b)+y
 return b
def cases():
 for a in product(range(1,5),repeat=3):
  jobs=tuple((x,5-x) for x in a)
  yield (sum(a),15-sum(a)),min(finish(jobs,p) for p in permutations(range(3))),jobs
def run():
 g=defaultdict(Counter);w={}
 for k,v,j in cases():g[k][v]+=1;w.setdefault((k,v),j)
 return dict(cases=sum(sum(v.values()) for v in g.values()),groups=len(g),ambiguous=sum(len(v)>1 for v in g.values()),distributions=[(k,dict(sorted(v.items()))) for k,v in sorted(g.items())],witnesses=[(k,[(v,w[k,v]) for v in sorted(g[k])]) for k in sorted(g) if len(g[k])>1])
if __name__=='__main__':print(json.dumps(run(),indent=2))

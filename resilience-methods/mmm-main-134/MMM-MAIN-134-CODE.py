from itertools import combinations,groupby
from collections import defaultdict,Counter
import json
def cases():
 for pos in combinations(range(1,9),5):
  s=tuple(int(i in pos) for i in range(10));runs=[len(list(g)) for v,g in groupby(s) if v]
  yield (sum(s),len(runs)),max(runs),s
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 return {'cases':sum(sum(v.values()) for v in g.values()),'groups':len(g),'ambiguous':sum(len(v)>1 for v in g.values()),'distributions':[(k,dict(sorted(v.items()))) for k,v in sorted(g.items())],'witnesses':[(k,[(v,w[k,v]) for v in sorted(g[k])]) for k in sorted(g) if len(g[k])>1]}
if __name__=='__main__':print(json.dumps(run(),indent=2))

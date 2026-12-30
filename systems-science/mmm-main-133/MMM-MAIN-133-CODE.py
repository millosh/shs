from itertools import product
from collections import Counter,defaultdict
import json
def cases():
 for a in product((0,1),repeat=12):
  rows=tuple(a[i:i+3] for i in range(0,12,3))
  yield (tuple(map(sum,rows)),tuple(map(sum,zip(*rows)))),len(set(rows)),rows
def run():
 g=defaultdict(Counter);w={}
 for k,v,s in cases():g[k][v]+=1;w.setdefault((k,v),s)
 k=max(sorted(g),key=lambda k:max(g[k])-min(g[k]))
 return {'cases':sum(sum(v.values()) for v in g.values()),'groups':len(g),'ambiguous':sum(len(v)>1 for v in g.values()),'max_spread':max(g[k])-min(g[k]),'witness':{'key':k,'distribution':dict(sorted(g[k].items())),'examples':[(v,w[k,v]) for v in sorted(g[k])]}}
if __name__=='__main__':print(json.dumps(run(),indent=2))

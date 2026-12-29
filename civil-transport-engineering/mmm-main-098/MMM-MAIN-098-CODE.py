from itertools import combinations
from collections import defaultdict
import json
def run():
 g=defaultdict(list)
 for S in combinations(range(9),3):
  d=[min(abs(x-s) for s in S) for x in range(9)]
  g[sum(d)].append((sum(i>1 for i in d),max(d),S))
 k=max(g,key=lambda k:max(v[0] for v in g[k])-min(v[0] for v in g[k]))
 return {'layouts':84,'sum_classes':len(g),'mixed_unserved_classes':sum(len({x[0] for x in v})>1 for v in g.values()),'mixed_max_classes':sum(len({x[1] for x in v})>1 for v in g.values()),'max_unserved_gap':max(v[0] for v in g[k])-min(v[0] for v in g[k]),'witness_sum':k,'low':min(g[k]),'high':max(g[k])}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

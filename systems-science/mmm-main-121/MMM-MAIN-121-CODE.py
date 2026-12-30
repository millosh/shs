import itertools,json
from fractions import Fraction as F
from collections import Counter
out={}
for sizes in [(1,1,4),(1,2,3),(2,2,2)]:
 d=Counter();w={}
 for counts in itertools.product(*(range(s+1) for s in sizes)):
  if sum(counts)!=3:continue
  v=sum(F(c,s) for c,s in zip(counts,sizes))/3
  d[str(v)]+=1;w.setdefault(v,counts)
 out[str(sizes)]={'allocations':sum(d.values()),'group_mean_distribution':dict(sorted(d.items())),'min':str(min(w)),'max':str(max(w)),'witnesses':[w[min(w)],w[max(w)]]}
print(json.dumps({'member_mean':'1/2','partitions':out},indent=2,sort_keys=True))

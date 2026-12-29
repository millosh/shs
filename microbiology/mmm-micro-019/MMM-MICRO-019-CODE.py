"""Anonymous four-leaf equal-depth composition with fixed balanced tree."""
from itertools import product,combinations
from collections import defaultdict,Counter
from fractions import Fraction as F
import json
def solve():
 v=[x for x in product(range(5),repeat=4) if sum(x)==4];g=defaultdict(Counter);w={}
 for a,b in combinations(v,2):
  d=[x-y for x,y in zip(a,b)];leaf=sum(map(abs,d));branch=abs(sum(d[:2]))+abs(sum(d[2:]));g[leaf][branch]+=1;w.setdefault((leaf,branch),[a,b])
 rows=[{'leaf_L1_counts':k,'internal_L1_count_histogram':dict(sorted(c.items()))} for k,c in sorted(g.items())]
 k=next(k for k,c in sorted(g.items()) if len(c)>1);lo=min(g[k]);hi=max(g[k])
 return {'profiles':len(v),'pair_count':sum(sum(c.values()) for c in g.values()),'leaf_classes':len(g),'nonidentifying_leaf_classes':sum(len(c)>1 for c in g.values()),'rows':rows,'witness':{'leaf_L1_counts':k,'internal_min':lo,'internal_max':hi,'min_pair':w[k,lo],'max_pair':w[k,hi]}}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

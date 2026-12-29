from itertools import product
from collections import defaultdict
import json
W=(1,1,2,2,4)
def run():
 M=list(product((-1,0,1),repeat=5));g=defaultdict(set)
 for a,b in product(M,repeat=2):
  j=[i for i in range(5) if a[i]>=0 and b[i]>=0];d=[i for i in j if a[i]!=b[i]]
  lo=sum(W[i] for i in d);hi=lo+sum(W[i] for i in range(5) if i not in j)
  g[len(j),len(d)].add((lo,hi))
 k=(3,1);return {'pairs':len(M)**2,'unweighted_classes':len(g),'mixed_weighted_interval_classes':sum(len(v)>1 for v in g.values()),'example_joint_mismatch':k,'example_unweighted_bounds':[1,3],'example_weighted_intervals':sorted(g[k]),'distinct_example_intervals':len(g[k])}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

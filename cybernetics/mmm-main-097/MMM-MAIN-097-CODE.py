from itertools import product
from collections import defaultdict
import json
G=tuple(range(0,12,2))
def ages(ds):
 latest=-2;out=[]
 for t in range(12):
  for g,d in zip(G,ds):
   if g+d==t:latest=max(latest,g)
  out.append(t-latest)
 return out
def run():
 h=defaultdict(list)
 for ds in product(range(3),repeat=6):
  a=ages(ds);k=(sum(g+d<12 for g,d in zip(G,ds)),sum(ds))
  h[k].append((sum(a),max(a),ds))
 w=max(h,key=lambda k:max(x[0] for x in h[k])-min(x[0] for x in h[k]));l=min(h[w]);u=max(h[w]);p=max(h,key=lambda k:max(x[1] for x in h[k])-min(x[1] for x in h[k]));pl=min(h[p],key=lambda x:x[1]);pu=max(h[p],key=lambda x:x[1])
 return {'delay_vectors':729,'groups':len(h),'ambiguous_sum_age':sum(len({x[0] for x in v})>1 for v in h.values()),'ambiguous_peak_age':sum(len({x[1] for x in v})>1 for v in h.values()),'max_sum_age_gap':u[0]-l[0],'peak_witness_group':p,'peak_witness_low':pl,'peak_witness_high':pu,'max_peak_gap':pu[1]-pl[1]}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))

from itertools import product
from collections import defaultdict,Counter
import json
def run():
 h=defaultdict(Counter)
 for heads in product(range(6),repeat=5):
  if heads.count(0)!=1 or any(i==j for i,j in enumerate(heads,1)):continue
  depths=[]
  for i in range(1,6):
   seen=set()
   while i and i not in seen:seen.add(i);i=heads[i-1]
   if i:break
   depths.append(len(seen)-1)
  if len(depths)!=5:continue
  length=sum(abs(i-j) for i,j in enumerate(heads,1) if j)
  h[str(length)][str(max(depths))]+=1
 return {'trees':sum(sum(v.values()) for v in h.values()),'length_depth_histogram':{k:dict(v) for k,v in h.items()},'ambiguous_lengths':sum(len(v)>1 for v in h.values())}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

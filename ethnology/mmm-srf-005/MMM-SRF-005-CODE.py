from itertools import product
from collections import defaultdict
import json
CH=(0,0,1,1,2,3)
def run():
 g=defaultdict(dict)
 for m in product(range(3),repeat=6):
  d={i:{c for j,c in zip(m,CH) if i==j} for i in set(m)}
  n=sum(len(v)>1 for v in d.values());g[len(d)].setdefault(n,m)
 return {'assignments':729,'mentor_count_to_multichannel_counts':{k:sorted(v) for k,v in g.items()},'ambiguous_classes':sum(len(v)>1 for v in g.values()),'three_mentor_witnesses':g[3]}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

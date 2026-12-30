from itertools import product
from collections import Counter
import json
def run():
 h=Counter();w={}
 for x in product(range(3),repeat=6):
  if Counter(x)!=dict.fromkeys(range(3),2):continue
  k=len(set(x[:3])&set(x[3:]));h[str(k)]+=1;w.setdefault(str(k),list(x))
 return {'assignments':sum(h.values()),'shared_bin_histogram':dict(h),'witnesses':w}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

from itertools import combinations,product
from collections import Counter
import json
A=list(combinations(range(4),2))
def run():
 counts=Counter();wit={}
 for sets in product(A,repeat=4):
  n=0
  for b,c,d in product(range(4),repeat=3):
   q=(0,b,c,d)
   if all((q[(i+1)%4]-q[i])%4 in sets[i] for i in range(4)):n+=1
  counts[n]+=1;wit.setdefault(n,sets)
 return {'patterns':len(A)**4,'anchored_assignment_histogram':dict(counts),'witnesses':wit}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))

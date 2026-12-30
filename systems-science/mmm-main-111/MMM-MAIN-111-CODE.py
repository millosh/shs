from itertools import permutations
from fractions import Fraction as F
from collections import Counter
def solve():
 times=Counter();sums=Counter();end=set()
 for p in set(permutations([F(1,2)]*2+[F(1,4)]*2)):
  r=F(1);path=[]
  for x in p:r*=x;path.append(r)
  times[next(i+1 for i,x in enumerate(path) if x<=F(1,8))]+=1
  sums[str(sum(path))]+=1;end.add(str(r))
 return {"orders":6,"endpoint":sorted(end),"first_threshold_histogram":dict(sorted(times.items())),"cumulative_residual_histogram":dict(sorted(sums.items()))}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))

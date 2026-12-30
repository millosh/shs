from itertools import combinations
from collections import Counter
def solve():
 h=Counter()
 for s in combinations(range(8),4):
  counts=tuple(len({x//(2**(3-d)) for x in s}) for d in (1,2,3))
  h[sum(counts)]+=1
 return {"subsets":70,"rooted_length_histogram":dict(sorted(h.items()))}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))

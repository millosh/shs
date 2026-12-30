from itertools import permutations
from collections import Counter
def solve():
 a=(0,0,1,1,2,2)
 h=Counter(sum(x==y for x,y in zip(a,b)) for b in set(permutations(a)))
 return {"assignments":sum(h.values()),"match_histogram":dict(sorted(h.items()))}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))

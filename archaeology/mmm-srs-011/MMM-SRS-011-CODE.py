from itertools import combinations
from collections import Counter
def solve():
 blocks=[{4*r+c,4*r+c+1,4*(r+1)+c,4*(r+1)+c+1} for r in range(3) for c in range(3)]
 h=Counter(sum(bool(set(s)&b) for b in blocks) for s in combinations(range(16),4))
 return {"footprints":sum(h.values()),"block_intersection_histogram":dict(sorted(h.items()))}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))

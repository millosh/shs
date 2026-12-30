import json,pathlib
result=json.loads(pathlib.Path("MMM-MICRO-027-RESULTS.json").read_text())
from itertools import combinations
from collections import Counter
h=Counter()
for s in combinations(range(8,16),4):
 edges=set()
 for x in s:
  while x>1:edges.add(x);x//=2
 h[len(edges)]+=1
assert result["rooted_length_histogram"]=={str(k):v for k,v in h.items()}
assert sum(h.values())==70

print("PASS: distinct deterministic oracle agrees with all reported values")

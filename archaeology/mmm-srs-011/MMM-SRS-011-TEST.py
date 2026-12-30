import json,pathlib
result=json.loads(pathlib.Path("MMM-SRS-011-RESULTS.json").read_text())
from itertools import combinations
from collections import Counter
cover={i:{3*r+c for r in range(3) for c in range(3) if r<=i//4<=r+1 and c<=i%4<=c+1} for i in range(16)}
h=Counter(len(set.union(*(cover[i] for i in s))) for s in combinations(range(16),4))
assert result["block_intersection_histogram"]=={str(k):v for k,v in h.items()}
assert sum(h.values())==1820

print("PASS: distinct deterministic oracle agrees with all reported values")

import json,pathlib
result=json.loads(pathlib.Path("MMM-MAIN-110-RESULTS.json").read_text())
from itertools import combinations
from collections import Counter
h=Counter()
edges=list(combinations(range(4),2))
for mask in range(64):
 e=[p for i,p in enumerate(edges) if mask>>i&1]
 if set(y for x,y in e)!={1,2,3}:continue
 k=4-len(set(x for x,y in e))
 h[f"{k}:True"]+=6*k;h[f"{k}:False"]+=6*(4-k)
assert result["tip_count_and_latest_is_tip"]==dict(h)
assert sum(h.values())==504

print("PASS: distinct deterministic oracle agrees with all reported values")

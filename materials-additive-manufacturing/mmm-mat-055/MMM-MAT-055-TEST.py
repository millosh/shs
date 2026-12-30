import json,pathlib
result=json.loads(pathlib.Path("MMM-MAT-055-RESULTS.json").read_text())
from itertools import combinations
from collections import Counter
# Grow connected sets independently; count paths into each set.
neighbors={i:{j for j in range(9) if (i//3==j//3 and abs(i-j)==1) or abs(i-j)==3} for i in range(9)}
paths={frozenset([i]):1 for i in range(9)}
for size in range(2,7):
 nxt=Counter()
 for s,n in paths.items():
  for j in set.union(*(neighbors[i] for i in s))-s:nxt[s|{j}]+=n
 if size==5:previous=set(nxt)
 paths=nxt
h=Counter((sum(s-{i} in previous for i in s),n) for s,n in paths.items())
assert result["initial_and_orders"]=={f"{i}:{o}":n for (i,o),n in h.items()}
assert result["connected_masks"]==len(paths) and result["total_full_orders"]==sum(paths.values())

print("PASS: distinct deterministic oracle agrees with all reported values")

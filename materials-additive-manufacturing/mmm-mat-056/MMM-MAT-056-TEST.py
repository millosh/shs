import json,pathlib
result=json.loads(pathlib.Path("MMM-MAT-056-RESULTS.json").read_text())
from collections import defaultdict
# Grow masks using four-neighbor adjacency independently.
sets={frozenset([i]) for i in range(16)}
N={i:{j for j in range(16) if (i//4==j//4 and abs(i-j)==1) or abs(i-j)==4} for i in range(16)}
for _ in range(5):sets={s|{j} for s in sets for j in set.union(*(N[i] for i in s))-s}
def score(s):
 p=sum(4-len(N[i]&s) for i in s)
 rr={i//4 for i in s};cc={i%4 for i in s}
 # Each central reflection 2-cycle with one occupied cell requires one addition.
 h=sum(((4*r+c in s)!=(4*(3-r)+c in s)) for r in range(2) for c in range(4))
 v=sum(((4*r+c in s)!=(4*r+3-c in s)) for r in range(4) for c in range(2))
 return (p,max(rr)-min(rr)+1,max(cc)-min(cc)+1),min(h,v)
g=defaultdict(set)
for s in sets:
 k,v=score(s);g[k].add(v)
amb={k:v for k,v in g.items() if len(v)>1}
assert len(sets)==result["connected_masks"] and len(g)==result["summary_classes"] and len(amb)==result["ambiguous_classes"]
assert list(min(amb))==result["first_ambiguous_perimeter_spans"] and sorted(amb[min(amb)])==result["completion_costs"]
for w in result["witnesses"]:
 k,v=score(set(w["cells"]));assert k==min(amb) and v==w["additions"] and frozenset(w["cells"]) in sets

print("PASS: distinct deterministic oracle agrees with all reported values")

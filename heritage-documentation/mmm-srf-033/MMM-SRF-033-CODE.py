"""Synthetic geographic and technique labels; no museum cross-table inferred."""
from itertools import product,permutations
from collections import Counter
import json
# Hypothetical equal row and column totals, each 4.
rows=[x for x in product(range(5),repeat=3) if sum(x)==4]
hist=Counter();witness={}
for t in product(rows,repeat=3):
    if any(sum(row[j] for row in t)!=4 for j in range(3)):continue
    unrestricted=sum(max(row) for row in t)
    bijective=max(sum(t[i][p[i]] for i in range(3)) for p in permutations(range(3)))
    # Under identical uniform marginals, these may differ despite equal entropy.
    k=(unrestricted,bijective)
    hist[k]+=1;witness.setdefault(k,t)
print(json.dumps({'tables':sum(hist.values()),'histogram':[{'row_modal_correct':u,'one_to_one_correct':b,'count':v,'witness':witness[(u,b)]} for (u,b),v in sorted(hist.items())],'max_loss_one_to_one':max(u-b for u,b in hist),'unrestricted_range':[min(u for u,b in hist),max(u for u,b in hist)],'bijective_range':[min(b for u,b in hist),max(b for u,b in hist)]},indent=2))

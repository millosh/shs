import json,pathlib
result=json.loads(pathlib.Path("MMM-MAIN-113-RESULTS.json").read_text())
from itertools import product
from collections import defaultdict
g=defaultdict(set);w=[]
for p in product(range(4),repeat=4):
 if len(set(p))!=4:continue
 # sum-of-squares of output = 2*sum(i^2)+2*cross-product.
 q=sum((i+j)**2 for i,j in enumerate(p));c=(q-28)//2
 t=sum(1 for i in range(4) if p[i]>=5-i);g[c].add(t)
 if c==result["first_ambiguous_cross_product"]:w.append({"permutation":list(p),"tail":t})
amb={k:v for k,v in g.items() if len(v)>1}
assert len(g)==result["cross_product_classes"] and len(amb)==result["tail_ambiguous_classes"]
assert min(amb)==result["first_ambiguous_cross_product"] and sorted(amb[min(amb)])==result["tail_values"]
assert w==result["witness_pairings"]

print("PASS: distinct deterministic oracle agrees with all reported values")

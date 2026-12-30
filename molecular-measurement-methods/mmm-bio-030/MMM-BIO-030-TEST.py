import json,pathlib
result=json.loads(pathlib.Path("MMM-BIO-030-RESULTS.json").read_text())
from itertools import product
from collections import defaultdict
g=defaultdict(set);n=0;w=[]
for counts in product(range(6),repeat=7):
 if sum(counts)!=5:continue
 n+=1;s=sum(i*c for i,c in enumerate(counts));q=sum(i*i*c for i,c in enumerate(counts))
 m=next(i for i in range(7) if sum(counts[:i+1])>=3)
 mad=next(r for r in range(7) if sum(c for i,c in enumerate(counts) if abs(i-m)<=r)>=3)
 g[s,q].add((m,mad))
 if [s,q]==result["first_ambiguous_sum_sumsq"]:w.append([i for i,c in enumerate(counts) for _ in range(c)])
 amb={k:v for k,v in g.items() if len({d for m,d in v})>1}
assert n==result["multisets"] and len(g)==result["moment_classes"] and len(amb)==result["MAD_ambiguous_classes"]
assert list(min(amb))==result["first_ambiguous_sum_sumsq"] and sorted(w)==sorted(result["witnesses"])
assert sorted(map(list,amb[min(amb)]))==result["median_MAD_pairs"]

print("PASS: distinct deterministic oracle agrees with all reported values")

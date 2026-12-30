import json,pathlib
result=json.loads(pathlib.Path("MMM-MAIN-111-RESULTS.json").read_text())
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
h=Counter();j=Counter()
for positions in combinations(range(4),2):
 exps=[sum(2 if i in positions else 1 for i in range(k+1)) for k in range(4)]
 assert exps[-1]==6
 h[next(k+1 for k,e in enumerate(exps) if e>=3)]+=1
 j[str(sum(F(1,2**e) for e in exps))]+=1
assert result["first_threshold_histogram"]=={str(k):v for k,v in h.items()}
assert result["cumulative_residual_histogram"]==dict(j)
assert result["endpoint"]==["1/64"]

print("PASS: distinct deterministic oracle agrees with all reported values")

import json,pathlib
result=json.loads(pathlib.Path("MMM-SRF-012-RESULTS.json").read_text())
from fractions import Fraction as F
from itertools import combinations
# Manual recheck of source-coded matrix (1 explicitly documented, ? not established).
r={"Slava":"1????","Kolo":"?1?1?","Gusle":"1111?","Zlakusa":"?1?11"}
assert [sum(x[i]=="1" for x in r.values()) for i in range(5)]==result["mode_counts"]
for a,b in combinations(r,2):
 A={i for i,v in enumerate(r[a]) if v=="1"};B={i for i,v in enumerate(r[b]) if v=="1"}
 assert sorted(A)==result["documented_modes"][a] and sorted(B)==result["documented_modes"][b]
 # For unrestricted unknowns, min attained by separating all non-required common positives and union=5; max by filling both.
 x=result["pairwise"][a+" / "+b]
 assert x=={"documented_jaccard":str(F(len(A&B),len(A|B))),"unknown_completion_min":str(F(len(A&B),5)),"unknown_completion_max":"1"}

print("PASS: distinct deterministic oracle agrees with all reported values")

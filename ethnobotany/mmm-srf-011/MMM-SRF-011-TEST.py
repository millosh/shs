import json,pathlib
result=json.loads(pathlib.Path("MMM-SRF-011-RESULTS.json").read_text())
from fractions import Fraction as F
for row in result["bounds"]:
 cap=row["hypothetical_cap"];valid=[]
 for x in range(70):
  # Four disjoint Venn regions must have nonnegative cardinality.
  if cap is None or cap-(69-x)-(83-x)-x>=0:valid.append(x)
 assert (min(valid),max(valid))==(row["overlap_min"],row["overlap_max"])
 vals=[F(x,69+83-x) for x in valid]
 assert [str(min(vals)),str(max(vals))]==[row["jaccard_min"],row["jaccard_max"]]

print("PASS: distinct deterministic oracle agrees with all reported values")

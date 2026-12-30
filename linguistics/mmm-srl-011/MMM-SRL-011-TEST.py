import json,pathlib
result=json.loads(pathlib.Path("MMM-SRL-011-RESULTS.json").read_text())
from itertools import product
from collections import Counter
from math import factorial
h=Counter()
for table in product(range(3),repeat=9):
 if any(sum(table[i*3:i*3+3])!=2 for i in range(3)) or any(sum(table[j::3])!=2 for j in range(3)):continue
 w=1
 for i in range(3):
  w*=2//(factorial(table[3*i])*factorial(table[3*i+1])*factorial(table[3*i+2]))
 h[sum(table[i] for i in (0,4,8))]+=w
assert result["match_histogram"]=={str(k):v for k,v in h.items()}
assert sum(h.values())==90

print("PASS: distinct deterministic oracle agrees with all reported values")

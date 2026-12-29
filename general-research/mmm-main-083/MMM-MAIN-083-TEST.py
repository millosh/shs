"""Independent directed-cycle reachability characterization, no matching enumeration."""
import json
from collections import Counter
from pathlib import Path
x=json.loads(Path('MMM-MAIN-083-RESULTS.json').read_text())
h=Counter()
for k in range(64):
 D=[[False]*3 for _ in range(3)]
 for m,(i,j) in enumerate(( (i,j) for i in range(3) for j in range(3) if i!=j)):D[i][j]=bool(k>>m&1)
 reach=[row[:] for row in D]
 for v in range(3):
  for i in range(3):
   for j in range(3):reach[i][j]|=reach[i][v] and reach[v][j]
 for i in range(3):h[any(D[i]),any(D[j][i] for j in range(3)),reach[i][i]]+=1
assert x['incumbent_cases']==sum(h.values())==192
assert h==Counter({(z['left_option'],z['right_option'],z['global_rematching']):z['count'] for z in x['histogram']})
assert x['false_local_certificate']==h[True,True,False]
print('PASS: independent directed-cycle closure characterization, exact full histogram')

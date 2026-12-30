from itertools import product
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-139-CODE.py')))
a=dict(m['cases']())
for f in product(*[tuple(j for j in range(4) if j!=i) for i in range(4)]):
 if f[:2]!=(1,2):continue
 # Including a recorded self-loop per state does not change reachability.
 r=[[int(i==j or f[i]==j) for j in range(4)] for i in range(4)]
 for k in range(4):
  for i in range(4):
   for j in range(4):r[i][j]=int(r[i][j] or (r[i][k] and r[k][j]))
 assert a.pop(f)==(r[2][0],r[2][3])
assert not a
print('PASS all nine rule graphs via Boolean transitive closure')

from itertools import product
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-BIO-036-CODE.py')))
a={t:(c,v) for c,v,t in m['cases']()}
for t in product([x for x in product(range(4),repeat=3) if sum(x)==4 and sorted(x)==[0,1,3]],repeat=3):
 c=tuple(sum(t[i][j] for i in range(3)) for j in range(3))
 freq=[sum(t[i][j]>max(t[i][k] for k in range(3) if k!=j) for i in range(3)) for j in range(3)]
 assert a.pop(t)==(c,sum(n*(n-1)//2 for n in freq))
assert not a
print('PASS all count matrices by direct integer tuples and histogram pair identity')

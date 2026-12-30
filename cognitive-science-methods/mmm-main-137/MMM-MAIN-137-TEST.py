from itertools import combinations
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-137-CODE.py')))
a={s:(k,v) for k,v,s in m['cases']()}
for s in combinations(range(16),4):
 if any(sum(bool(i & (1<<j)) for i in s)!=2 for j in range(4)):continue
 # Prefix tail sum: E cost = 1 + P(first) + P(first two) + P(first three).
 # Only second prefix differs between orders.
 v=sum(i&12==12 for i in s)-sum(i&10==10 for i in s)
 t=tuple(tuple((i>>j)&1 for j in (3,2,1,0)) for i in s)
 assert a.pop(t)==(int(15 in s),v)
assert not a
for x in m['X']:
 assert (m['cost'](x,(0,1,2,3))<=4 and m['cost'](x,(0,2,1,3))<=4)
print('PASS support census via prefix-tail identity and independent bit-mask enumeration')

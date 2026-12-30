from itertools import product
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-133-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
for r in product(range(8),repeat=4):
 k=tuple(x.bit_count() for x in r),tuple(sum(x>>j&1 for x in r) for j in range(3))
 s=tuple(tuple(x>>j&1 for j in range(3)) for x in r)
 assert actual.pop(s)==(k,len(set(r)))
assert not actual and m['run']()['cases']==4096
print('PASS all 4096 labelled binary matrices via row-bitmask Cartesian oracle')

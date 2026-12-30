from itertools import product
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-134-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
for s in product((0,1),repeat=10):
 if s[0] or s[-1] or sum(s)!=5:continue
 starts=sum(not s[i-1] and s[i] for i in range(1,10))
 v=max(j-i for i in range(10) for j in range(i+1,11) if all(s[i:j]))
 assert actual.pop(s)==((5,starts),v)
assert not actual and m['run']()['cases']==56
print('PASS all 56 endpoint-qualified sequences against independent windows and transitions')

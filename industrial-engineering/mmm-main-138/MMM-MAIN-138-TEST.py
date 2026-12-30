from itertools import product
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-138-CODE.py')))
actual={j:(k,v) for k,v,j in m['cases']()}
for p in product(range(1,5),repeat=3):
 jobs=tuple((x,5-x) for x in p)
 # Johnson partition and order; makespan as maximum pipeline cut workload.
 order=sorted(range(3),key=lambda i: (0,jobs[i][0]) if jobs[i][0]<=jobs[i][1] else (1,-jobs[i][1]))
 v=max(sum(jobs[i][0] for i in order[:k+1])+sum(jobs[i][1] for i in order[k:]) for k in range(3))
 assert actual.pop(jobs)==((sum(p),15-sum(p)),v)
assert not actual
print('PASS all 64 jobs fixtures against Johnson rule and prefix/suffix cut identity')

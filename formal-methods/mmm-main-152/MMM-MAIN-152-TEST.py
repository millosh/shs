from fractions import Fraction as F
from itertools import product
import subprocess,sys,json
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-152-CODE.py']))
# Independent ordered-sample enumeration, world costs directly from route outcomes.
worlds=[]
for k in range(5):
    w=[(0,0)]*k+[(1,0)]*(4-k)+[(0,1)]*(4-k)+[(1,1)]*k
    worlds.append((F(sum(2 if a else 5 for a,b in w),8),F(sum(2 if a else 3 if b else 6 for a,b in w),8)))
base=min(sum(w[j] for w in worlds)/5 for j in (0,1))
perfect=sum(min(w) for w in worlds)/5
assert F(r['evpi'])==base-perfect
last=F(0)
for row in r['rows']:
    n=row['n'];cost=F(0)
    for seq in product((0,1),repeat=n):
        q=[]
        for k,w in enumerate(worlds):
            p=F(1,5)
            for concordant in seq:p*=F(k if concordant else 4-k,4)
            q.append(p)
        cost+=min(sum(qi*w[j] for qi,w in zip(q,worlds)) for j in (0,1))
    v=base-cost
    assert v==F(row['evsi']) and F(row['expected_min_cost'])==cost and last<=v<=base-perfect
    if n:assert F(row['break_even_charge_per_draw'])==v/n
    last=v
print('PASS: all 127 ordered sample histories; independent world-cost reconstruction and EVPI/EVSI inequalities.')

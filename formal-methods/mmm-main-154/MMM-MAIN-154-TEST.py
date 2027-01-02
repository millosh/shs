from fractions import Fraction as F
from itertools import product
import json,subprocess,sys
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-154-CODE.py']))
# Alternate direct outcome history tree with unnormalized masses and direct world costs.
W=[]
for k in range(5):
    worlds=[(0,0)]*k+[(1,1)]*k+[(0,1)]*(4-k)+[(1,0)]*(4-k)
    W.append([F(sum(2 if a else 5 for a,b in worlds),8),F(sum(2 if a else 3 if b else 6 for a,b in worlds),8)])
def stop(w):return min(sum(p*V[j] for p,V in zip(w,W)) for j in (0,1))
def split(w):
    return ([p*F(4-k,4) for k,p in enumerate(w)],[p*F(k,4) for k,p in enumerate(w)])
def tree(w,n,c):
    s=stop(w)
    if n==0 or not sum(w):return s,F(0)
    a,b=split(w);v0,d0=tree(a,n-1,c);v1,d1=tree(b,n-1,c)
    q=c*sum(w)+v0+v1
    return (s,F(0)) if s<=q else (q,sum(w)+d0+d1)
start=[F(1,5)]*5
for row in r['rows']:
    c=F(row['charge']);x,n=tree(start,6,c)
    assert x==F(row['optimal_adaptive_cost']) and n==F(row['expected_draws'])
    fixed=[]
    for d in range(7):
        v=F(0)
        for history in product((0,1),repeat=d):
            w=start
            for outcome in history:w=split(w)[outcome]
            v+=stop(w)
        fixed.append(v+c*d)
    j=min(range(7),key=lambda t:(fixed[t],t))
    assert row['best_fixed_n']==j and fixed[j]==F(row['best_fixed_cost'])
    assert F(row['adaptive_gain'])==fixed[j]-x>=0
assert any(F(x['adaptive_gain'])>0 for x in r['rows'])
print('PASS: independent unnormalized ordered-history tree and fixed policy enumeration, seven charges; strict adaptive benefit witnessed.')

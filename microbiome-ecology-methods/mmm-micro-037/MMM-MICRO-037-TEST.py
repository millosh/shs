from itertools import combinations_with_replacement,product
from fractions import Fraction as F
import json,subprocess,sys
cs=[(a,b,c) for a in range(1,7) for b in range(1,7) for c in range(1,7) if a+b+c==6]
def brute(a,b):
    ax=[i for i,n in enumerate(a) for _ in range(n)];bx=[i for i,n in enumerate(b) for _ in range(n)]
    js=F(0);I=U=0
    for i,j,k,l in product(range(6),repeat=4):
        s={ax[i],ax[j]};t={bx[k],bx[l]};u=len(s|t);n=len(s&t);js+=F(n,u);I+=n;U+=u
    return js/1296,F(I,U)
allm=[brute(a,b) for a,b in combinations_with_replacement(cs,2)]
r=json.loads(subprocess.check_output([sys.executable,'MMM-MICRO-037-CODE.py']))
assert r['pairs']==len(allm) and r['unequal_estimands']==sum(x!=y for x,y in allm)
assert r['strict_rank_reversals']==sum((x-a)*(y-b)<0 for (x,y),(a,b) in __import__('itertools').combinations(allm,2))
for w in r['witness']:assert brute(w['a'],w['b'])==(F(w['expected_J']),F(w['ratio_expected']))
print('PASS: labeled 1296 draw quadruples per pair; independent sets, exact fractions and rank checks.')

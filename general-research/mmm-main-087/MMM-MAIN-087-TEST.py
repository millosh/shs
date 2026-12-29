from itertools import product
from collections import Counter
import json
r=json.load(open('MMM-MAIN-087-RESULTS.json')); N=r['N']; amb=total=0; hist=Counter()
# For fixed counts a,b, permissible overlap satisfies Frechet bounds.
def budget(a,b):
 return [a+b-2*o for o in range(max(0,a+b-N),min(a,b)+1)]
for a,b,c in product(range(N+1),repeat=3):
 A,B=budget(a,b),budget(b,c); total+=len(A)*len(B); amb+=len(set(x+y for x in A for y in B))>1
 if (a,b,c)==(4,4,4):hist.update(x+y for x in A for y in B)
assert total==r['histories'] and amb==r['turnover_ambiguous'] and r['count_trajectories']==(N+1)**3
assert dict(hist)=={int(k):v for k,v in r['witness_turnover_histogram'].items()}
print('PASS: independent consecutive-overlap bounds, count trajectory census and histogram')

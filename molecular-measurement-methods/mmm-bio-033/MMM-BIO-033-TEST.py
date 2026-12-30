from itertools import combinations
from fractions import Fraction as F
from collections import Counter
import json
r=json.load(open('MMM-BIO-033-RESULTS.json'));h=Counter();rs=set()
for a,b,c in combinations(range(1,12),3):
 groups=[[v]*(t-s) for v,(s,t) in enumerate(zip((0,a,b,c),(a,b,c,12)))]
 vals=sum(groups,[])
 if sum(vals)!=18:continue
 u=max(abs(F(sum(sum(groups[:i]+groups[i+1:],[])),12-len(g))-F(3,2)) for i,g in enumerate(groups))
 h[str(u)]+=1
 rs.add(max(abs(F(sum(vals[:i]+vals[i+1:]),11)-F(3,2)) for i in range(12)))
assert sum(h.values())==r['weight_vectors'] and dict(h)==r['unit_histogram']
assert r['unit_deletion_range']==[str(min(map(F,h))),str(max(map(F,h)))] and rs=={F(r['row_deletion'])}
print('PASS independent composition-cut and explicit deletion oracle')

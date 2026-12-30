from itertools import combinations
from collections import Counter
import json
d=json.load(open('MMM-SRL-008-RESULTS.json'));h=Counter()
for es in combinations([(i,j) for i in range(5) for j in range(5) if i!=j],3):
 pred=[0]*5
 for a,b in es:pred[b]|=1<<a
 dp=[0]*32;dp[0]=1
 for mask in range(32):
  for k in range(5):
   if not(mask>>k&1) and pred[k]&mask==pred[k]:dp[mask|(1<<k)]+=dp[mask]
 h[dp[-1]]+=1
assert {str(k):v for k,v in h.items()}==d['linear_extension_histogram']
assert sum(h.values())==d['constraint_sets'] and h[0]==d['infeasible']
print('PASS independent subset dynamic programming including contradictory precedence.')

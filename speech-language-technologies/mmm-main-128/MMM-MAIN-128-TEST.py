from itertools import product,combinations
from collections import Counter
import json
r=json.load(open('MMM-MAIN-128-RESULTS.json'));h=Counter();a=Counter()
for x,y in product(product((0,1),repeat=4),repeat=2):
 v=set()
 # Any monotone alignment is selected by its paired subsequences; unmatched symbols are gaps.
 for k in range(5):
  for i,j in product(combinations(range(4),k),repeat=2):
   v.add((sum(x[p]!=y[q] for p,q in zip(i,j)),4-k,4-k))
 m=min(map(sum,v));opt={z for z in v if sum(z)==m};h[str(m)]+=1
 if len(opt)>1:a[str(m)]+=1
 if str(m) in r['examples'] and list(x)==r['examples'][str(m)]['ref'] and list(y)==r['examples'][str(m)]['hyp']:
  assert sorted(map(list,opt))==r['examples'][str(m)]['optimal_vectors']
assert sum(h.values())==r['pairs'] and dict(h)==r['distance_histogram'] and dict(a)==r['ambiguous']
print('PASS paired-subsequence exhaustive independent numerical oracle')

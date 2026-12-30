"""Independent finite oracle: all labeled tuples and absolute difference identity."""
from itertools import product
from collections import defaultdict,Counter
import json
data=json.load(open('MMM-MAIN-104-RESULTS.json'))
v=list(product(range(4),repeat=4)); buckets=defaultdict(list); witness=[]
# Each sorted rainfall tuple only, all labelled capacity tuples.
for r in v:
 if list(r)!=sorted(r):continue
 for c in v:
  val=(sum(r)-sum(c)+sum(abs(a-b) for a,b in zip(r,c)))//2
  buckets[r,tuple(sorted(c))].append(val)
  if r==tuple(range(4)) and tuple(sorted(c))==r:witness.append(val)
assert len(buckets)==data['histogram_pairs']
assert sum(map(len,buckets.values()))==data['assignments']
assert dict(Counter('constant' if min(x)==max(x) else 'variable' for x in buckets.values()))==data['class_counts']
assert {str(k):v for k,v in Counter(max(x)-min(x) for x in buckets.values()).items()}==data['spread_histogram']
assert {str(k):v for k,v in Counter(witness).items()}==data['witness_excess_histogram']
print('PASS alternate labeled enumeration and L1 identity; all histograms and ranges.')

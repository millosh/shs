from itertools import product
from collections import defaultdict
import json
d=json.load(open('MMM-MAIN-107-RESULTS.json'))
for counts in [(3,3,2),(4,3,1)]:
 z=d[','.join(map(str,counts))];g=defaultdict(list)
 for x in product('ABC',repeat=8):
  if tuple(x.count(c) for c in 'ABC')!=counts:continue
  y=''.join(x);key=(y[0],y[-1],tuple(sum(y[i:i+2]==a+b for i in range(7)) for a in 'ABC' for b in 'ABC'))
  g[key].append(max(map(len,y.replace('C','B').split('B'))))
 assert len(g)==z['transition_classes'] and sum(map(len,g.values()))==z['sequences']
 assert sum(min(v)!=max(v) for v in g.values())==z['ambiguous_longest_A_run_classes'] and sum(len(v) for v in g.values() if min(v)!=max(v))==z['ambiguous_sequence_count']
 assert max(max(v)-min(v) for v in g.values())==z['max_range']
print('PASS independent base-three enumeration and substring oracle for both families.')

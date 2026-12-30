from math import comb
from collections import Counter
import json
d=json.load(open('MMM-SRF-008-RESULTS.json'))
# Count unlabeled partitions by Stirling recurrence, not enumeration.
S=[[0]*5 for _ in range(5)];S[0][0]=1
for n in range(1,5):
 for k in range(1,n+1):S[n][k]=k*S[n-1][k]+S[n-1][k-1]
h=Counter();pairs={}
for x in range(1,5):
 for y in range(1,3):
  n=S[4][x]*S[2][y];pairs[f'{x},{y}']=n;h['A' if x>y else 'B' if x<y else 'tie']+=n
assert pairs==d['root_pair_counts'] and dict(h)==d['root_vote'] and sum(h.values())==d['lineage_partitions']
print('PASS Stirling recurrence verifies lineage counts and majority-reversal possibilities.')

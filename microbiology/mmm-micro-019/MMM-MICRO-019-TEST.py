"""Independent stars-and-bars profile construction and cut mass accounting."""
from itertools import combinations
from collections import defaultdict,Counter
import json
j=json.load(open('MMM-MICRO-019-RESULTS.json'));vs=[]
for bars in combinations(range(7),3):
 e=(-1,*bars,7);vs.append(tuple(e[i+1]-e[i]-1 for i in range(4)))
assert len(vs)==len(set(vs))==j['profiles']==35
g=defaultdict(Counter)
for a,b in combinations(vs,2):
 # Equal total means L1 twice positive mass difference, internal twice first-clade imbalance.
 leaf=2*(4-sum(min(x,y) for x,y in zip(a,b)))
 internal=2*abs(a[0]+a[1]-b[0]-b[1]);g[leaf][str(internal)]+=1
assert {r['leaf_L1_counts']:r['internal_L1_count_histogram'] for r in j['rows']}==g
assert j['pair_count']==595 and j['nonidentifying_leaf_classes']==sum(len(c)>1 for c in g.values())
w=j['witness'];assert w['internal_min']==0 and w['internal_max']==w['leaf_L1_counts']
print('PASS: stars-and-bars inventory; mass-overlap oracle; branch-cut witnesses')

import itertools,collections,json
d=json.load(open('MMM-MAIN-102-RESULTS.json'));h=collections.defaultdict(collections.Counter)
for s in itertools.product((-1,1),repeat=8):
 if sum(s):continue
 # Any cyclic contiguous segment's sum is bounded by capacity.
 c=max(sum(s[(i+j)%8] for j in range(k)) for i in range(8) for k in range(9))
 # explicit feasible initial stock integer search
 feasible=next(C for C in range(5) if any(all(0<=x+sum(s[:j])<=C for j in range(9)) for x in range(C+1)))
 assert c==feasible
 h[sum(s[i]!=s[i-1] for i in range(8))][c]+=1
assert {str(k):{str(c):n for c,n in v.items()} for k,v in h.items()}=={k:v['capacity_histogram'] for k,v in d['by_cyclic_switches'].items()}
assert sum(map(sum,(v.values() for v in h.values())))==70
print('PASS: 70 cyclic segment-sum and feasible-initial-stock checks')

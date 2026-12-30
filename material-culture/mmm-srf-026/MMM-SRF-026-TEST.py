import json,itertools,subprocess,sys
d=json.loads(subprocess.check_output([sys.executable,'MMM-SRF-026-CODE.py']))
groups={0:[],1:[],2:[]}
for (a,l,h),(b,j,k) in itertools.combinations(d['rows'],2):
 vals={x>y for x in range(l,h+1) for y in range(j,k+1)}
 groups[len(vals) if True in vals else 0].append([a,b])
assert groups[1]==d['forced_inversions'] and groups[2]==d['possible_not_forced'] and groups[0]==d['excluded_inversions']
assert sum(map(len,groups.values()))==45
print('PASS exhaustive pairwise integer-year comparisons under conservative date envelopes')

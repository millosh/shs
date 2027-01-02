import runpy
from itertools import combinations
from collections import Counter
m=runpy.run_path('MMM-MAIN-149-CODE.py');r=m['census']
# Independent bit masks: if a coordinate varies, both values allowed; otherwise restrict.
cs=[]
for mask in range(1,16):
    q=15
    for p in (3,5):
        if not mask&p:q&=15^p
        elif not mask&(15^p):q&=p
    cs.append(q)
assert Counter((q&~a).bit_count() for a,q in enumerate(cs,1))==r()['closure_histogram']
dis=[(a,b) for a,b in combinations(range(1,16),2) if not a&b]
assert len(dis)==r()['disjoint_pairs']
assert sum(bool(cs[a-1]&cs[b-1]) for a,b in dis)==r()['closure_overlap_pairs']
assert sum(cs[a-1]==cs[b-1] for a,b in dis)==r()['same_closure_disjoint_pairs']
print('PASS: all 15 masks and 105 hypothesis pairs, independent coordinate projection masks.')

import itertools,json
from collections import Counter
profiles=list(itertools.combinations(range(4),2));hist=Counter();wit={}
for a in itertools.product(profiles,repeat=4):
 if any(sum(t in x for x in a)!=2 for t in range(4)):continue
 # Each of 4 tasks has 2 capable elements; do these differ on another task?
 q=sum(len({x for x in a if t in x})==2 for t in range(4))
 hist[q]+=1;wit.setdefault(q,a)
print(json.dumps({'matrices':sum(hist.values()),'different_profile_pair_tasks':dict(sorted(hist.items())),'witnesses':wit},sort_keys=True,indent=2))

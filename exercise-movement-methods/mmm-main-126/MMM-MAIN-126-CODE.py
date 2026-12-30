from itertools import permutations
from collections import defaultdict
import json
d=defaultdict(list)
for p in permutations(range(1,6)):
 s=(0,)+p+(0,);v=[b-a for a,b in zip(s,s[1:])]
 d[sum(map(abs,v))].append(sum(x*x for x in v))
print(json.dumps({'sequences':sum(map(len,d.values())),'classes':{k:[len(v),min(v),max(v)] for k,v in sorted(d.items())},'ambiguous':sum(min(v)<max(v) for v in d.values())},indent=2))

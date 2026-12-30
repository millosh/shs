from itertools import combinations_with_replacement
from collections import defaultdict
import json
d=defaultdict(list)
for p in combinations_with_replacement(range(7),5):
 d[(sum(p),sum(x*x for x in p))].append(sum(x<=3 for x in p))
print(json.dumps({'reference_panels':sum(map(len,d.values())),'moment_classes':len(d),'ambiguous_classes':sum(len(set(v))>1 for v in d.values()),'ambiguous_examples':{','.join(map(str,k)):[len(v),min(v),max(v)] for k,v in sorted(d.items()) if min(v)<max(v)}},indent=2))

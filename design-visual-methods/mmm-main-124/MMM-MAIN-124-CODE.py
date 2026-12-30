from itertools import combinations
from collections import defaultdict
import json
cells=list(range(9));edges=[(a,b) for a in cells for b in cells if a<b and abs(a//3-b//3)+abs(a%3-b%3)==1]
classes=defaultdict(list)
for p in combinations(cells,4):
 s=set(p);cut=sum((a in s)!=(b in s) for a,b in edges)
 mismatch=sum((a in s)!=((a//3*3+2-a%3) in s) for a in cells)
 classes[cut].append(mismatch)
out={str(k):{'n':len(v),'mismatch_min':min(v),'mismatch_max':max(v),'hist':{str(i):v.count(i) for i in sorted(set(v))}} for k,v in sorted(classes.items())}
print(json.dumps({'layouts':sum(len(v) for v in classes.values()),'classes':out,'ambiguous_classes':sum(len(set(v))>1 for v in classes.values())},indent=2))

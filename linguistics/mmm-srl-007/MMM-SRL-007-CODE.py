"""Artificial 5-token dependency trees; no actual Serbian sentence data."""
from itertools import product,combinations
from collections import defaultdict,Counter
import json
def run():
 h=defaultdict(Counter);w=defaultdict(dict)
 for heads in product(range(6),repeat=5):
    if heads.count(0)!=1 or any(heads[i-1]==i for i in range(1,6)):continue
    valid=True
    for i in range(1,6):
     seen=set()
     while i:
        if i in seen:valid=False;break
        seen.add(i);i=heads[i-1]
     if not valid:break
    if not valid:continue
    arcs=[tuple(sorted((i,a))) for i,a in enumerate(heads,1) if a]
    length=sum(b-a for a,b in arcs)
    cross=sum(a<c<b<e or c<a<e<b for (a,b),(c,e) in combinations(arcs,2))
    h[length][cross]+=1;w[length].setdefault(cross,heads)
 mixed={str(k):dict(v) for k,v in w.items() if 0 in v and max(v)>0}
 return {'trees':sum(sum(v.values()) for v in h.values()),'distance_crossing_histogram':{str(k):dict(v) for k,v in sorted(h.items())},'mixed_classes':len(mixed),'mixed_witnesses':mixed}
if __name__=='__main__':print(json.dumps(run(),indent=2))

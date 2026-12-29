"""Abstract cyclic inventory model; not grid operational guidance."""
from itertools import combinations
from collections import defaultdict
import json
def run():
    groups=defaultdict(list)
    for plus in combinations(range(8),4):
        seq=tuple(1 if t in plus else -1 for t in range(8))
        s=[0]
        for v in seq:s.append(s[-1]+v)
        c=max(s)-min(s); changes=sum(seq[i]!=seq[(i+1)%8] for i in range(8))
        groups[changes].append((c,seq))
    return {'fixtures':sum(map(len,groups.values())),'by_cyclic_switches':{str(k):{'count':len(v),'capacity_histogram':{str(c):sum(x[0]==c for x in v) for c in sorted({x[0] for x in v})},'min_witness':min(v),'max_witness':max(v)} for k,v in sorted(groups.items())}}
if __name__=='__main__':print(json.dumps(run(),indent=2))

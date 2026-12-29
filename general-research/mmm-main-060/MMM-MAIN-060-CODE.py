from itertools import combinations_with_replacement
from collections import defaultdict
import json
def profile(x):return (sum(a+b for a,b in zip(x,x[1:])),next(i for i,v in enumerate(x) if v>=2))
def run():
    groups=defaultdict(list)
    for inner in combinations_with_replacement(range(5),4):
        x=(0,)+inner+(4,);a,c=profile(x);groups[a].append((c,x))
    best=max(groups,key=lambda k:max(c for c,x in groups[k])-min(c for c,x in groups[k]))
    lo=min(groups[best]);hi=max(groups[best])
    return dict(profiles=sum(map(len,groups.values())),area_cells=len(groups),ambiguous_area_cells=sum(len({c for c,x in v})>1 for v in groups.values()),maximum_index_gap=hi[0]-lo[0],witness_twice_area=best,witness_early=lo,witness_late=hi)
if __name__=='__main__':print(json.dumps(run(),indent=2))

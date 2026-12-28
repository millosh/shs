"""Geometric boundary length and adjacency for a finite set of benign label masks."""
from itertools import combinations
import json
CELLS=tuple((i,j) for i in range(4) for j in range(4))
def neighbors(p):
    a,b=p;return ((a-1,b),(a+1,b),(a,b-1),(a,b+1))
def boundary(s):return sum(q not in s for p in s for q in neighbors(p))
def components(s):
    remaining=set(s);n=0
    while remaining:
        stack=[remaining.pop()];n+=1
        while stack:
            for q in neighbors(stack.pop()):
                if q in remaining:remaining.remove(q);stack.append(q)
    return n
def run():
    hist={};example={};counts={'connected':0,'fragmented':0};n=0
    for t in combinations(CELLS,6):
        s=set(t);p=boundary(s);c=components(s);n+=1
        counts['connected' if c==1 else 'fragmented']+=1
        k=f'{c}:{p}';hist[k]=hist.get(k,0)+1;example.setdefault(k,[list(x) for x in t])
    return {'fixtures':n,'occupied_cells':6,'counts':counts,'histogram_components_boundary':hist,'examples':example,
        'min_boundary':min(int(k.split(':')[1]) for k in hist),'max_boundary':max(int(k.split(':')[1]) for k in hist)}
if __name__=='__main__': print(json.dumps(run(),sort_keys=True,indent=2))

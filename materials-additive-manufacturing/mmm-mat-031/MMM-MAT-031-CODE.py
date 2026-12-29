from collections import defaultdict
from itertools import product
import json
G=list(product(range(2),range(2),range(3)))
def connected(f):
    todo=[min(f)];seen=set(todo)
    while todo:
        a=todo.pop()
        for b in f-seen:
            if sum(abs(x-y) for x,y in zip(a,b))==1:seen.add(b);todo.append(b)
    return seen==f
def proj(f):return tuple(tuple(sorted({tuple(c[j] for j in range(3) if j!=i) for c in f})) for i in range(3))
def run():
    cells=defaultdict(dict);n=0
    for mask in range(1,1<<len(G)):
        f={g for j,g in enumerate(G) if mask>>j&1}
        if not connected(f):continue
        n+=1;cells[proj(f)].setdefault(len(f),mask)
    amb=[(k,v) for k,v in sorted(cells.items()) if len(v)>1];k,v=max(amb,key=lambda p:max(p[1])-min(p[1]))
    return dict(connected_masks=n,projection_cells=len(cells),ambiguous_volume_cells=len(amb),max_volume_gap=max(v)-min(v),witness_projection=k,witness_masks_by_volume=v)
if __name__=='__main__':print(json.dumps(run(),indent=2))

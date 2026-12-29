"""R2/D11 thought experiment: inert post-hub federation; no real permissions."""
from itertools import combinations,product
from collections import defaultdict
import json
EDGES=list(combinations(range(3),2))
def elig(e,a,c):
    total=0
    for i in range(3):
     reachable={i}
     while True:
      before=reachable.copy()
      for j,(u,v) in enumerate(EDGES):
       if e>>j&1 and (u in reachable or v in reachable):reachable.update((u,v))
      if before==reachable:break
     total+=bool(a>>i&1 and any(c>>j&1 for j in reachable))
    return total
def calculate():
    cells=defaultdict(list)
    for e,a,c in product(range(8),repeat=3):
     cells[e.bit_count(),a.bit_count(),c.bit_count()].append((e,a,c,elig(e,a,c)))
    amb=[(k,v) for k,v in sorted(cells.items()) if len({x[3] for x in v})>1]
    k,v=amb[0]
    return {'fixtures':512,'summary_cells':len(cells),'ambiguous_cells':len(amb),
        'fixtures_in_ambiguous_cells':sum(len(v) for k,v in amb),
        'witness':{'summary':k,'min':min(v,key=lambda x:x[3]),'max':max(v,key=lambda x:x[3])},
        'histogram':{str(n):sum(x[3]==n for v in cells.values() for x in v) for n in range(4)}}
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))

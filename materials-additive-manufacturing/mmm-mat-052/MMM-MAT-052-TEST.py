from itertools import combinations
from collections import Counter,defaultdict
import json
d=json.load(open('MMM-MAT-052-RESULTS.json'));board={(i,j) for i in range(7) for j in range(7)}
ring={p for p in board if 0 in p or 6 in p};inner=board-ring
cs=Counter();grp=defaultdict(set)
for a,b in combinations(sorted(inner),2):
 if (a[0]-b[0])**2<=1 and (a[1]-b[1])**2<=1:continue
 occupied=board-{a,b}
 perimeter=sum((i+di,j+dj) not in occupied for i,j in occupied for di,dj in [(1,0),(-1,0),(0,1),(0,-1)])
 assert len(occupied)==d['all_occupied_cell_count'] and perimeter==d['all_digital_perimeter_edges']
 # shortest axial distance to outer occupied boundary is counted ligament
 v=min(abs(p[0]-q[0])+abs(p[1]-q[1]) for p in (a,b) for q in ring)
 cs[v]+=1;grp[abs(a[0]-b[0])+abs(a[1]-b[1])].add(v)
assert sum(cs.values())==d['eligible_pairs'] and {str(k):v for k,v in cs.items()}==d['outer_ligament_cells']
assert {str(k):sorted(v) for k,v in grp.items()}==d['by_manhattan_separation']
assert sum(len(v)>1 for v in grp.values())==d['mixed_separation_classes']
print('PASS independent cell-boundary enumeration and exterior ring distance.')

"""Digital planar decorative plaque, no mechanical qualification."""
from itertools import combinations,product
from collections import Counter,defaultdict
import json
def compute():
 cells=list(product(range(1,6),repeat=2)); cases=Counter();group=defaultdict(set);n=0
 for a,b in combinations(cells,2):
  if max(abs(x-y) for x,y in zip(a,b))<2:continue
  n+=1;outer=min(min(x,6-x) for p in (a,b) for x in p)
  gap=sum(abs(x-y) for x,y in zip(a,b));cases[outer]+=1;group[gap].add(outer)
 return {'eligible_pairs':n,'all_occupied_cell_count':47,'all_digital_perimeter_edges':36,'outer_ligament_cells':dict(sorted(cases.items())),'separation_classes':len(group),'mixed_separation_classes':sum(len(v)>1 for v in group.values()),'by_manhattan_separation':{str(k):sorted(v) for k,v in sorted(group.items())},'digital_cell_pitch_mm_assumption':2}
if __name__=='__main__':print(json.dumps(compute(),indent=2,sort_keys=True))

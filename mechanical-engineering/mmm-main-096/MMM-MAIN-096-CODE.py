from collections import defaultdict
from itertools import product
import json
V=[(x,y) for x in range(-5,6) for y in range(-5,6) if x*x+y*y==25]
def run():
 rows=[((a+c,b+d),a*d-b*c) for (a,b),(c,d) in product(V,repeat=2)]
 def group(key):
  groups=defaultdict(list)
  for e,d in rows:groups[key(*e)].append(d)
  return {'groups':len(groups),'mixed_sign':sum(min(v)<0<max(v) for v in groups.values()),'mixed_singularity':sum(0 in v and any(v) for v in groups.values()),'max_abs_det_gap':max(max(map(abs,v))-min(map(abs,v)) for v in groups.values()),'mixed_witness':next(([list(k),sorted(set(v))] for k,v in sorted(groups.items()) if 0 in v and any(v)),None)}
 return {'configurations':len(rows),'singular':sum(d==0 for e,d in rows),'exact':group(lambda x,y:(x,y)),'coarse_spacing4':group(lambda x,y:(round(x/4),round(y/4)))}
if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))

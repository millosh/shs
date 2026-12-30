from collections import defaultdict
import json
r=json.load(open('MMM-MAT-062-RESULTS.json'));cells={(i,j) for i in range(4) for j in range(4)}
def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
s={frozenset([a]) for a in cells}
for _ in range(5):s={p|{a} for p in s for a in cells-p if any(adj(a,b) for b in p)}
d=defaultdict(list)
for p in s:
 corners={(x+i,y+j) for x,y in p for i in (0,1) for j in (0,1)}
 def extent(f):
  z=[f(x,y) for x,y in corners];return max(z)-min(z)
 a,b=sorted((extent(lambda x,y:x),extent(lambda x,y:y)))
 per=24-sum(adj(x,y) for x in p for y in p)
 d[(per,a,b)].append(extent(lambda x,y:x+y)*extent(lambda x,y:x-y))
assert sum(map(len,d.values()))==r['masks']==496
assert r['ambiguous_classes']==sum(min(v)<max(v) for v in d.values())
for k,v in d.items():assert r['classes']['/'.join(map(str,k))]=={'n':len(v),'twice_diagonal_box_area_min':min(v),'twice_diagonal_box_area_max':max(v)}
print('PASS independent frontier growth and full square-corner projections')

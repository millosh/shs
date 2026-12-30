import itertools,json,sys,subprocess
from collections import defaultdict
D=[(1,0),(-1,0),(0,1),(0,-1)]
m={frozenset([(x,y)]) for x in range(4) for y in range(4)}
for _ in range(5):
 m={s|{(x+i,y+j)} for s in m for x,y in s for i,j in D if 0<=x+i<4 and 0<=y+j<4 and (x+i,y+j) not in s}
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
# Independent convex hull area from all supporting directed edges;
# keep edge only if all points on left and no farther collinear point.
o=defaultdict(set)
for s in m:
 q={(x+i,y+j) for x,y in s for i,j in [(0,0),(0,1),(1,0),(1,1)]};edges=[]
 for a,b in itertools.permutations(q,2):
  if any(cross(a,b,c)<0 for c in q):continue
  dx=b[0]-a[0];dy=b[1]-a[1]
  if any(cross(a,b,c)==0 and not 0<=(c[0]-a[0])*dx+(c[1]-a[1])*dy<=dx*dx+dy*dy for c in q):continue
  edges.append((a,b))
 area=sum(a[0]*b[1]-a[1]*b[0] for a,b in edges)
 p=4*len(s)-2*sum(abs(x-u)+abs(y-v)==1 for (x,y),(u,v) in itertools.combinations(s,2))
 k=(p,max(x for x,y in s)-min(x for x,y in s)+1,max(y for x,y in s)-min(y for x,y in s)+1)
 o[k].add(area)
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-061-CODE.py']))
assert r['masks']==len(m)==496 and r['classes']==len(o)
assert {str(k):sorted(v) for k,v in o.items() if len(v)>1}=={k:v['twice_hull_areas'] for k,v in r['ambiguity'].items()}
print('PASS: connected growth and supporting-edge area calculation, all hull-area sets match.')

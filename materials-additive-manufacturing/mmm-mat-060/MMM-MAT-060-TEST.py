from collections import defaultdict
import subprocess,json,sys
# independent growth, boundary edge incidence at vertices
dirs=[(1,0),(-1,0),(0,1),(0,-1)]
m={frozenset([(x,y)]) for x in range(4) for y in range(4)}
for _ in range(5):
 m={s|{(x+dx,y+dy)} for s in m for x,y in s for dx,dy in dirs if 0<=x+dx<4 and 0<=y+dy<4 and (x+dx,y+dy) not in s}
classes=defaultdict(set)
for s in m:
 edges=set()
 for x,y in s:
  q=[(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
  for a,b in zip(q,q[1:]+q[:1]):
   e=tuple(sorted((a,b)))
   if e in edges:edges.remove(e)
   else:edges.add(e)
 v=defaultdict(lambda:[0,0])
 for a,b in edges:
  axis=int(a[0]==b[0]);v[a][axis]+=1;v[b][axis]+=1
 turns=sum(min(i,j) for i,j in v.values())
 k=(len(edges),max(x for x,y in s)-min(x for x,y in s)+1,max(y for x,y in s)-min(y for x,y in s)+1)
 classes[k].add(turns)
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-060-CODE.py']))
assert r['connected_masks']==len(m)==496 and r['summary_classes']==len(classes)
assert {str(k):sorted(v) for k,v in classes.items() if len(v)>1}=={k:v['turn_counts'] for k,v in r['ambiguity'].items()}
print('PASS: independent connected growth and boundary incidence; 496 masks; all ambiguity sets agree.')

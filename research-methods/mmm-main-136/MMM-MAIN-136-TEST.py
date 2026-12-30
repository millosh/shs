from itertools import combinations
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-136-CODE.py')))
a=dict(m['cases']())
for e in combinations(range(16),8):
 if any(sum(k//4==i for k in e)!=2 or sum(k%4==i for k in e)!=2 for i in range(4)):continue
 rows=tuple(tuple(k%4 for k in e if k//4==i) for i in range(4))
 # Enumerate connected components in bipartite graph; each is an even cycle.
 adj=[set() for _ in range(8)]
 for k in e:i,j=divmod(k,4);adj[i].add(j+4);adj[j+4].add(i)
 todo=set(range(8));sizes=[]
 while todo:
  q=[todo.pop()];n=0
  while q:
   x=q.pop();n+=1
   for y in adj[x]&todo:todo.remove(y);q.append(y)
  sizes.append(n)
 assert a.pop(rows)==sizes.count(4)
assert not a
print('PASS all balanced matrices via edge-subset and cycle-component enumeration')

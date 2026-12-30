from itertools import product
from collections import defaultdict,Counter,deque
import json
from pathlib import Path
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text());h=defaultdict(Counter)
for seq in product(range(1,6),repeat=3):
 deg=Counter(seq);edges=[];remaining=set(range(1,6))
 for j in seq:
  i=min(k for k in remaining if not deg[k]);remaining.remove(i);deg[j]-=1;edges.append((i,j))
 edges.append(tuple(remaining));adj=defaultdict(set)
 for i,j in edges:adj[i].add(j);adj[j].add(i)
 length=sum(abs(i-j) for i,j in edges)
 for root in range(1,6):
  d={root:0};q=deque([root])
  while q:
   i=q.popleft()
   for j in adj[i]-d.keys():d[j]=d[i]+1;q.append(j)
  h[str(length)][str(max(d.values()))]+=1
assert r['trees']==625 and r['length_depth_histogram']=={k:dict(v) for k,v in h.items()}
print('PASS: Prüfer-sequence labeled trees and BFS depth oracle, 625 trees.')

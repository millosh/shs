"""Independent enumerate all candidate tree edge subsets using union-find."""
from itertools import combinations
from collections import defaultdict,Counter
import json
j=json.load(open('MMM-MAIN-078-RESULTS.json'))
V=range(6);E=list(combinations(V,2));g=defaultdict(Counter)
def tree(es):
 p=list(V)
 def root(x):
  while p[x]!=x:x=p[x]
  return x
 for a,b in es:
  a,b=root(a),root(b)
  if a==b:return False
  p[a]=b
 return True
for es in combinations(E,7):
 n=sum(tree(t) for t in combinations(es,5))
 if not n:continue
 deg=tuple(sorted(sum(v in e for e in es) for v in V));adj={v:set() for v in V}
 for a,b in es:adj[a].add(b);adj[b].add(a)
 tri=sum(len(adj[a]&adj[b]) for a,b in es)//3
 g[str(deg)+';'+str(tri)][str(n)]+=1
assert {r['key']:r['tree_histogram'] for r in j['rows']}==g
assert j['connected_graphs']==sum(sum(c.values()) for c in g.values())
assert j['ambiguous_classes']==sum(len(c)>1 for c in g.values())
for key in ('low','high'):
 es=j['witness'][key+'_edges'];assert sum(tree(t) for t in combinations(es,5))==j['witness'][key]
print('PASS: independent tree subset counts for all graphs; full invariant classes; witness')

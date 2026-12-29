"""Ideal closed triangular multiset: union of two distinct tetrahedron boundaries."""
from itertools import combinations
from collections import Counter,defaultdict
import json
def connected(v,e):
 if not v:return False
 seen={next(iter(v))}
 while True:
  nxt=seen|{b for a,b in e if a in seen}|{a for a,b in e if b in seen}
  if nxt==seen:return seen==v
  seen=nxt
def classify(a,b):
 faces=list(combinations(a,3))+list(combinations(b,3))
 vertices=set(a)|set(b)
 edges=Counter(e for f in faces for e in combinations(f,2))
 edge_ok=all(n==2 for n in edges.values())
 one=connected(vertices,edges)
 link_ok=True
 for v in vertices:
  links=[tuple(x for x in f if x!=v) for f in faces if v in f]
  deg=Counter(x for e in links for x in e)
  link_ok &= all(d==2 for d in deg.values()) and len(set(links))==len(links) and connected(set(deg),links)
 return (len(set(a)&set(b)),edge_ok,one,link_ok,len(set(faces))==len(faces))
def solve():
 h=Counter(classify(a,b) for a,b in combinations(combinations(range(8),4),2))
 return {'pairs':sum(h.values()),'rows':[dict(overlap=k,edge_twice=e,connected=c,vertex_links_cycles=l,unique_faces=u,count=n) for (k,e,c,l,u),n in sorted(h.items())],'edge_and_connected_but_bad_link':sum(n for (k,e,c,l,u),n in h.items() if e and c and not l)}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))

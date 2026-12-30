from itertools import combinations
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-135-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
E=list(combinations(range(5),2))
for em in range(1024):
 for pm in range(1,32):
  vertices=[i for i in range(5) if pm>>i&1]
  es=[(a,b) for j,(a,b) in enumerate(E) if em>>j&1 and pm>>a&1 and pm>>b&1]
  comps=[{i} for i in vertices]
  for a,b in es:
   x=next(x for x in comps if a in x);y=next(x for x in comps if b in x)
   if x!=y:comps.remove(x);comps.remove(y);comps.append(x|y)
  def reaches(ss):
   q=set(ss)
   for a,b in es:
    if a in q:q.add(b)
   return len(q)==len(vertices)
  # Edges lexicographically ordered by source, so propagation is topological.
  v=next(k for k in range(1,len(vertices)+1) if any(reaches(s) for s in combinations(vertices,k)))
  assert actual.pop((em,pm))==((len(vertices),len(es),len(comps)),v)
assert not actual
print('PASS 31744 graph/presence fixtures by union and exhaustive seed subsets')

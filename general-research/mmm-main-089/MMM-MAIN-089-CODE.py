"""Qualified statements as sets of compatible valuations; abstract translation audit."""
from itertools import combinations,product
from collections import defaultdict,Counter
import json
W=list(product(range(2),repeat=2))
def status(values):
 v=set(values);return 'U' if len(v)>1 else str(next(iter(v)))
def summary(s):return tuple(status(w[i] for w in s) for i in (0,1))
def hull(k):return [w for w in W if all(a=='U' or int(a)==b for a,b in zip(k,w))]
def query(q,s):return status((q>>W.index(w))&1 for w in s)
g=defaultdict(list); losses=Counter();kinds=Counter()
for n in range(1,5):
 for s in combinations(W,n):
  k=summary(s);g[k].append(s);h=hull(k)
  if len(h)>len(s):
   diff=sum(query(q,s)!=query(q,h) for q in range(16));losses[diff]+=1;kinds[len(s)]+=1
eq=sum((a==b)<<i for i,(a,b) in enumerate(W))
witness=[[(0,0),(1,1)],[(0,1),(1,0)],W]
print(json.dumps({'state_sets':15,'atomic_summaries':len(g),'nonrectangular_sets':sum(losses.values()),'changed_query_count_histogram':dict(sorted(losses.items())),'nonrectangular_by_set_size':dict(kinds),'equivalence_witness':[{'states':s,'summary':summary(s),'exact_equivalence':query(eq,s),'hull_equivalence':query(eq,hull(summary(s)))} for s in witness]},indent=2))

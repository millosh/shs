import importlib.util,itertools,collections
s=importlib.util.spec_from_file_location('m','MMM-MAT-046-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
h=collections.Counter();g=collections.defaultdict(set)
for ids in itertools.combinations(range(16),8):
 p={(i//4,i%4) for i in ids};best=8
 for a,b in itertools.product(range(2),repeat=2):
  blocks=[set(itertools.product(range(x,x+2),range(y,y+2))) for x in range(a-2,4,2) for y in range(b-2,4,2)]
  rebuilt=set().union(*(c for c in blocks if len(c&p)>2))
  d=len(p^rebuilt);assert d==m.loss(p,a,b);best=min(best,d)
 h[best]+=1;g[m.sig(p)].add(best)
r=m.census();assert dict(h)==r['histogram'] and len(g)==r['classes'] and sum(len(v)>1 for v in g.values())==r['ambiguous'] and max(max(v)-min(v) for v in g.values())==r['gap']
print('PASS independent coarse mask reconstruction and symmetric difference')

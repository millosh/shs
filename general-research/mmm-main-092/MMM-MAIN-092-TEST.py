import importlib.util,itertools,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-092-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
g=collections.defaultdict(set);h=collections.Counter()
for a in itertools.combinations(range(25),4):
 p={(i//5,i%5) for i in a};front=set(p);seen=set(p);d=0
 while len(seen)<25:
  front={(x+u,y+v) for x,y in front for u,v in [(1,0),(-1,0),(0,1),(0,-1)] if 0<=x+u<5 and 0<=y+v<5}-seen
  seen|=front;d+=1
 assert d==m.radius(p)
 g[m.signature(p)].add(d);h[d]+=1
r=m.census();assert dict(h)==r['histogram'] and len(g)==r['classes'] and sum(len(v)>1 for v in g.values())==r['ambiguous'] and max(max(v)-min(v) for v in g.values())==r['gap']
print('PASS exhaustive independent grid wavefront; class census verified')

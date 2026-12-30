import subprocess,sys,json,collections
s=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-080-CODE.py']))
cells=set(range(16));nei={i:{j for j in cells if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in cells}
def tarjan(m):
 d={};low={};art=set();bridges=0
 def visit(u,p):
  nonlocal bridges
  d[u]=low[u]=len(d);children=0
  for v in sorted(nei[u]&m):
   if v==p:continue
   if v not in d:
    children+=1;visit(v,u);low[u]=min(low[u],low[v])
    if low[v]>d[u]:bridges+=1
    if p is not None and low[v]>=d[u]:art.add(u)
   else:low[u]=min(low[u],d[v])
  if p is None and children>1:art.add(u)
 visit(min(m),None)
 return len(art),bridges
masks={frozenset([i]) for i in cells}
for n in range(2,11):
 masks={m|{j} for m in masks for i in m for j in nei[i]-m}
 if n<7:continue
 g=collections.defaultdict(set)
 for m in masks:
  a,b=tarjan(m)
  span=sorted([max(i//4 for i in m)-min(i//4 for i in m)+1,max(i%4 for i in m)-min(i%4 for i in m)+1])
  g[(4*n-sum(len(nei[i]&m) for i in m),*span,a)].add(b)
 r=s[n-7]
 assert (len(masks),len(g),sum(len(v)>1 for v in g.values()),max(max(v)-min(v) for v in g.values()))==(r['connected'],r['groups'],r['ambiguous'],r['gap'])
print('PASS: independently generated connected masks and DFS low-link bridge/articulation oracle')

import json,subprocess,sys,collections
d=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-078-CODE.py']))
N=4;pts=set(range(16))
def adj(i):return {j for j in pts if abs(i//N-j//N)+abs(i%N-j%N)==1}
masks={frozenset([i]) for i in pts}
for n in range(2,11):
 masks={m|{j} for m in masks for i in m for j in adj(i)-m}
 if n<7:continue
 g=collections.defaultdict(set)
 for m in masks:
  r=[i//N for i in m];c=[i%N for i in m];es=sum(len(adj(i)&m) for i in m)//2
  squares=sum({i,i+1,i+4,i+5}<=m for i in pts if i//4<3 and i%4<3)
  plus=sum(len(adj(i)&m)==4 for i in m)
  g[4*n-2*es,*sorted([max(r)-min(r)+1,max(c)-min(c)+1]),squares].add(plus)
 x=d[n-7];assert (len(masks),len(g),sum(len(v)>1 for v in g.values()),max(max(v)-min(v) for v in g.values()))==(x['connected'],x['groups'],x['ambiguous'],x['gap'])
print('PASS connected growth, edge counts and neighbor degree cross-check')

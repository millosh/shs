import runpy,itertools
from collections import defaultdict
m=runpy.run_path('MMM-MAT-048-CODE.py');R=m['run']();g=defaultdict(set);n=0
for s in itertools.combinations(m['V'],3):
 p=list(range(4))
 def root(i):
  while p[i]!=i:i=p[i]
  return i
 b=0
 for i,v in enumerate(s):
  if min(v)==0 or max(v)==3:p[root(i)]=root(3);b+=1
  for j,w in enumerate(s[:i]):
   if sum((x-y)**2 for x,y in zip(v,w))==1:p[root(i)]=root(j)
 c=sum(root(i)==root(3) for i in range(3));assert c==m['exposed'](s);g[b].add(c);n+=1
assert n==R['sets'] and {k:sorted(v) for k,v in g.items()}==R['groups']
assert max(max(v)-min(v) for v in g.values())==R['max_connected_void_count_gap']
print('PASS: exterior sentinel union-find for every three-void set; counts and gaps verified.')

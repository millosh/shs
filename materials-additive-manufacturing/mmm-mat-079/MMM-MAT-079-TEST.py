import subprocess,sys,json,collections
s=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-079-CODE.py']))
cells=set(range(16));nei={i:{j for j in cells if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in cells}
squares=[sum(1<<j for j in (i,i+1,i+4,i+5)) for i in cells if i//4<3 and i%4<3]
count=lambda mask:sum(mask&k==k for k in squares)
masks={frozenset([i]) for i in cells}
for n in range(2,11):
 masks={m|{j} for m in masks for i in m for j in nei[i]-m}
 if n<7:continue
 g=collections.defaultdict(set)
 for m in masks:
  b=sum(1<<i for i in m);c=count(b)
  w=c-min(count(b^(1<<i)) for i in m)
  span=sorted([max(i//4 for i in m)-min(i//4 for i in m)+1,max(i%4 for i in m)-min(i%4 for i in m)+1])
  g[(4*n-sum(len(nei[i]&m) for i in m),*span,c)].add(w)
 a=s[n-7]
 assert (len(masks),len(g),sum(len(v)>1 for v in g.values()),max(max(v)-min(v) for v in g.values()))==(a['connected'],a['groups'],a['ambiguous'],a['gap'])
print('PASS: connected growth and explicit one-bit deletion enumeration')

import importlib.util,itertools
s=importlib.util.spec_from_file_location('m','MMM-BIO-025-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
n=amb=gap=cases=0
for o in itertools.product(range(4),repeat=3):
 d={(o[0],o[0]):1}
 for t in range(1,7):
  nxt={}
  for (x,z),c in d.items():
   for y in range(max(0,x-1),min(3,x+1)+1):
    if t%3==0 and y!=o[t//3]:continue
    k=y,z+y;nxt[k]=nxt.get(k,0)+c
  d=nxt
 v=[z for x,z in d];n+=sum(d.values());cases+=1;amb+=min(v)!=max(v);gap=max(gap,max(v)-min(v));assert (min(v),max(v))==m.bounds(o)
r=m.census();assert (n,cases,amb,gap)==(r['histories'],r['observations'],r['ambiguous'],r['max_gap'])
print('PASS independent dynamic programming and cone envelope bounds')

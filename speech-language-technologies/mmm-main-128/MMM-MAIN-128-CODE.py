from itertools import product
from collections import Counter
import json
strings=list(product(range(2),repeat=4))
def align(a,b):
 d={(0,0):(0,{(0,0,0)})}
 for i in range(5):
  for j in range(5):
   if not i+j:continue
   options=[]
   for di,dj,v in [(1,0,(0,1,0)),(0,1,(0,0,1)),(1,1,(int(a[i-1]!=b[j-1]),0,0))]:
    if i>=di and j>=dj:
     c,vec=d[i-di,j-dj];options.append((c+sum(v),{tuple(x+y for x,y in zip(w,v)) for w in vec}))
   m=min(c for c,_ in options);d[i,j]=(m,set().union(*(z for c,z in options if c==m)))
 return d[4,4]
hist=Counter();amb=Counter();examples={}
for a,b in product(strings,repeat=2):
 m,v=align(a,b);hist[m]+=1
 if len(v)>1:amb[m]+=1;examples.setdefault(m,{'ref':a,'hyp':b,'optimal_vectors':sorted(v)})
print(json.dumps({'pairs':256,'distance_histogram':dict(sorted(hist.items())),'ambiguous':dict(sorted(amb.items())),'examples':examples},indent=2))

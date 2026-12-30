import itertools,collections,json
cells=list(itertools.product(range(4),repeat=2));steps=[(1,0),(-1,0),(0,1),(0,-1)]
def nb(x):return [(x[0]+a,x[1]+b) for a,b in steps]
def connected(m):
 seen={min(m)};q=list(seen)
 for x in q:
  for y in nb(x):
   if y in m and y not in seen:seen.add(y);q.append(y)
 return seen==m
def desc(m):
 per=sum(y not in m for x in m for y in nb(x))
 spans=sorted(max(x[k] for x in m)-min(x[k] for x in m)+1 for k in (0,1))
 sq=sum({(i,j),(i+1,j),(i,j+1),(i+1,j+1)}<=m for i in range(3) for j in range(3))
 plus=sum(set(nb(x))<=m for x in m)
 return (per,*spans,sq),plus
rows=[]
for n in range(7,11):
 g=collections.defaultdict(dict);c=0
 for comb in itertools.combinations(cells,n):
  m=set(comb)
  if connected(m):
   c+=1;key,p=desc(m);g[key].setdefault(p,comb)
 amb=[(max(v)-min(v),k,v) for k,v in g.items() if len(v)>1]
 gap,k,v=max(amb,key=lambda x:x[0]) if amb else (0,None,{})
 rows.append({'cells':n,'connected':c,'groups':len(g),'ambiguous':len(amb),'gap':gap,'descriptor':k,'witness_min':v[min(v)] if v else None,'witness_max':v[max(v)] if v else None,'plus_min':min(v) if v else None,'plus_max':max(v) if v else None})
print(json.dumps(rows,indent=2))

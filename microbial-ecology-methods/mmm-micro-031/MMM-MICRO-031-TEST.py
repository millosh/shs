import itertools,collections,json
p=[(a,a,a,b) for a in range(3) for b in range(3) if a!=b];results=json.load(open('MMM-MICRO-031-RESULTS.json'))
for n in (3,4):
 d=collections.defaultdict(list)
 for rows in itertools.product(p,repeat=n):
  allitems=sum(rows,());k=tuple(allitems.count(a) for a in range(3))
  mx=0
  for i in range(n):
   items=sum((row for j,row in enumerate(rows) if i!=j),())
   mx=max(mx,sum(a==b for a in items for b in items))
  d[k].append(mx)
 r=results[str(n)]
 assert r['profiles']==6**n and r['pooled_classes']==len(d)
 assert r['examples']=={','.join(map(str,k)):[len(v),min(v),max(v)] for k,v in d.items() if min(v)<max(v)}
 assert r['ambiguous']==len(r['examples'])
print('PASS explicit item allocations and ordered pair matches, both scopes')

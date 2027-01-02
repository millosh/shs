import itertools,collections,json
arcs=list((i,j) for i in range(3) for j in range(4) if i!=j)
def reach(es,start,goal):
 q=[start];seen={start}
 for a in q:
  for i,j in es:
   if i==a and j not in seen:seen.add(j);q.append(j)
 return goal in seen
groups=collections.defaultdict(list)
for bit in range(1<<len(arcs)):
 es=[a for i,a in enumerate(arcs) if bit>>i&1]
 if reach(es,0,1) and reach(es,0,3):groups[len(es)].append((reach(es,1,3),es))
print(json.dumps([{'edges':n,'graphs':len(v),'voice_then_exit':sum(x[0] for x in v),'not_composable':sum(not x[0] for x in v),'failure_example':next((x[1] for x in v if not x[0]),None),'success_example':next((x[1] for x in v if x[0]),None)} for n,v in sorted(groups.items())],indent=2))

import itertools,json,collections
n=6; E=list(itertools.combinations(range(n),2)); P=list(itertools.permutations(range(n)))
classes=collections.defaultdict(dict);closures=set()
for mask in range(1<<len(E)):
 e={E[k] for k in range(len(E)) if mask>>k&1}
 for k in range(n):
  e|={(i,j) for i in range(k) for j in range(k+1,n) if (i,k) in e and (k,j) in e}
 t=tuple(sorted(e))
 if t in closures:continue
 closures.add(t)
 bounds=tuple((1+sum(j==v for i,j in e),n-sum(i==v for i,j in e)) for v in range(n))
 count=sum(all(p.index(i)<p.index(j) for i,j in e) for p in P)
 classes[bounds].setdefault(count,t)
amb=[{'rank_bounds':b,'extension_counts':sorted(d),'min_edges':d[min(d)],'max_edges':d[max(d)]} for b,d in sorted(classes.items()) if len(d)>1]
print(json.dumps({'forward_posets':len(closures),'classes':len(classes),'ambiguous_classes':len(amb),'witnesses':amb},indent=2))

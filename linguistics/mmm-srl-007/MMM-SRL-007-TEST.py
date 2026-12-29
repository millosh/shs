import itertools,collections,json
d=json.load(open('MMM-SRL-007-RESULTS.json'));h=collections.defaultdict(collections.Counter)
for p in itertools.product(range(1,6),repeat=3):
 deg={v:1+p.count(v) for v in range(1,6)};es=[]
 for x in p:
    leaf=min(v for v in deg if deg[v]==1);es.append((leaf,x));deg[leaf]-=1;deg[x]-=1
 es.append(tuple(v for v in deg if deg[v]==1))
 # Every undirected labeled tree has five possible roots; root edge excluded.
 q=[tuple(sorted(e)) for e in es];l=sum(y-x for x,y in q)
 cross=0
 for a,b in itertools.combinations(q,2):
    if len(set(a+b))==4:
     ordered=sorted([(v,0) for v in a]+[(v,1) for v in b]);cross+=([x[1] for x in ordered] in ([0,1,0,1],[1,0,1,0]))
 h[l][cross]+=5
assert sum(sum(v.values()) for v in h.values())==625==d['trees']
assert {str(k):{str(c):n for c,n in v.items()} for k,v in h.items()}==d['distance_crossing_histogram']
assert sum(0 in v and len(v)>1 for v in h.values())==d['mixed_classes']
print('PASS: independent Prüfer-tree enumeration, 625 roots')

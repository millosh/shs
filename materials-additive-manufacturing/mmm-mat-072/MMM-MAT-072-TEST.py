import importlib.util,itertools,json
from pathlib import Path
p=Path(__file__).with_name('MMM-MAT-072-CODE.py')
s=importlib.util.spec_from_file_location('core',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
sets={frozenset([v]) for v in m.grid}
for _ in range(5):
    sets={a|{v} for a in sets for v in m.grid if v not in a and any(abs(v[0]-u[0])+abs(v[1]-u[1])==1 for u in a)}
groups={}
for a in sets:
    cells=sorted(a);d=[[0 if i==j else 1 if abs(x[0]-y[0])+abs(x[1]-y[1])==1 else 99 for j,y in enumerate(cells)] for i,x in enumerate(cells)]
    edges=sum(d[i][j]==1 for i in range(6) for j in range(i))
    for k in range(6):
        for i in range(6):
            for j in range(6): d[i][j]=min(d[i][j],d[i][k]+d[k][j])
    v=sum(d[i][j]-abs(cells[i][0]-cells[j][0])-abs(cells[i][1]-cells[j][1]) for i in range(6) for j in range(i))
    k=(max(x for x,y in a)-min(x for x,y in a)+1,max(y for x,y in a)-min(y for x,y in a)+1,24-2*edges)
    assert m.metrics(cells)==(k,v)
    groups.setdefault(k,[]).append(v)
r=m.run()
assert r['connected_masks']==len(sets)
for x in r['group_results']:
    a=groups[(x['width'],x['height'],x['perimeter'])]
    assert (len(a),min(a),max(a))==(x['count'],x['min_detour'],x['max_detour'])
print(f'PASS: {len(sets)} connected masks by growth enumeration; Floyd-Warshall and group extrema agree.')

import importlib.util,itertools
from pathlib import Path
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('MMM-MAT-073-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
sets={frozenset([x]) for x in m.grid}
r=m.run()
for n in range(2,8):
 sets={a|{v} for a in sets for v in m.grid if v not in a and any(abs(v[0]-u[0])+abs(v[1]-u[1])==1 for u in a)}
 if n<6:continue
 for a in sets:
    c=sorted(a);edges=[(u,v) for u,v in itertools.combinations(c,2) if abs(u[0]-v[0])+abs(u[1]-v[1])==1]
    count=0
    for e in itertools.combinations(edges,n-1):
        blocks=[{x} for x in c]
        for u,v in e:
            l=next(b for b in blocks if u in b);rr=next(b for b in blocks if v in b)
            if l==rr:break
            blocks.remove(l);blocks.remove(rr);blocks.append(l|rr)
        else:count+=len(blocks)==1
    assert m.metrics(c)[1]==count
 assert r[str(n)]['connected_masks']==len(sets)
print('PASS: growth-generated six- and seven-cell masks and explicit spanning trees agree with determinant.')

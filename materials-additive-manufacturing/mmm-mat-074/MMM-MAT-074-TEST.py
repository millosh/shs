import runpy,itertools
from collections import defaultdict
m=runpy.run_path('MMM-MAT-074-CODE.py')
grid={(r,c) for r in range(4) for c in range(4)}
def neighbors(s):return {(r+a,c+b) for r,c in s for a,b in ((1,0),(-1,0),(0,1),(0,-1))}&grid
def cc(s):
    todo=set(s);parts=0
    while todo:
        parts+=1;q=[todo.pop()]
        for v in q:
            nxt=neighbors({v})&todo;todo-=nxt;q.extend(nxt)
    return parts
levels={frozenset({v}) for v in grid}
for n in range(2,8):
    levels={s|{p} for s in levels for p in neighbors(s)-s}
    if n not in (6,7):continue
    g=defaultdict(list)
    for s in levels:
        p=sum(4-len(neighbors({v})&s) for v in s)
        k=(max(c for r,c in s)-min(c for r,c in s)+1,max(r for r,c in s)-min(r for r,c in s)+1,p,sum(cc(s-{v})>1 for v in s))
        g[k].append(sum(cc(s-set(v))>1 for v in itertools.combinations(s,2)))
    rows=m['census'](n);assert len(rows)==len(g)
    for r in rows:
        v=g[tuple(r['group'])];assert len(v)==r['count'] and min(v)==r['min_pair_disconnect'] and max(v)==r['max_pair_disconnect']
print('PASS: independent connected growth and component counts; all six/seven-cell groups and extrema.')

from itertools import combinations
from collections import deque, defaultdict
import json
grid=tuple((i,j) for i in range(4) for j in range(4))
def dist(a,b): return sum(abs(x-y) for x,y in zip(a,b))
def metrics(cells):
    s=set(cells); totals=0
    for a in cells:
        d={a:0}; q=deque([a])
        while q:
            u=q.popleft()
            for v in s:
                if v not in d and dist(u,v)==1: d[v]=d[u]+1;q.append(v)
        if len(d)!=len(s): return None
        totals+=sum(d.values())
    perimeter=sum(4-sum(dist(a,b)==1 for b in s) for a in s)
    w=1+max(x for x,y in s)-min(x for x,y in s)
    h=1+max(y for x,y in s)-min(y for x,y in s)
    return (w,h,perimeter),totals//2-sum(dist(a,b) for a,b in combinations(cells,2))
def run():
    groups=defaultdict(list)
    for cells in combinations(grid,6):
        m=metrics(cells)
        if m is not None: groups[m[0]].append((m[1],cells))
    spread=[]
    for k,a in sorted(groups.items()):
        low,high=min(a),max(a)
        spread.append(dict(width=k[0],height=k[1],perimeter=k[2],count=len(a),min_detour=low[0],max_detour=high[0],min_witness=low[1],max_witness=high[1]))
    return dict(connected_masks=sum(map(len,groups.values())),groups=len(groups),groups_with_distinct_detours=sum(x['min_detour']!=x['max_detour'] for x in spread),max_detour=max(x['max_detour'] for x in spread),group_results=spread)
if __name__=='__main__': print(json.dumps(run(),indent=2))

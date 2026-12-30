from itertools import combinations
from collections import defaultdict,deque
import json
grid=tuple((i,j) for i in range(4) for j in range(4))
def dist(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])
def det(a):
    # small exact integer matrix; determinant by Leibniz expansion through row recursion.
    if not a:return 1
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in a[1:]]) for j,v in enumerate(a[0]) if v)
def metrics(c):
    n=len(c);edges=[(i,j) for i,j in combinations(range(n),2) if dist(c[i],c[j])==1]
    adj=[set() for _ in c]
    for i,j in edges:adj[i].add(j);adj[j].add(i)
    seen={0};q=deque([0])
    while q:
        for j in adj[q.popleft()]-seen:seen.add(j);q.append(j)
    if len(seen)!=n:return None
    mat=[[len(adj[i]) if i==j else -int(j in adj[i]) for j in range(n-1)] for i in range(n-1)]
    k=(1+max(x for x,y in c)-min(x for x,y in c),1+max(y for x,y in c)-min(y for x,y in c),4*n-2*len(edges))
    return k,det(mat)
def census(n):
    g=defaultdict(list)
    for c in combinations(grid,n):
        a=metrics(c)
        if a:g[a[0]].append((a[1],c))
    return {'connected_masks':sum(map(len,g.values())),'groups_with_variable_tree_counts':sum(min(a)[0]!=max(a)[0] for a in g.values()),'groups':[dict(width=k[0],height=k[1],perimeter=k[2],count=len(a),min_trees=min(a)[0],max_trees=max(a)[0],min_witness=min(a)[1],max_witness=max(a)[1]) for k,a in sorted(g.items())]}
def run():return {str(n):census(n) for n in (6,7)}
if __name__=='__main__':print(json.dumps(run(),indent=2))

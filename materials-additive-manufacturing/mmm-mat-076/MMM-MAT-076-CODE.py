"""Virtual mask geodesic path multiplicity; no material property claims."""
from itertools import combinations
from collections import deque,defaultdict
import json
N=4
def adj(v):return [w for w in range(N*N) if abs(v//N-w//N)+abs(v%N-w%N)==1]
def descriptor(mask):
    s=set(mask);distance_sum=multi=0
    for a in sorted(s):
        dist={a:0};paths={a:1};q=deque([a])
        while q:
            v=q.popleft()
            for w in adj(v):
                if w not in s:continue
                if w not in dist:dist[w]=dist[v]+1;paths[w]=0;q.append(w)
                if dist[w]==dist[v]+1:paths[w]+=paths[v]
        if len(dist)!=len(s):return None
        for b in s:
            if b>a:distance_sum+=dist[b];multi+=paths[b]>1
    perimeter=sum(4-sum(w in s for w in adj(v)) for v in s)
    span=sorted((max(v//N for v in s)-min(v//N for v in s)+1,max(v%N for v in s)-min(v%N for v in s)+1))
    return (perimeter,*span,distance_sum),multi
out=[]
for size in (6,7,8):
    groups=defaultdict(dict);connected=0
    for s in combinations(range(16),size):
        d=descriptor(s)
        if d is None:continue
        connected+=1;key,m=d;groups[key].setdefault(m,s)
    ambiguous=[(max(vals)-min(vals),key,vals) for key,vals in groups.items() if len(vals)>1]
    gap,key,vals=max(ambiguous,key=lambda t:(t[0],t[1])) if ambiguous else (0,max(groups),groups[max(groups)])
    out.append({'size':size,'connected_masks':connected,'descriptor_groups':len(groups),'ambiguous_groups':len(ambiguous),'max_multiplicity_gap':gap,'descriptor':key,'min_count':min(vals),'max_count':max(vals),'min_mask':vals[min(vals)],'max_mask':vals[max(vals)]})
print(json.dumps(out,indent=2))

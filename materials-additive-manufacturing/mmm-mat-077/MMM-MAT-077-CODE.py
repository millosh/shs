"""Purely virtual 1x1 and 2x2 square motif partition; no physical fabrication."""
from itertools import combinations
from collections import defaultdict
import json
N=4
patches=[frozenset((4*r+c,4*r+c+1,4*r+c+4,4*r+c+5)) for r in range(3) for c in range(3)]
def neighbors(v):return {w for w in range(16) if abs(v//4-w//4)+abs(v%4-w%4)==1}
def connected(s):
    seen={min(s)}
    while True:
        a=seen|set().union(*(neighbors(v)&s for v in seen))
        if a==seen:return a==s
        seen=a
def descriptor(s):
    p=[q for q in patches if q<=s];k=0
    # Exhaustive candidate subsets, count only disjoint blocks.
    for j in range(1,len(p)+1):
        if any(len(set().union(*sel))==4*j for sel in combinations(p,j)):k=j
    peri=sum(4-len(neighbors(v)&s) for v in s)
    spans=tuple(sorted((max(v//4 for v in s)-min(v//4 for v in s)+1,max(v%4 for v in s)-min(v%4 for v in s)+1)))
    return (peri,*spans,len(p)),k
rows=[]
for n in (8,9,10,11,12):
    g=defaultdict(dict);count=0
    for m in combinations(range(16),n):
        s=set(m)
        if not connected(s):continue
        count+=1;k,v=descriptor(s);g[k].setdefault(v,m)
    ambiguous=[(max(z)-min(z),k,z) for k,z in g.items() if len(z)>1]
    if ambiguous:
        gap,key,z=max(ambiguous,key=lambda q:(q[0],q[1]))
    else:
        gap,key,z=0,max(g),g[max(g)]
    lo,hi=min(z),max(z)
    rows.append({'cells':n,'connected_masks':count,'groups':len(g),'ambiguous_groups':len(ambiguous),'max_patch_count_gap':gap,'descriptor':key,'min_disjoint_patches':lo,'max_disjoint_patches':hi,'min_mask':z[lo],'max_mask':z[hi],'part_counts':[n-3*hi,n-3*lo]})
print(json.dumps(rows,indent=2))

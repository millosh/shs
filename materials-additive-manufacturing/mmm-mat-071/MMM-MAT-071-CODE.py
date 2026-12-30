"""Virtual decorative grid: independent marker-site count, no manufacturing claims."""
from itertools import combinations
from collections import defaultdict,Counter
import json
G=tuple((i,j) for i in range(4) for j in range(4))
def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def connected(S):
    seen={min(S)}
    while True:
        n=seen|{b for a in seen for b in S if adj(a,b)}
        if n==seen:return n==S
        seen=n
def key(S):
    p=4*len(S)-2*sum(adj(a,b) for a,b in combinations(S,2))
    return max(a[0] for a in S)-min(a[0] for a in S)+1,max(a[1] for a in S)-min(a[1] for a in S)+1,p
def alpha(S):return max(k for k in range(len(S)+1) if any(not any(adj(a,b) for a,b in combinations(T,2)) for T in combinations(S,k)))
def calc():
    h=defaultdict(Counter)
    for T in combinations(G,6):
        S=set(T)
        if connected(S):h[key(S)][alpha(S)]+=1
    return h
if __name__=='__main__':
    h=calc();print(json.dumps({'scope':'all connected six-cell subsets of 4x4; each marker consumes one cell, no two markers orthogonally adjacent','masks':sum(sum(v.values()) for v in h.values()),'summary_classes':len(h),'ambiguous_classes':sum(len(v)>1 for v in h.values()),'histograms':[{'width_height_perimeter':k,'marker_capacity_counts':dict(sorted(v.items()))} for k,v in sorted(h.items())]},indent=2))

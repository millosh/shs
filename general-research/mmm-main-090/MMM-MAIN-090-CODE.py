"""Exact representation on six anonymous features and six equally costly units."""
from itertools import combinations
from collections import defaultdict, Counter
import json
E=list(combinations(range(6),2))
def cover(edges):
    for k in range(1,len(edges)+1):
        if any(len(set().union(*map(set,c)))==6 for c in combinations(edges,k)):
            return k
def census():
    groups=defaultdict(dict);counts=Counter()
    for es in combinations(E,6):
        d=tuple(sum(i in e for e in es) for i in range(6))
        if not min(d):continue
        k=cover(es);counts[k]+=1
        groups[d].setdefault(k,es)
    ambiguous=[(d,v) for d,v in groups.items() if len(v)>1]
    d,v=max(ambiguous,key=lambda p:max(p[1])-min(p[1]))
    return dict(graphs=sum(counts.values()),histogram=dict(counts),degree_classes=len(groups),ambiguous_classes=len(ambiguous),maximum_gap=max(v)-min(v),witness=dict(degree=d,solutions=v))
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))

"""Exact fair independently segregating groups; no biological data."""
import json
from collections import Counter, defaultdict
from fractions import Fraction as F

def partitions(n, m=1):
    if n==0:
        yield ()
    for i in range(m,n+1):
        for p in partitions(n-i,i): yield (i,)+p

def dist(p):
    d=Counter({0:1})
    for s in p:
        nd=Counter()
        for k,v in d.items():
            nd[k]+=v; nd[k+s]+=v
        d=nd
    return {k:F(v,2**len(p)) for k,v in d.items()}

def run():
    groups=defaultdict(list)
    total=0
    for n in range(2,13):
        for p in partitions(n):
            total+=1
            d=dist(p)
            tail=sum(v for k,v in d.items() if 2*abs(2*k-n)>=n)
            groups[n,sum(s*s for s in p)].append((p,tail))
    amb=[(key,v) for key,v in groups.items() if len({q for _,q in v})>1]
    key,v=max(amb,key=lambda x:max(q for _,q in x[1])-min(q for _,q in x[1]))
    return dict(profiles=total,moment_cells=len(groups),tail_ambiguous_cells=len(amb),
                ambiguous_profiles=sum(len(v) for _,v in amb),
                max_gap=str(max(q for _,q in v)-min(q for _,q in v)),
                witness_cell=key,witness=[(p,str(q)) for p,q in v])
if __name__=='__main__': print(json.dumps(run(),indent=2))

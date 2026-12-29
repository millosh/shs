"""Exact anonymous frequency-spectrum recovery under finite subsampling."""
from math import comb
from collections import Counter
from fractions import Fraction
import json
def parts(n,lo=1):
    if not n:yield ()
    for x in range(lo,n+1):
        for t in parts(n-x,x):yield (x,)+t
def miss(p,n):
    N=sum(p)
    return [sum(comb(N-a,k) for a in p) for k in range(N+1)]
def inverse(N,m):
    f=[0]*(N+1)
    for j in range(N-1,-1,-1):
        f[j]=m[j]-sum(comb(k,j)*f[k] for k in range(j+1,N))
    return tuple(a for a in range(1,N+1) for _ in range(f[N-a]))
def census(N=18):
    ps=list(parts(N)); assert all(inverse(N,miss(p,N))==p for p in ps)
    keys=[(len(p),tuple(miss(p,N))) for p in ps]
    rows=[]
    for d in range(1,N+1):
        c=Counter((s,m[:d+1]) for s,m in keys)
        rows.append(dict(depth=d,classes=len(c),ambiguous=sum(v>1 for v in c.values()),largest=max(c.values())))
    groups={}
    for p,(s,m) in zip(ps,keys):groups.setdefault((s,m[:4]),[]).append(p)
    w=next(v for v in groups.values() if len(v)>1)
    return dict(N=N,partitions=len(ps),prefix=rows,witness=[dict(counts=p,expected=[str(Fraction(len(p)*comb(N,k)-m,comb(N,k))) for k,m in enumerate(miss(p,N))]) for p in w[:2]])
if __name__=='__main__':print(json.dumps(census(),indent=2,sort_keys=True))

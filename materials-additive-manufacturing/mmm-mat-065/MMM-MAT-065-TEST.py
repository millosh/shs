from itertools import product
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAT-065-CODE.py')))
actual={(k,s):v for k,v,s in m['cases']()}
def nbr(i):return {j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1}
g={frozenset([i]) for i in range(16)}
for _ in range(5):g={s|{j} for s in g for i in s for j in nbr(i)-s}
for s in g:
    a=sorted(s);p=sum(4-len(nbr(i)&s) for i in a)
    pts=tuple(divmod(i,4) for i in a);spans=tuple(sorted(max(x)-min(x)+1 for x in zip(*pts)))
    covers=[sum(1<<a.index(j) for j in (nbr(i)|{i})&s) for i in a]
    d=6
    for mask in range(1,64):
        u=0
        for i,c in enumerate(covers):
            if mask>>i&1:u|=c
        if u==63:d=min(d,mask.bit_count())
    assert actual.pop(((p,spans),pts))==d
assert not actual and len(g)==496
print('PASS independent connected growth and bitmask domination oracle for 496 masks')

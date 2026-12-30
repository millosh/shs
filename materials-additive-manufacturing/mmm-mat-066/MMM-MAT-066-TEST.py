from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAT-066-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
def nbr(i):return {j for j in range(16) if (i//4==j//4 and abs(i-j)==1) or abs(i-j)==4}
g={frozenset([i]) for i in range(16)}
for _ in range(5):g={s|{j} for s in g for i in s for j in nbr(i)-s}
for s in g:
 p=sum(4-len(nbr(i)&s) for i in s)
 pts=tuple(divmod(i,4) for i in sorted(s));spans=tuple(sorted(max(x)-min(x)+1 for x in zip(*pts)))
 b=sum(1<<i for i in s);sl=[7<<i for i in range(16) if i%4<=1]+[273<<i for i in range(8)]
 sl=[v for v in sl if b&v==v]
 n=0 if not sl else 2 if any((b^v) in sl for v in sl) else 1
 assert actual.pop(pts)==((p,spans),n)
assert not actual and len(g)==496
print('PASS 496 connected masks via growth and complementary bitmask slots')

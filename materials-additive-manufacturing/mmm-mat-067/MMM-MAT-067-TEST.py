from runpy import run_path
from pathlib import Path
from itertools import combinations
m=run_path(str(Path(__file__).with_name('MMM-MAT-067-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
def nbr(i):return {j for j in range(16) if (i//4==j//4 and abs(i-j)==1) or abs(i-j)==4}
g={frozenset([i]) for i in range(16)}
for _ in range(5):g={s|{j} for s in g for i in s for j in nbr(i)-s}
good=[]
for mask in range(65536):
 rows=[mask>>(4*i)&15 for i in range(4)]
 cols=[sum((mask>>(4*i+j)&1)<<i for i in range(4)) for j in range(4)]
 def contiguous(x):return x==0 or (x//(x&-x)) in (1,3,7,15)
 if all(contiguous(x) for x in rows+cols):good.append(mask)
for s in g:
 p=sum(4-len(nbr(i)&s) for i in s)
 pts=tuple(divmod(i,4) for i in sorted(s));spans=tuple(sorted(max(x)-min(x)+1 for x in zip(*pts)))
 b=sum(1<<i for i in s);v=min(x.bit_count()-6 for x in good if x&b==b)
 assert actual.pop(pts)==((p,spans),v)
assert not actual and len(g)==496
print('PASS 496 connected masks by connected growth and all 65536 candidate supersets')

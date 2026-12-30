from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAIN-132-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
neighbors=[sum(1<<j for j in range(16) if (i//4==j//4 and abs(i-j)==1) or abs(i-j)==4) for i in range(16)]
def expand(s):
 n=s
 for i in range(16):
  if s>>i&1:n|=neighbors[i]
 return n
for s in range(1<<16):
 if s.bit_count()!=6:continue
 c=sum((neighbors[i]&~s).bit_count() for i in range(16) if s>>i&1)
 a=expand(s);b=expand(a)
 pts=tuple(divmod(i,4) for i in range(16) if s>>i&1)
 assert actual.pop(pts)==((c,a.bit_count()-6),b.bit_count()-6)
assert not actual and m['run']()['cases']==8008
print('PASS all 8008 masks against bitmask dilation and edge counts')

from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-BIO-035-CODE.py')))
actual={s:(k,v) for k,v,s in m['cases']()}
N=[sum(1<<j for j in range(16) if (i//4==j//4 and abs(i-j)==1) or abs(i-j)==4) for i in range(16)]
blocks=[51<<i for i in range(11) if i%4<3]
for s in range(1<<16):
 if s.bit_count()!=8:continue
 p=sum(4-(N[i]&s).bit_count() for i in range(16) if s>>i&1)
 u=s;c=0
 while u:
  t=u&-u;c+=1
  while True:
   a=t
   for i in range(16):
    if t>>i&1:a|=N[i]&s
   if t==a:break
   t=a
  u&=~t
 v=sum(s&b==b for b in blocks)
 assert actual.pop(tuple(divmod(i,4) for i in range(16) if s>>i&1))==((p,c),v)
assert not actual and m['run']()['cases']==12870
print('PASS all 12870 binary masks against bitmask connected components and blocks')

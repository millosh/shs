"""Independent bitset flood and reverse census of connected supersets."""
from itertools import combinations
from collections import Counter
import json
from pathlib import Path
FULL=65535;L=0x1111;R=0x8888
def step(x,diagonal):
 h=((x&~L)>>1)|((x&~R)<<1)
 z=h|(x>>4)|(x<<4)
 if diagonal:z|=(h>>4)|(h<<4)
 return z&FULL
def comp(x,diag=False):
 n=0
 while x:
  v=x&-x
  while True:
   a=v|(step(v,diag)&x)
   if a==v:break
   v=a
  x^=v;n+=1
 return n
target={m:comp(m) for m in range(1<<16) if m.bit_count()==5 and comp(m,True)==1}
best={}
for m in range(1<<16):
 k=m.bit_count()
 if not 5<=k<=9 or comp(m)!=1:continue
 cells=[i for i in range(16) if m>>i&1]
 for z in combinations(cells,5):
  v=sum(1<<i for i in z)
  if v in target:best[v]=min(best.get(v,5),k-5)
assert set(best)==set(target)
h=Counter((target[m],best[m]) for m in target)
x=json.loads(Path('MMM-MAT-042-RESULTS.json').read_text())
assert h==Counter({(r['edge_components'],r['min_added']):r['count'] for r in x['histogram']})
assert len(target)==x['eight_connected'] and sum(k==1 for k in target.values())==x['four_connected']
print('PASS: independent bitmask flood and reverse connected-superset census, full exact histogram')

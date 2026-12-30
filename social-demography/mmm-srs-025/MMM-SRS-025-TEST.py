from itertools import product
from fractions import Fraction as F
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRS-025-CODE.py')));a=m['run']()
M,W,UM,UW,NM,NW=[m[k] for k in ['M','W','UM','UW','NM','NW']]
assert (NM,NW)==(2739739,2951812) and NM+NW==5691551
z=[]
for i,j in product(range(4),repeat=2):
 d=[F(x+(UM if i==k else 0),NM)-F(y+(UW if j==k else 0),NW) for k,(x,y) in enumerate(zip(M,W))]
 assert [k for k,x in enumerate(d) if x>0]==a['positive_indices']
 z.append(sum(abs(x) for x in d)/2)
assert [str(min(z)),str(max(z))]==a['tv_bounds']
print('PASS 16 extreme unknown allocations and sign-stability check; affine TV on entire allocation simplex')

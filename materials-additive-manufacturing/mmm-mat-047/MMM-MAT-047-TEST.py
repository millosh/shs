import runpy
from itertools import combinations,product
m=runpy.run_path('MMM-MAT-047-CODE.py');ss=m['shapes']();r=m['solve']()
assert len(ss)==18 # one-sided pentominoes
def placements(s):
 return [{(x+i,y+j) for x,y in s} for i,j in product(range(5),repeat=2) if all(x+i<5 and y+j<5 for x,y in s)]
for c in (0,1):
 a=b=0
 for s in ss:
  p=placements(s);q=[t for v in m['rots'](s) for t in placements(v)]
  def ok(P,Q):
   for x in P:
    forbidden=x|({(i+h,j+k) for i,j in x for h,k in [(0,1),(0,-1),(1,0),(-1,0)]} if c else set())
    if any(not forbidden&y for y in Q):return True
   return False
  a+=ok(p,p);b+=ok(p,q)
 assert (a,b)==(r[str(c)]['translation_only'],r[str(c)]['quarter_rotation'])
print('PASS 18 one-sided pentomino classes; all board translations and rotated placements independently checked')

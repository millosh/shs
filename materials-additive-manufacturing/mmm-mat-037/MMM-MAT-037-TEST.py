from fractions import Fraction as F
import json
j=json.load(open('MMM-MAT-037-RESULTS.json'))
# Count crossed seams analytically: (N/w-1)*N horizontal; similarly vertical.
for name,(w,h) in {'square':(2,2),'horizontal':(4,1),'vertical':(1,4)}.items():
 for d,k in [('horizontal',w),('vertical',h)]:
  cross=(8//k-1)*8;inside=56-cross
  hist={str(a):n for a,n in [(4,inside),(8,cross)] if n}
  assert j['layout_directions'][name][d]['footprint_histogram']==hist
  assert F(j['layout_directions'][name][d]['mean_area_cells'])==F(4*inside+8*cross,56)
for p,r in j['direction_mixture'].items():
 p=F(p);pred={'vertical'} if p<F(1,3) else {'horizontal'} if p>F(2,3) else {'square'}
 if p==F(1,3):pred.add('vertical')
 if p==F(2,3):pred.add('horizontal')
 assert set(r['winners'])==pred
print('PASS: seam-count formula; exact means; directional breakpoints')

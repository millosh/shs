import unittest,runpy,itertools
from fractions import Fraction as F
m=runpy.run_path('MMM-MAT-023-CODE.py')
class Checks(unittest.TestCase):
 def test_corner_projection(self):
  for w,h,W,H,p in itertools.product(range(1,7),range(1,7),range(2,8),range(2,8),(F(0),F(1,4))):
   if w<h:continue
   for c,s in m['ANGLES']:
    self.assertEqual(c*c+s*s,1)
    pts=[(x*c-y*s,x*s+y*c) for x,y in itertools.product((0,w),(0,h))]
    xs,ys=zip(*pts);oracle=max(xs)-min(xs)<=W-2*p and max(ys)-min(ys)<=H-2*p
    self.assertEqual(m['fits'](w,h,W,H,p,c,s),oracle)
 def test_witness(self):
  a=m['study']()['witness'];self.assertTrue(a['zero_margin_fit']);self.assertFalse(a['quarter_margin_fit'])
  self.assertFalse(any(m['fits'](6,1,5,5,F(0),c,s) for c,s in m['ANGLES'][:2]))
 def test_counts(self):
  a=m['study']();self.assertEqual(a['fixtures'],1512);self.assertEqual(sum(a['counts'][k] for k in ('orthogonal_fit','rotation_only_fit','no_tested_fit')),1512)
if __name__=='__main__':unittest.main()

import runpy,unittest
from fractions import Fraction as F
from itertools import product
m=runpy.run_path('MMM-MAT-020-CODE.py')
class Oracle(unittest.TestCase):
 def test_corners(self):
  for row in m['run']()['cases']:
   d,r=F(row['distance_mm']),F(row['radius_mm']);e=F(1,10);b=F(1,20)
   # Attaining endpoints along the inter-center axis (all d>2e).
   vals=[d+y-x-r-u-r-v for x,y,u,v in product((-e,e),(-e,e),(F(0),b),(F(0),b))]
   self.assertEqual(min(vals),F(row['independent_shift_lower_mm']))
   self.assertEqual(min(d+r0-r0-r-u-r-v for r0,u,v in product((-e,e),(F(0),b),(F(0),b))),F(row['common_center_shift_lower_mm']))
 def test_sign(self):self.assertEqual([r['independent_geometric_separation_guaranteed'] for r in m['run']()['cases']],[True,True,False,False])
 def test_common_advantage(self):
  for row in m['run']()['cases']:self.assertEqual(F(row['common_center_shift_lower_mm'])-F(row['independent_shift_lower_mm']),F(1,5))
if __name__=='__main__':unittest.main()

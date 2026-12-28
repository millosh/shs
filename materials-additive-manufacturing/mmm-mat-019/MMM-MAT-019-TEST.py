import runpy,unittest,math
from fractions import Fraction as F
m=runpy.run_path('MMM-MAT-019-CODE.py')
class Oracle(unittest.TestCase):
 def test_area(self):
  for w,h in [(8,4),(4,2),(2,1)]:
   r=.4; by_parts=(w-2*r)*h+2*r*(h-2*r)+math.pi*r*r
   lo,hi=map(F,m['estimate'](F(w),F(h),F(2,5))['area_loss_mm2_bracket'])
   self.assertLessEqual(float(lo),w*h-by_parts);self.assertGreaterEqual(float(hi),w*h-by_parts)
 def test_scaling(self):
  a,b,c=[m['estimate'](F(w),F(h),F(2,5)) for w,h in [(8,4),(4,2),(2,1)]]
  self.assertEqual([F(s)*4 for s in a['relative_loss_percent_bracket']],[F(s) for s in b['relative_loss_percent_bracket']])
  self.assertEqual([F(s)*4 for s in b['relative_loss_percent_bracket']],[F(s) for s in c['relative_loss_percent_bracket']])
 def test_infeasible(self):self.assertEqual(m['estimate'](F(1),F(1,2),F(2,5)),{'feasible':False})
 def test_pi(self):self.assertLess(float(m['PI_LO']),math.pi);self.assertGreater(float(m['PI_HI']),math.pi)
if __name__=='__main__':unittest.main()

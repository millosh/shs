import unittest
from fractions import Fraction as F
from mat_001 import run
class Test(unittest.TestCase):
 def test_independent_strip_area(self):
    r=run()
    for x in r['rows']:
      l=F(x['minimum_wall_preserving_outer_mm']);t=F(x['wall_mm'])
      self.assertEqual(F(x['wall_preserving_volume_mm3']),2*(2*l*t+2*(l-2*t)*t))
      self.assertEqual(l-2*t,2)
 def test_two_perimeter(self):
    x=run()['rows'][1];self.assertEqual(F(x['minimum_uniform_outer_mm']),10);self.assertEqual(F(x['minimum_wall_preserving_outer_mm']),F('3.8'));self.assertEqual(F(x['wall_preserving_volume_mm3']),F('20.88'))
 def test_feasibility_and_replay(self):
    for x in run()['rows']:
      l=F(x['minimum_uniform_outer_mm']);t=F(x['uniform_wall_mm'])
      self.assertGreaterEqual(t,F(x['wall_mm']));self.assertGreaterEqual(l-2*t,2)
    self.assertEqual(run(),run())
if __name__=='__main__':unittest.main(verbosity=2)

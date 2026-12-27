import unittest,runpy,itertools
from pathlib import Path
from fractions import Fraction as F
m=runpy.run_path(str(Path(__file__).with_name('MMM-MAT-002-CODE.py')))
class Check(unittest.TestCase):
 def test_corners(self):
    for r in m['run']()['rows']:
      e=F(r['per_part_error_mm']);p=F(r['pin_diameter_mm'])
      for nominal,key in [(F(r['scaled_gap_mm']),'uniform_min_gap_mm'),(F('0.3'),'fixed_min_gap_mm')]:
        actual=[(p+nominal+h)-(p+s) for h,s in itertools.product((-e,e),repeat=2)]
        self.assertEqual(min(actual),F(r[key]))
 def test_minimum(self):
    for r in m['run']()['rows']:
      e=F(r['per_part_error_mm']);c=F(r['required_gap_mm'])
      self.assertEqual(c-2*e,F('0.1'))
      self.assertLess(c-F('0.001')-2*e,F('0.1'))
 def test_scaling(self):
    r=m['run']()['rows'];self.assertEqual(len(r),9)
    self.assertEqual(sum(x['uniform_meets_target'] for x in r),5)
if __name__=='__main__':unittest.main(verbosity=2)

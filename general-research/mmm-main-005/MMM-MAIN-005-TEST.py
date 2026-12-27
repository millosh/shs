import unittest,runpy
from pathlib import Path
from fractions import Fraction as F
m=runpy.run_path(str(Path(__file__).with_name('MMM-MAIN-005-CODE.py')))
class Check(unittest.TestCase):
 def test_intervals(self):
    for row in m['run']()['rows']:
      d=row['distance'];e=F(1,16);p=F(1,d);q=F(1,d*d)
      self.assertEqual(max(p-e,q-e)>min(p+e,q+e),row['separable_at_epsilon_1_16'])
 def test_boundary(self):
    for r in m['run']()['rows']:
      e=F(r['strict_epsilon_threshold'])
      self.assertEqual(F(r['model_1'])-e,F(r['model_2'])+e)
 def test_farther_not_always_better(self):
    g=[F(r['gap']) for r in m['run']()['rows']]
    self.assertEqual(max(g),F(1,4));self.assertGreater(g[1],g[3])
if __name__=='__main__':unittest.main(verbosity=2)

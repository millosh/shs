import unittest
from fractions import Fraction as F
from bio_001 import run
class Test(unittest.TestCase):
 def test_analytic_oracle(self):
    for r in run()['rows']:
      n=r['replicates'];self.assertEqual(F(r['independent_mse']),F(4,n));self.assertEqual(F(r['shared_offset_mse']),9+F(4,n))
 def test_means_zero(self):
    self.assertTrue(all(F(r['mean_independent'])==F(r['mean_shared'])==0 for r in run()['rows']))
 def test_floor_and_replay(self):
    self.assertTrue(all(F(r['shared_offset_mse'])>9 for r in run()['rows']));self.assertEqual(run(),run())
if __name__=='__main__':unittest.main(verbosity=2)

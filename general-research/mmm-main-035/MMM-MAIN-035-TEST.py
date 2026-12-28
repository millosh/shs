import unittest,runpy,math
from fractions import Fraction as F
m=runpy.run_path('MMM-MAIN-035-CODE.py')
class Tests(unittest.TestCase):
 def test_stars_bars(self):
  self.assertEqual(len(m['states']()),math.comb(10,3));self.assertEqual(len(m['states']()),120)
 def test_output_bounds(self):
  r=m['run']
  for o in range(1,9):
   b=r()['output_only'][str(o)];self.assertEqual(F(b['min']),F(o,8));self.assertEqual(F(b['max']),1);self.assertEqual(b['distinct'],9-o)
 def test_input_storage_bounds(self):
  r=m['run']()
  for k,b in r['output_and_storage'].items():
   o,s=map(int,k.split(','));self.assertEqual(F(b['min']),F(o,8));self.assertEqual(F(b['max']),F(o,o+s))
  self.assertTrue(all(b['distinct']==1 for b in r['output_and_input'].values()))
if __name__=='__main__':unittest.main()

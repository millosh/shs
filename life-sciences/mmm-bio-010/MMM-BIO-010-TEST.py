import unittest,runpy,itertools
from fractions import Fraction as F
m=runpy.run_path('MMM-BIO-010-CODE.py')
class Tests(unittest.TestCase):
 def test_integer_expansion(self):
  for a,b,c,d,i,j in itertools.product(range(1,6),range(1,6),range(1,6),range(1,6),range(1,4),range(1,4)):
   x,y,z=m['decompose'](a,b,c,d,F(i,4),F(j,4))
   before=sum([a]*i+[b]*(4-i));after=sum([c]*j+[d]*(4-j))
   self.assertEqual(x,F(after-before,4));self.assertEqual(x,y+z)
 def test_counterexample(self):
  self.assertEqual(m['decompose'](1,3,2,4,F(1,4),F(3,4)),(F(0),F(1),F(-1)))
  self.assertEqual(m['decompose'](1,4,2,4,F(1,4),F(3,4))[0],F(-3,4))
  self.assertEqual(m['decompose'](1,4,2,5,F(1,4),F(3,4))[0],F(-1,2))
 def test_symmetry(self):
  c=m['run']();self.assertEqual(c['fixtures'],5625);self.assertEqual(c['both_increase_bulk_decrease'],c['both_decrease_bulk_increase']);self.assertEqual(c['fixed_weights_reversals'],0)
if __name__=='__main__':unittest.main()

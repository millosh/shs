import unittest,runpy,itertools
from fractions import Fraction as F
m=runpy.run_path('MMM-MICRO-009-CODE.py')
class Tests(unittest.TestCase):
 def test_independent_integer_oracle(self):
  for i,j in itertools.product(range(1,9),repeat=2):
   # 8 occupancy states and 8×8 independent detection-state pairs
   counts=[0]*4
   for occupied,u,v in itertools.product(range(8),repeat=3):
    x=occupied<i and u<j;y=occupied<i and v<j
    counts[2*x+y]+=1
   p=tuple(F(x,512) for x in counts)
   self.assertEqual(p,m['joint'](F(i,8),F(j,8),F(j*j,64)))
   q=p[2]+p[3];self.assertEqual(p[3]/q,F(j,8));self.assertEqual(q*q/p[3],F(i,8))
 def test_dependent_counterexample(self):
  self.assertEqual(m['joint'](F(1,2),F(1,2),F(1,4)),m['joint'](F(1),F(1,4),F(1,8)))
 def test_summary(self):
  c=m['run']();self.assertEqual(c['joint_independent_classes'],64);self.assertEqual(c['joint_independent_ambiguous'],0);self.assertGreater(c['dependent_ambiguous_classes'],0)
if __name__=='__main__':unittest.main()

import runpy,unittest
from itertools import product
from fractions import Fraction as F
m=runpy.run_path('MMM-MAIN-041-CODE.py')
class Oracle(unittest.TestCase):
 def test_interval(self):
  both=0
  for r in product((0,1,None),repeat=4):
   l=F(sum(x==1 for x in r[2:])-sum(x!=0 for x in r[:2]),2)
   u=F(sum(x!=0 for x in r[2:])-sum(x==1 for x in r[:2]),2)
   v=m['values'](r);self.assertEqual((min(v),max(v)),(l,u));both+=l<0<u
  self.assertEqual(m['run']()['both_signs_possible'],both)
 def test_points(self):self.assertEqual(m['run']()['point_identified'],2**4);self.assertEqual(m['run']()['report_patterns'],3**4)
 def test_witness(self):self.assertEqual(set(m['run']()['example_possible_contrasts']),{'-1/2','0','1/2'})
if __name__=='__main__':unittest.main()

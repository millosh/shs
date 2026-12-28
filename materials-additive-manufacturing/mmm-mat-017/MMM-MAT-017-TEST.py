import unittest,runpy,itertools
from fractions import Fraction as F
m=runpy.run_path('MMM-MAT-017-CODE.py')
class Tests(unittest.TestCase):
 def test_integer_oracle(self):
  # centi-mm, slope percentage integer and offset centi-mm
  for s,b,e1,e2 in itertools.product(range(96,105,2),range(-20,21,10),(-2,0,2),(-2,0,2)):
   a=s*10+b+e1;c=s*5+b+e2
   r1=[(t,u) for t,u in itertools.product(range(96,105,2),range(-20,21,10)) if a-2<=t*10+u<=a+2]
   r2=[(t,u) for t,u in r1 if c-2<=t*5+u<=c+2]
   f1=m['feasible']([(10,F(a,100))]); f2=m['feasible']([(10,F(a,100)),(5,F(c,100))])
   self.assertEqual({(int(x*100),int(y*100)) for x,y in f1},set(r1))
   self.assertEqual({(int(x*100),int(y*100)) for x,y in f2},set(r2))
   self.assertIn((s,b),r2)
 def test_monotonic(self):
  c=m['run']();self.assertEqual(c['fixtures'],225);self.assertTrue(c['all_true_models_retained']);self.assertLessEqual(F(c['max_two_width_mm']),F(c['max_single_width_mm']))
 def test_counterexample(self):
  a=(F(1),F(0));b=(F(102,100),F(-2,10));self.assertEqual(m['pred'](a,10),m['pred'](b,10));self.assertNotEqual(m['pred'](a,2),m['pred'](b,2))
if __name__=='__main__':unittest.main()

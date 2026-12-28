import importlib.util,itertools as it,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-MAT-008-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def integral_I(t):
    # exact antiderivative of z^2 over symmetric unit-width rectangle
    a=-t/2;b=t/2
    return (b*b*b-a*a*a)/3
class Test(unittest.TestCase):
 def test_second_moment_oracle(self):
    for r in m.run()['rows']:
      t,e=F(r['nominal_mm']),F(r['absolute_error_mm'])
      lo=integral_I(t)/integral_I(t+e);hi=integral_I(t)/integral_I(t-e)
      self.assertEqual((lo,hi),(F(r['min_compliance_ratio']),F(r['max_compliance_ratio'])))
      self.assertEqual(r['within_20_percent'],lo>=F(4,5) and hi<=F(6,5))
 def test_symmetry_and_scaling(self):
    for t,e in it.product((F(1,2),F(1),F(2)),(F(1,20),F(1,10),F(1,5))):
      self.assertLess(m.ratio(t,e),1);self.assertGreater(m.ratio(t,-e),1)
      self.assertEqual(m.ratio(t,e),m.ratio(2*t,2*e))
 def test_example(self):
    self.assertEqual(m.ratio(F(1,2),-F(1,10)),F(125,64))
    self.assertEqual(m.ratio(F(2),-F(1,10)),F(8000,6859))
    self.assertEqual(m.ratio(F(1),F(0)),1)
if __name__=='__main__':unittest.main()

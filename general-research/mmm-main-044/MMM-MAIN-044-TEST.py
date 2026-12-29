import unittest,runpy,itertools
m=runpy.run_path('MMM-MAIN-044-CODE.py')
def oracle(d,s):
 return all(sum(d[:j+1])<=s+2*j for j in range(len(d))) and all(sum(d[i:j+1])<=5+2*(j-i) for i in range(1,len(d)) for j in range(i,len(d)))
class Checks(unittest.TestCase):
 def test_interval_oracle(self):
  for d in itertools.product(range(5),repeat=5):
   for s in range(6):self.assertEqual(m['viable'](d,s),oracle(d,s))
 def test_witness(self):
  a,b=[2]*5,[0,0,2,4,4]
  self.assertEqual(sum(a),sum(b));self.assertTrue(m['viable'](a));self.assertFalse(m['viable'](b))
 def test_aggregate_necessary(self):
  for d in itertools.product(range(5),repeat=5):
   if m['viable'](d):self.assertTrue(m['aggregate'](d))
if __name__=='__main__':unittest.main()

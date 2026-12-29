import runpy,unittest
from math import comb
m=runpy.run_path('MMM-BIO-012-CODE.py')
class Oracle(unittest.TestCase):
 def test_patterns(self):
  z=m['run']();self.assertEqual(z['observed_patterns'],4**4);self.assertEqual(z['restricted_mean_identified_patterns'],4**4);self.assertEqual(z['full_mean_nonidentified_patterns'],4**4-3**4)
 def test_observed_only(self):
  z=m['run']();self.assertEqual(z['observed_only_mean_undefined_fixtures'],2**4)
  self.assertEqual(z['observed_only_below_restricted_fixtures'],sum(comb(4,k)*2**k*(3**(4-k)-1) for k in (1,2,3)))
 def test_bound(self):self.assertEqual(m['run']()['largest_gap'],'3/2')
if __name__=='__main__':unittest.main()

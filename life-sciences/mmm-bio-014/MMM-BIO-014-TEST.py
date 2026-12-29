import unittest,runpy,math
from fractions import Fraction as F
m=runpy.run_path('MMM-BIO-014-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_onto_formula(self):
    # Choose k flagged outcomes, count surjections by inclusion-exclusion.
    h={str(k):math.comb(6,k)*sum((-1)**j*math.comb(k,j)*(k-j)**4 for j in range(k+1)) for k in range(1,5)}
    self.assertEqual(r['histogram'],h);self.assertEqual(sum(h.values()),1296)
 def test_union_bounds(self):
    self.assertEqual(F(r['family_risk_min']),F(1,6));self.assertEqual(F(r['family_risk_max']),F(4,6))
    self.assertEqual(F(r['independent_reference']),F(671,1296))
 def test_relative(self):
    self.assertEqual(r['below_independent']+r['above_independent'],r['profiles'])
    self.assertEqual(r['above_independent'],360)
if __name__=='__main__':unittest.main()

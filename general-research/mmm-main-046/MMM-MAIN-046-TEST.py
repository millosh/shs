import runpy,math,unittest
m=runpy.run_path('MMM-MAIN-046-CODE.py')
class Checks(unittest.TestCase):
 def test_strata_independent_count(self):
  for s in m['study']()['strata']:
   k,l=s['counts'];N=6
   oracle={k+l-2*j:math.comb(N,k)*math.comb(k,j)*math.comb(N-k,l-j) for j in range(max(0,k+l-N),min(k,l)+1)}
   self.assertEqual(s['histogram'],oracle)
 def test_bounds(self):
  for s in m['study']()['strata']:
   k,l=s['counts'];self.assertEqual(s['minimum_disagreement'],abs(k-l));self.assertEqual(s['maximum_disagreement'],min(k+l,12-k-l))
 def test_totals(self):
  s=m['study']();self.assertEqual(s['rate_parity_profiles'],math.comb(12,6));self.assertEqual(s['all_pairs_equal_profiles'],64);self.assertEqual(s['parity_with_pair_disagreement'],860)
if __name__=='__main__':unittest.main()

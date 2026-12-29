import runpy,unittest
m=runpy.run_path('MMM-MICRO-010-CODE.py')
class Oracle(unittest.TestCase):
 def test_partition(self):
  # site increments -4..4, multiplicities 5-|delta|; strict inequality iff opposite signs.
  self.assertEqual(m['run']()['strict_gap'],2*sum(range(1,5))**2)
 def test_zero(self):
  self.assertEqual(m['run']()['zero_pooled'],sum((5-abs(i))**2 for i in range(-4,5)))
  self.assertEqual(m['run']()['zero_pooled_positive_local'],sum((5-abs(i))**2 for i in range(-4,5))-25)
 def test_extremes(self):self.assertEqual(m['run']()['max_gap'],'1'); self.assertEqual(m['run']()['cases'],625)
if __name__=='__main__':unittest.main()

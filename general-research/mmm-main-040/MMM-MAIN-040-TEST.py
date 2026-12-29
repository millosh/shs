import runpy,unittest
m=runpy.run_path('MMM-MAIN-040-CODE.py')
class Oracle(unittest.TestCase):
 def test_pass_count(self):
  # No-response paths: sum of later review slots. Timely response paths:
  # for each decision d, each possible consideration h<d has min(h,2)+1 response slots.
  n=sum((5-d)*(1+sum(min(h,2)+1 for h in range(d))) for d in range(2,6))
  self.assertEqual(m['run']()['disposition']['pass'],n)
 def test_late(self):self.assertEqual(m['run']()['disposition']['hold-late'],3*7*36)
 def test_naive(self):self.assertEqual(m['run']()['naive_accepts'],37*36); self.assertEqual(m['run']()['naive_nonpass_accepts'],37*36-m['run']()['disposition']['pass'])
 def test_witness(self):self.assertEqual((m['run']()['witness_good'],m['run']()['witness_bad']),('pass','fail'))
if __name__=='__main__':unittest.main()

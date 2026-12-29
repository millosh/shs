import runpy,unittest
from fractions import Fraction as F
m=runpy.run_path('MMM-MAIN-043-CODE.py')
class Oracle(unittest.TestCase):
 def test_coefficient(self):
  a=[1]
  for _ in range(4):
   b=[0]*(len(a)+2)
   for i,v in enumerate(a):
    for j in range(3):b[i+j]+=v
   a=b
  self.assertEqual(m['run']()['rank_histogram'],{str(F(i,8)):n for i,n in enumerate(a)})
  self.assertEqual(m['run']()['pairs_different_rank'],81**2-sum(n*n for n in a))
  self.assertEqual(m['run']()['pairs_opposite_sides_of_half'],2*sum(a[:4])*sum(a[5:]))
 def test_witness(self):self.assertEqual(m['rank']((0,)*4),1);self.assertEqual(m['rank']((2,)*4),0)
 def test_ties(self):self.assertEqual(m['rank']((1,)*4),F(1,2))
if __name__=='__main__':unittest.main()

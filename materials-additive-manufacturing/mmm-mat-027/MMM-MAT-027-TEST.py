import runpy,itertools,unittest
from fractions import Fraction as F
m=runpy.run_path('MMM-MAT-027-CODE.py')
class Check(unittest.TestCase):
 def test_reconstruction(self):
  for a,b,c in itertools.product(range(96,105),range(-4,5),range(96,105)):
   # Polarization on explicit symmetric bilinear form
   g=((a,b),(b,c))
   q=lambda v:sum(v[i]*g[i][j]*v[j] for i in range(2) for j in range(2))
   p,n=q((1,1)),q((1,-1))
   self.assertEqual((q((1,0)),F(p-n,4),F(p+n,2)-q((1,0))),(a,b,c))
 def test_inventory(self):
  r=m['run']();self.assertEqual(r['metrics'],729)
  self.assertEqual(r['diagonal_cells'],17*9)
  self.assertEqual(r['ambiguous_cells'],15*9)
  self.assertEqual(r['diagonals_plus_axis_cells'],729)
 def test_witness(self):
  r=m['run']();self.assertEqual(r['max_axis_square_gap_units'],8)
  for a,b,c in r['witness_profiles']:self.assertEqual([a+c+2*b,a+c-2*b],list(r['witness_diagonals']))
if __name__=='__main__':unittest.main()

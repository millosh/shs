import runpy,unittest
from fractions import Fraction as F
m=runpy.run_path('MMM-MAT-021-CODE.py')
class Oracle(unittest.TestCase):
 def test_chord(self):
  for r in m['run']()['results']:
   L=F(r['lever_mm']);c=F(199,200);rot=F(r['rotation_displacement_mm'])
   self.assertEqual(rot*rot, L*L*((1-c)**2+1-c*c))
   self.assertEqual(F(r['combined_bound_mm']),rot+F(1,10))
 def test_criterion(self):
  for r in m['run']()['results']:
   self.assertEqual(r['passes_assumed_geometric_criterion'],F(r['lever_mm'])>=2)
 def test_crossover(self):
  r=next(r for r in m['run']()['results'] if r['lever_mm']=='1');self.assertEqual(r['rotation_displacement_mm'],r['translation_bound_mm'])
if __name__=='__main__':unittest.main()

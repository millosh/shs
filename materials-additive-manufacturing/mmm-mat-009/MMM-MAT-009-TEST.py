import importlib.util,itertools as it,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-MAT-009-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
 def test_voxel_oracle(self):
    for r in m.run()['rows']:
      L,t=F(r['outer_mm']),F(r['assumed_wall_mm']);n,w=int(2*L),int(2*t)
      count=sum(z<w or x<w or x>=n-w or y<w or y>=n-w for x,y,z in it.product(range(n),repeat=3))
      self.assertEqual(F(count,8),F(r['shell_mm3']));self.assertEqual(F(count,n**3),F(r['shell_fraction']))
 def test_scale_and_monotonicity(self):
    for L in (4,6,8,12):
      fractions=[]
      for t in (F(1,2),F(1),F(3,2)):
       s,v=m.volumes(F(L),t);a,b=m.volumes(F(2*L),2*t);self.assertEqual(v/s,b/a);fractions.append(1-v/s)
      self.assertEqual(fractions,sorted(fractions))
 def test_examples(self):
    self.assertEqual(m.volumes(F(4),F(1)),(64,12));self.assertEqual(m.volumes(F(8),F(1)),(512,252))
if __name__=='__main__':unittest.main()

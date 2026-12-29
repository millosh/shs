import unittest,runpy,itertools
m=runpy.run_path('MMM-MAT-022-CODE.py')
class Checks(unittest.TestCase):
 def test_cross_section_oracle(self):
  for w,g,r in itertools.product(range(1,6),range(1,6),range(3)):
   # Every traversing path crosses a bridge column; exactly w-2r inner rows survive.
   # Central row 2 belongs to surviving rows iff w>=2r+1; the continuous straight row connects both centers.
   self.assertEqual(m['connected'](m['erode'](m['mask'](w,g),r),(2,2),(7+g,2)),w>=2*r+1)
 def test_erosion_subset(self):
  for w,g in itertools.product(range(1,6),repeat=2):
   a=m['mask'](w,g);b=m['erode'](a,1);c=m['erode'](a,2)
   self.assertTrue(c<=b<=a)
 def test_counts(self):self.assertEqual(m['run']()['connected_by_radius'],{0:25,1:15,2:5})
if __name__=='__main__':unittest.main()

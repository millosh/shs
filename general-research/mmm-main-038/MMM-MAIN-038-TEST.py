import runpy,unittest
from itertools import product
m=runpy.run_path('MMM-MAIN-038-CODE.py')
class Oracle(unittest.TestCase):
 def test_count(self): self.assertEqual(m['run']()['qualified_status'],{'G':1,'U':2**3-1,'D':3**3-2**3})
 def test_false_release(self): self.assertEqual(m['run']()['naive_false_release'],3**3-2**3-1)
 def test_routes(self):
    for x,y in product(product('GDU',repeat=3),repeat=2):
      exact=any(all(s=='G' for s in p) for p in (x,y))
      self.assertEqual(m['alternatives']((x,y))=='G',exact)
 def test_purpose(self): self.assertEqual(m['run']()['separate_purpose_fixture'],{'inspect':'G','redistribute':'U'})
if __name__=='__main__': unittest.main()

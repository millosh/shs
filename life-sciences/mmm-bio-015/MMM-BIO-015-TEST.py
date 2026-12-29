import unittest,runpy,itertools,collections
m=runpy.run_path('MMM-BIO-015-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_integer_cross_product(self):
    h=collections.Counter()
    for a,b,k,c,d in itertools.product(range(1,6),repeat=5):
     t=(b>a)-(b<a);left=b*(k+c);right=a*(k+d);s=(left>right)-(left<right)
     h[f'{t},{s},{t}']+=1
    self.assertEqual(r['histogram'],dict(h))
 def test_unchanged_count(self):
    self.assertEqual(r['unchanged_apparent_change'],5*5*5*4)
 def test_reference_and_total(self):
    self.assertEqual(r['reference_ratio_discordant'],0)
    self.assertEqual(r['profiles'],3125)
    self.assertGreater(r['strict_reversals'],0)
if __name__=='__main__':unittest.main()

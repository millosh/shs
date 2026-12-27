import unittest, itertools, runpy
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name('MMM-MAIN-004-CODE.py')))
class Check(unittest.TestCase):
 def test_burnside(self):
    # Choose two-element sets invariant under each shift; orbit counting.
    p=list(map(set,itertools.combinations(range(6),2)))
    f=[sum({(x+k)%6 for x in s}==s for s in p) for k in range(6)]
    r=m['run']()
    self.assertEqual(r['common_classes'],sum(x*x for x in f)//6)
    self.assertEqual(r['independent_classes'],(sum(f)//6)**2)
 def test_information_loss(self):
    r=m['run']();self.assertEqual(r['pairs'],225)
    self.assertGreater(r['common_classes'],r['independent_classes'])
    self.assertEqual(sum(r['fibers']),r['common_classes'])
 def test_relative_overlap(self):
    self.assertEqual(m['canon']((0,1),6),m['canon']((2,3),6))
    self.assertNotEqual(len({0,1}&{0,1}),len({0,1}&{2,3}))
if __name__=='__main__': unittest.main(verbosity=2)

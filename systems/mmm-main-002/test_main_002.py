import unittest
from itertools import product
from main_002 import run,ROWS
class Test(unittest.TestCase):
 def test_exhaustive_oracle(self):
    maxima=max(sum(dict(zip(('A','B'),v))[a]==b for _,a,b in ROWS) for v in product(('X','Y'),repeat=2))
    self.assertEqual(run()['single_label_correct'],maxima);self.assertEqual(maxima,6)
 def test_set_ambiguity(self):
    r=run();self.assertEqual(r['set_contains_target'],8);self.assertEqual(r['ambiguous'],8)
 def test_conservation_replay(self):
    self.assertEqual(sum(sum(c.values()) for c in run()['counts'].values()),8);self.assertEqual(run(),run())
if __name__=='__main__':unittest.main(verbosity=2)

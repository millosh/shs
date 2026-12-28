import unittest,importlib.util
from itertools import product
from fractions import Fraction as F
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-BIO-009-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class IndependentAlgebra(unittest.TestCase):
    def test_exact_gap_identity(self):
        for k,l,h,n in product((1,2,4),range(6),range(6),(1,2,3)):
            if l>h:continue
            p=F(n,4);mean,avg,gap=m.fixture(k,l,h,p)
            self.assertEqual(gap,k*p*(1-p)*(h-l)**2/((k+l)*(k+h)*(k+mean)))
            self.assertGreaterEqual(gap,0)
    def test_chord_bounds(self):
        for k,l,h,n in product((1,2,4),range(6),range(6),(1,2,3)):
            if l>h:continue
            mean,avg,_=m.fixture(k,l,h,F(n,4))
            self.assertGreaterEqual(avg,mean/(k+5))
            self.assertLessEqual(avg,mean/(k+mean))
    def test_integer_mixture_reversal(self):
        # k=1: 0 and 5 at half each vs constant 1: higher mean, lower average.
        self.assertGreater(F(5,2),1);self.assertLess(F(5,12),F(1,2))
        self.assertEqual(m.fixture(1,0,5,F(1,2))[:2],(F(5,2),F(5,12)))
        self.assertGreater(m.run()['strict_reversals'],0)
if __name__=='__main__':unittest.main(verbosity=2)

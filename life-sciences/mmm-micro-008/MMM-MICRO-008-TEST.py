import unittest,importlib.util,math
from fractions import Fraction as F
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MICRO-008-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def binomial_mean(n,q):
    probs=[math.comb(n,k)*q**k*(1-q)**(n-k) for k in range(n+1)]
    return sum(abs(i-j)*a*b for i,a in enumerate(probs) for j,b in enumerate(probs))
class Checks(unittest.TestCase):
    def test_marginal_binomial_oracle(self):
        for p in m.PROFILES:
            for n in (2,4,8):
                expected=sum(binomial_mean(n,q) for q in p)/(2*n)
                self.assertEqual(m.metrics(n,p)[0],expected)
    def test_probability_mass_and_collision(self):
        for p in m.PROFILES:
            for n in (2,4,8):
                v=list(m.distribution(n,p));self.assertEqual(sum(w for _,w in v),1)
                self.assertEqual(m.metrics(n,p)[1],sum(w*w for _,w in v))
    def test_exact_tiny_reference_and_depth(self):
        # n=1: TV exactly 1 iff different labels.
        for p in m.PROFILES:
            self.assertEqual(m.metrics(1,p),(1-sum(q*q for q in p),sum(q*q for q in p),1-sum(q*q for q in p)))
            es=[m.metrics(n,p)[0] for n in (2,4,8)]
            self.assertTrue(es[0]>es[1]>es[2]>0)
if __name__=='__main__':unittest.main(verbosity=2)

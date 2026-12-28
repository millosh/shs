import unittest,importlib.util,math,itertools,collections
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("m","MMM-BIO-007-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_weighted_multisets(self):
    # Alternative: counts selected from each duplicate pair, weighted by binomial multiplicities.
    hist=collections.Counter()
    for k in itertools.product(range(3),repeat=6):
      if sum(k)==6:
        score=abs(2*sum(i*n for i,n in enumerate(k))-30)
        hist[score]+=math.prod(math.comb(2,n) for n in k)
    self.assertEqual(hist,m.distribution(tuple(a for a in range(6) for _ in range(2)),6))
    self.assertEqual(sum(hist.values()),924)
    for r in m.run()["rows"]:
        score=2*abs(2*sum(r["unit_labels"])-15)
        self.assertEqual(F(r["row_p"]),F(sum(n for z,n in hist.items() if z>=score),924))
 def test_unit_complement(self):
    d=m.run();self.assertEqual(d["unit_assignments"],20)
    self.assertEqual(d["unit_rejections_at_1_20"],0)
    for r in d["rows"]:self.assertGreaterEqual(F(r["unit_p"]),F(1,10))
 def test_distribution_partition(self):
    r=m.run();self.assertEqual(sum(z["count"] for z in r["p_pairs"]),20)
    self.assertEqual(r["invalid_row_rejections_at_1_20"],sum(z["count"] for z in r["p_pairs"] if F(z["row"])<=F(1,20)))
if __name__=="__main__":unittest.main()

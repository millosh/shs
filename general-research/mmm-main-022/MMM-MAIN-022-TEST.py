import unittest,importlib.util,collections,itertools
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("m","MMM-MAIN-022-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_mask_oracle(self):
    # Enumerate all ordered masks, collapse duplicates to marginal table summaries.
    hist=collections.defaultdict(set)
    for x,y in itertools.product(range(1,255),repeat=2):
        a=x.bit_count();b=y.bit_count();q=(x&y).bit_count()
        hist[a,b].add(q)
    r=m.run();self.assertEqual(sum(len(v) for v in hist.values()),r["joint_tables"])
    self.assertEqual(sum(len(v)*(len(v)-1)//2 for v in hist.values()),r["within_marginal_unordered_pairs"])
    self.assertEqual({f"{a},{b}":len(v) for (a,b),v in hist.items()},r["table_counts"])
 def test_direct_losses(self):
    for a,b in itertools.product(range(1,8),repeat=2):
     for q in range(max(0,a+b-8),min(a,b)+1):
        x=m.table(a,b,q);z=[0]*x["cells"][0]+[1]*(x["cells"][1]+x["cells"][2])+[2]*q
        mean=F(sum(z),8);self.assertEqual(x["variance"],sum((v-mean)**2 for v in z)/8)
        self.assertEqual(x["any"],F(sum(v>0 for v in z),8));self.assertEqual(x["both"],F(z.count(2),8))
 def test_reversal(self):
    r=m.run();self.assertEqual(r["strict_opposite_order_pairs"],r["within_marginal_unordered_pairs"])
if __name__=="__main__":unittest.main()

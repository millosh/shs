import runpy,unittest
from pathlib import Path
from fractions import Fraction as F
m=runpy.run_path(str(Path(__file__).with_name("MMM-MICRO-002-CODE.py")))
class QC(unittest.TestCase):
 def test_integer_cross_products(self):
  a=(20,30,50);b=(20,30,150);r=m["row"](a,b)
  for i in range(3):
   p,q=map(int,(r["relative_fold"][i]+"/1").split("/")[:2]) if "/" not in r["relative_fold"][i] else map(int,r["relative_fold"][i].split("/"))
   self.assertEqual(p*a[i]*sum(b),q*b[i]*sum(a))
 def test_identical_closure(self):
  for x in m["result"]()["indistinguishable_scalings"]:
   self.assertTrue(all(x[i]*10==(2,3,5)[i]*sum(x) for i in range(3)))
 def test_fold_and_ratio(self):
  r=m["result"]();self.assertEqual(r["third_feature_only"]["relative_fold"],["1/2","1/2","3/2"]);self.assertEqual(r["third_feature_only"]["A_to_B_fold"],"1");self.assertEqual(r["common_doubling"]["relative_fold"],["1","1","1"])
if __name__=="__main__":unittest.main()

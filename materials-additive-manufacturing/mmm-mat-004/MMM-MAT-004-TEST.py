import importlib.util,pathlib,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("m",pathlib.Path(__file__).with_name("MMM-MAT-004-CODE.py"));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Dynamic program on 40 equal ticks per millimetre, allowing mixed heights within band.
def dp(n,eps):
    allowed=[a for a in (4,5,8,10) if F(a,40)*n<=eps]
    cost=[0]+[None]*40
    for i in range(1,41):
        options=[1+cost[i-a] for a in allowed if i>=a and cost[i-a] is not None]
        if options:cost[i]=min(options)
    return cost[40]
class Check(unittest.TestCase):
    def test_dp_oracle(self):
        for ns in ((F(1,5),F(3,5),F(4,5)),(F(4,5),)*3,(F(1,5),)*3):
            for eps in (F(1,20),F(1,10),F(1,5)):
                d=[dp(n,eps) for n in ns]; r=m.evaluate(ns,eps)
                self.assertEqual(r["feasible"],all(v is not None for v in d))
                if r["feasible"]:self.assertEqual(sum(d),r["adaptive_count"])
    def test_expected_bounds(self):
        r=m.main()["cases"][0]
        self.assertEqual((r["adaptive_count"],r["uniform_count"]),(20,24))
        self.assertEqual(F(r["max_adaptive_cusp_mm"]),F(1,10))
        self.assertEqual(r["layer_count_fraction_saved"],"1/6")
    def test_uniform_and_infeasible(self):
        self.assertEqual(m.main()["cases"][1]["layer_count_saved"],0)
        self.assertFalse(m.main()["cases"][2]["feasible"])
if __name__=="__main__":unittest.main()

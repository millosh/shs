import unittest,importlib.util,itertools,collections
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location("m","MMM-MAT-010-CODE.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_cross_product(self):
    c=collections.Counter()
    # Treat each rational probability as success counts over a hypothetical common 10 attempts;
    # overhead represented in quarter-mass units. Compare total charge per successful unit by cross-multiplication.
    for n,h,x,y in itertools.product((2,4,8),(0,1,4,16),(8,9,10),(5,7,9,10)):
        single_charge=10*(h+4);batch_charge=10*(h+4*n)
        a=batch_charge*x;b=single_charge*n*y
        c["batch_lower" if a<b else "equal" if a==b else "single_lower"]+=1
    self.assertEqual(dict(c),m.run()["counts"])
 def test_threshold(self):
    for r in m.run()["rows"]:
        p=F(r["batch_success"]);t=F(r["batch_break_even_probability"])
        self.assertEqual(r["comparison"],"batch_lower" if p>t else "equal" if p==t else "single_lower")
 def test_no_overhead(self):
    for r in m.run()["rows"]:
        if r["overhead_per_part_mass"]=="0":
            self.assertEqual(r["batch_break_even_probability"],r["single_success"])
if __name__=="__main__":unittest.main()

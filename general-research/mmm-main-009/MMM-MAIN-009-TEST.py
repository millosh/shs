import importlib.util,pathlib,unittest,itertools
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("m",pathlib.Path(__file__).with_name("MMM-MAIN-009-CODE.py"));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(p,q):
    total=F(0)
    for a,b,copy in itertools.product((0,1),repeat=3):
        w=(p if a else 1-p)*(p if b else 1-p)*(q if copy else 1-q)
        if a and (a if copy else b):total+=w
    return total
class Check(unittest.TestCase):
    def test_enumeration(self):
        for p in (F(1,5),F(4,5),F(1,3)):
            for q in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
                self.assertEqual(oracle(p,q),m.likelihood(p,q))
    def test_endpoints_and_monotonic(self):
        ratios=[F(r["likelihood_ratio"]) for r in m.main()["rows"]]
        self.assertEqual(ratios[0],16);self.assertEqual(ratios[-1],4)
        self.assertEqual(ratios[2],6)
        self.assertTrue(all(a>b for a,b in zip(ratios,ratios[1:])))
    def test_no_pooling(self):
        self.assertTrue(all(r["independence"]=="unresolved" for r in m.main()["public_record_crosswalk"]))
        with self.assertRaises(ValueError):m.likelihood(F(0),F(1))
if __name__=="__main__":unittest.main()

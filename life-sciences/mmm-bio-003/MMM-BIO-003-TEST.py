"""Independent residual and differential checks of synthetic linear balances."""
import importlib.util,pathlib,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("m",pathlib.Path(__file__).with_name("MMM-BIO-003-CODE.py"));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
    def test_balance_and_identifiability(self):
        xs=set()
        for r in m.main()["rows"]:
            k,l,x,j,c1,c2=(F(r[k]) for k in ("k1","k2","internal_x","net_flux","control1","control2"))
            self.assertEqual(k*(1-x),j); self.assertEqual(l*x,j); self.assertEqual(j,1)
            self.assertEqual(j/(1-x),k);self.assertEqual(j/x,l);xs.add(x)
        self.assertEqual(len(xs),5)
    def test_finite_difference(self):
        # Independently calculate J via series reciprocal rates; symmetric perturbation
        def flux(k,l):return 1/(1/k+1/l)
        h=F(1,10000)
        for k,l in ((F(2),F(2)),(F(3),F(3,2)),(F(5,4),F(5))):
            x,j,c1,c2=m.state(k,l)
            for idx,c in enumerate((c1,c2)):
                plus=flux(k*(1+h),l) if idx==0 else flux(k,l*(1+h))
                minus=flux(k*(1-h),l) if idx==0 else flux(k,l*(1-h))
                numerical=(plus-minus)/(2*h*j)
                self.assertLess(abs(numerical-c),F(1,1000000))
            self.assertEqual(c1+c2,1)
    def test_nonpositive(self):
        with self.assertRaises(ValueError):m.state(F(0),F(1))
if __name__=="__main__":unittest.main()

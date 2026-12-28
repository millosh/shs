from fractions import Fraction as F
from itertools import product
from collections import Counter
import importlib.util, unittest
s=importlib.util.spec_from_file_location("model","MMM-MICRO-006-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
    def test_rational_oracle(self):
        ans=Counter(); common=Counter()
        for a,b,c,d,w,z in product(range(5),range(5),range(5),range(5),range(1,4),range(1,4)):
            if not (a>b and c>d):continue
            A=sum([F(a,4)]*w+[F(c,4)]*(4-w))/4
            B=sum([F(b,4)]*z+[F(d,4)]*(4-z))/4
            self.assertEqual(A-B,F(m.diff(a,b,c,d,w,z),16))
            k="reversal" if A<B else "tie" if A==B else "preserved"
            ans[k]+=1
            if w==z:common[k]+=1
        self.assertEqual(ans,Counter({k:v for k,v in m.run()["counts"].items() if v}))
        self.assertEqual(common,Counter({k:v for k,v in m.run()["common_weight_counts"].items() if v}))
    def test_common(self):
        for a,b in m.P:
            for c,d in m.P:
                for w in range(1,4):self.assertGreater(m.diff(a,b,c,d,w,w),0)
    def test_witness(self):
        r=m.run();self.assertEqual(r["cases"],900);self.assertIsNotNone(r["witness"])
        self.assertLess(r["witness"]["pooled_A_sixteenths"],r["witness"]["pooled_B_sixteenths"])
if __name__=="__main__":unittest.main()

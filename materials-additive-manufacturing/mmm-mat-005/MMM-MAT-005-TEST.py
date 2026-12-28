import importlib.util,pathlib,itertools,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('candidate',pathlib.Path(__file__).with_name('MMM-MAT-005-CODE.py'))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(n,t,b,datum=False):
    e=[]
    for signs in itertools.product([-1,1],repeat=2 if datum else n):
        x=(signs[1]-signs[0])*t if datum else sum(signs)*t
        e.append(x)
    return max(map(abs,e)),sum(x*x for x in e)/F(len(e)),F(sum(abs(x)<=b for x in e),len(e))
class Test(unittest.TestCase):
    def test_enumerated_sign_vectors(self):
        for n in [2,3,5,8]:
            for t in [F(1,20),F(1,10),F(1,5)]:
                for b in [F(0),F(1,10),F(1,5),F(1)]:
                    a,d,v,w,p,q=m.metrics(n,t,b)
                    self.assertEqual((a,v,p),oracle(n,t,b))
                    self.assertEqual((d,w,q),oracle(n,t,b,True))
    def test_baseline(self):
        self.assertEqual(m.metrics(2,F(1,10),F(1,5)),(F(1,5),F(1,5),F(1,50),F(1,50),F(1),F(1)))
    def test_common_bias_limitation(self):
        # Same positive systematic error in every sequential interval accumulates;
        # a common additive datum offset cancels only in a difference of positions.
        t=F(1,10);self.assertEqual(sum([t]*8),F(4,5));self.assertEqual((16+t)-(0+t),16)
if __name__=='__main__':unittest.main()

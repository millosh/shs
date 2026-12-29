import importlib.util,itertools,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-MAIN-062-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_covariance_oracle(self):
        ms={tuple(sorted(p)) for p in itertools.product(range(1,8),repeat=4) if sum(p)==16}
        self.assertEqual(len(ms),m.run()['size_profiles'])
        for p in ms:
            labels=[j for j,n in enumerate(p) for _ in range(n)]
            for r in (F(0),F(1,4),F(1,2)):
                v=sum(F(1) if i==j else r if labels[i]==labels[j] else F(0) for i in range(16) for j in range(16))/16
                self.assertEqual(v,m.deff(p,r))
    def test_equal_sizes(self):
        self.assertEqual(m.deff((4,4,4,4),F(1,2)),F(5,2))
    def test_invariance(self):
        self.assertEqual(m.deff((1,1,7,7),F(0)),1);self.assertEqual(m.deff((1,1,7,7),F(1,2)),F(29,8))
if __name__=='__main__':unittest.main()

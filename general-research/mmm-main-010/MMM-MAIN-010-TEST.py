import importlib.util, pathlib, unittest,itertools
from fractions import Fraction as F
spec=importlib.util.spec_from_file_location('candidate',pathlib.Path(__file__).with_name('MMM-MAIN-010-CODE.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def oracle(p,q):
    states=[(1,1,p*q),(1,0,p*(1-q)),(0,0,(1-p)*q),(0,1,(1-p)*(1-q))]
    return max(sum(w*(6 if s else -4)*policy[y] for s,y,w in states)
               for policy in itertools.product([0,1],repeat=2))
class Test(unittest.TestCase):
    def test_all_policies(self):
        for row in m.main()['all_cells']:
            p,q,c,a,b,v,n=map(F,row);self.assertEqual(b,oracle(p,q));self.assertEqual(v,b-a);self.assertEqual(n,v-c)
    def test_boundaries(self):
        for i in range(11):
            p=F(i,10)
            self.assertEqual(m.values(p,F(1,2),F(0))[2],0)
            self.assertEqual(m.values(p,F(1),F(0))[1],6*p)
    def test_cost_and_monotone(self):
        for i in range(11):
            p=F(i,10);vals=[m.values(p,F(j,10),F(1,4))[2] for j in range(5,11)]
            self.assertEqual(vals,sorted(vals)); self.assertTrue(all(v>=0 for v in vals))
if __name__=='__main__':unittest.main()

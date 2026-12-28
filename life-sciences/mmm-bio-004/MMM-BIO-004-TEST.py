import importlib.util,pathlib,itertools,unittest,math
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('candidate',pathlib.Path(__file__).with_name('MMM-BIO-004-CODE.py'))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def enumerate_paths(p,n):
    total=mean=mean2=F(0)
    for path in itertools.product([0,1],repeat=n):
        w=F(1,2)*math.prod(p if a!=b else 1-p for a,b in zip(path,path[1:]))
        v=F(sum(path),n)
        total+=w;mean+=w*v;mean2+=w*v*v
    return total,mean,mean2-mean**2
class Test(unittest.TestCase):
    def test_exact_path_distribution(self):
        for r in m.main()['rows']:
            p,n=F(r['p']),r['n'];total,mean,var=enumerate_paths(p,n)
            self.assertEqual((total,mean,var),(F(1),F(1,2),F(r['variance_of_mean'])))
    def test_iid_and_frozen_limits(self):
        for n in range(1,10):
            self.assertEqual(m.statistics(F(1,2),n),(0,F(1,4*n),n))
            self.assertEqual(m.statistics(F(0),n),(1,F(1,4),1))
    def test_monotone_in_grid(self):
        for n in [2,4,8]:
            v=[m.statistics(p,n)[1] for p in [F(1,10),F(1,4),F(1,2)]]
            self.assertEqual(v,sorted(v,reverse=True))
if __name__=='__main__':unittest.main()

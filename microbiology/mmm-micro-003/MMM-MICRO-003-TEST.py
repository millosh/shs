import importlib.util,pathlib,unittest
from collections import defaultdict
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m',pathlib.Path(__file__).with_name('MMM-MICRO-003-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Iteratively propagate exact mass over set of observed labels.
def oracle(p,n):
    d={frozenset():F(1)}
    for _ in range(n):
        nextd=defaultdict(F)
        for seen,w in d.items():
            for i,x in enumerate(p):nextd[seen|{i}]+=w*x
        d=nextd
    return sum(d.values()),sum(len(x)*w for x,w in d.items()),d.get(frozenset(range(len(p))),F(0))
class Test(unittest.TestCase):
    def test_exact_distributions(self):
        for r in m.main()['rows']:
            p=tuple(map(F,r['probabilities']));t,e,a=oracle(p,r['n'])
            self.assertEqual((t,e,a),(1,F(r['mean_detected']),F(r['all_seen'])))
    def test_boundary(self):
        for p in m.PROBS.values():
            self.assertEqual(m.metrics(p,1),(1,0));self.assertEqual(m.metrics(p,3)[1],0)
    def test_monotone_depth_order(self):
        for p in m.PROBS.values():
            vals=[m.metrics(p,n) for n in range(1,11)]
            for i in range(2):self.assertEqual([v[i] for v in vals],sorted(v[i] for v in vals))
        self.assertGreater(m.metrics(m.PROBS['even'],10)[0],m.metrics(m.PROBS['uneven'],10)[0])
if __name__=='__main__':unittest.main()

import importlib.util,itertools,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-BIO-017-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_rearrangement_oracle(self):
        ms=list(itertools.combinations_with_replacement(range(4),4));amb=0;gap=F(0)
        for a in ms:
            for b in ms:
                # rearrangement inequality; expand squared distance into sum of squares minus twice dot product
                ss=sum(x*x for x in a+b);lo=F(ss-2*sum(x*y for x,y in zip(a,b)),4);hi=F(ss-2*sum(x*y for x,y in zip(a,reversed(b))),4)
                v=[m.mse(a,bp) for bp in set(itertools.permutations(b))]
                self.assertEqual((lo,hi),(min(v),max(v)));amb+=lo!=hi;gap=max(gap,hi-lo)
        r=m.run();self.assertEqual((amb,str(gap)),(r['ambiguous_marginal_pairs'],r['maximum_mse_gap']))
    def test_mean_change_invariant(self):
        a=(0,0,3,3);b=(0,0,3,3)
        for p in itertools.permutations(b):self.assertEqual(sum(y-x for x,y in zip(a,p)),sum(b)-sum(a))
    def test_witness(self):
        self.assertEqual(m.mse((0,0,3,3),(0,0,3,3)),0);self.assertEqual(m.mse((0,0,3,3),(3,3,0,0)),9)
if __name__=='__main__':unittest.main()

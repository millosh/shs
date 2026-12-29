import importlib.util,pathlib,unittest,itertools
from fractions import Fraction as F
p=pathlib.Path(__file__).with_name("MMM-SRS-001-CODE.py")
s=importlib.util.spec_from_file_location("srs",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def tv(a):
    return sum(abs(F(x,sum(a))-F(1,len(a))) for x in a)/2
class Checks(unittest.TestCase):
    def test_small_exhaustive(self):
        for total in range(4,13):
            for sites in range(2,min(total,5)+1):
                for known in range(1,total-sites+2):
                    vs=[tv([known]+list(a)) for a in itertools.product(range(1,total-known+1),repeat=sites-1) if sum(a)==total-known]
                    lo,lw,hi,hw=m.extrema(total,sites,known)
                    self.assertEqual((lo,hi),(min(vs),max(vs)))
                    self.assertEqual((tv(lw),tv(hw)),(lo,hi))
    def test_analytic_witnesses(self):
        lo,lw,hi,hw=m.extrema(136,20,57)
        self.assertEqual(lo,tv([57]+[4]*16+[5]*3))
        self.assertEqual(hi,tv([57,61]+[1]*18))
        self.assertEqual(lo,F(57,136)-F(1,20))
        self.assertEqual(hi,F(118,136)-F(2,20))
        self.assertEqual(tv(lw),lo);self.assertEqual(tv(hw),hi)
    def test_score_attainment(self):
        for a in (m.results()["lower_witness_counts"],m.results()["upper_witness_counts"]):
            scores=[int(F(n,sum(a))>F(1,len(a))) for n in a]
            a1=sum(F(n,sum(a))*s for n,s in zip(a,scores))
            a2=sum(map(F,scores))/len(scores)
            self.assertEqual(a1-a2,tv(a))
if __name__=="__main__":unittest.main()

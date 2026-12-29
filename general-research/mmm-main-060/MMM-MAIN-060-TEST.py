import importlib.util,itertools,unittest
from fractions import Fraction as F
from collections import defaultdict
s=importlib.util.spec_from_file_location('m','MMM-MAIN-060-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_grid_oracle(self):
        groups=defaultdict(set);n=0
        for u in itertools.product(range(5),repeat=4):
            x=(0,)+u+(4,)
            if any(a>b for a,b in zip(x,x[1:])):continue
            area=sum(F(a+b,2) for a,b in zip(x,x[1:]))
            first=sum(v<2 for v in x);self.assertEqual(m.profile(x),(2*area,first));groups[area].add(first);n+=1
        r=m.run()
        self.assertEqual((n,len(groups),sum(len(v)>1 for v in groups.values()),max(max(v)-min(v) for v in groups.values())),(r['profiles'],r['area_cells'],r['ambiguous_area_cells'],r['maximum_index_gap']))
    def test_extremes(self):
        self.assertEqual(m.profile((0,0,0,0,0,4)),(4,5));self.assertEqual(m.profile((0,4,4,4,4,4)),(36,1))
    def test_witness(self):
        r=m.run();a,x=r['witness_early'];b,y=r['witness_late'];self.assertEqual(m.profile(x)[0],m.profile(y)[0]);self.assertEqual(b-a,r['maximum_index_gap'])
if __name__=='__main__':unittest.main()

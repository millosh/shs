import unittest,itertools,importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MAIN-030-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def cut(up,lanes,failed):
    # Explicit vertices s,u,A,B,C,t; each branch has two edges.
    e=[(0,1,up)]+[(i,5,x) for i,x in enumerate(lanes,2)]+[(1,i,0 if i==failed else x) for i,x in enumerate(lanes,2)]
    return min(sum(w for v,z,w in e if v in side and z not in side) for bits in itertools.product((0,1),repeat=4) for side in [{0}|{i for i,x in enumerate(bits,1) if x}])
def oracle(up,lanes):
    return [cut(up,lanes,None),min(cut(up,lanes,i) for i in range(2,5)),cut(0,lanes,None)]
class IndependentFormTests(unittest.TestCase):
    def test_all_cuts(self):
        for u,a,b,c in itertools.product(range(1,5),repeat=4):
            self.assertEqual(m.scores(u,a,b,c),(oracle(u,(a,b,0)),oracle(u,(a,b,c)),oracle(u+c,(a,b,0))))
    def test_conflicting_objectives(self):
        r=m.run();self.assertGreater(r['counts']['normal_upstream_branch_route'],0); self.assertGreater(r['counts']['route_no_branch_gain'],0)
    def test_monotonic_bounds(self):
        for u,a,b,c in itertools.product(range(1,5),repeat=4):
            base,r,s=m.scores(u,a,b,c)
            self.assertTrue(all(x<=y and x<=z for x,y,z in zip(base,r,s)))
            self.assertEqual((base[2],r[2],s[2]),(0,0,0))
if __name__=='__main__':unittest.main(verbosity=2)

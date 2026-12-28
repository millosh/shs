"""Independent payoff-table oracle; no evaluate internals reused."""
import importlib.util, pathlib, unittest,itertools
p=pathlib.Path(__file__).with_name("MMM-MAIN-008-CODE.py")
s=importlib.util.spec_from_file_location("m",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
    def test_exhaustive_oracle(self):
        count=0
        for a,b,k in itertools.product(range(1,7),range(1,7),range(5)):
            u={(x,y):(x*a-x*y*k,y*b-x*y*k) for x,y in itertools.product((0,1),repeat=2)}
            dom=all(u[1,y][0]>u[0,y][0] for y in (0,1)) and all(u[x,1][1]>u[x,0][1] for x in (0,1))
            best=max(map(sum,u.values())); got=m.evaluate(a,b,k)
            self.assertEqual(dom,got["both_strictly_dominant"])
            self.assertEqual(best,got["best_total"])
            self.assertEqual(best-sum(u[1,1]) if dom else None,got["strict_dominance_gap"])
            if dom and best>sum(u[1,1]): count+=1
        self.assertEqual(count,m.main()["strictly_suboptimal_dominant_cells"])
    def test_theorem_boundaries(self):
        for a,b,k in itertools.product(range(1,7),range(1,7),range(5)):
            r=m.evaluate(a,b,k)
            if r["both_strictly_dominant"]:
                self.assertEqual(min(a,b)<2*k,r["strict_dominance_gap"]>0)
        self.assertEqual(m.evaluate(4,5,2)["strict_dominance_gap"],0)
        self.assertEqual(m.evaluate(4,5,3)["strict_dominance_gap"],2)
    def test_no_coupling(self):
        self.assertEqual(m.evaluate(4,5,0)["strict_dominance_gap"],0)
if __name__=="__main__": unittest.main()

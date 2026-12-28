import unittest,importlib.util
from itertools import product,combinations
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MAT-013-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
 def test_hall_oracle(self):
    sets=sorted({tuple(sorted(v)) for v in product(range(1,5),repeat=3)});c=Counter()
    for a,b in product(sets,repeat=2):
        neighbors=[{j for j,y in enumerate(b) if y in (x,x+1)} for x in a]
        feasible=all(len(set().union(*(neighbors[i] for i in sub)))>=len(sub) for q in (1,2,3) for sub in combinations(range(3),q))
        sorted_feasible=all(y in (x,x+1) for x,y in zip(a,b))
        self.assertEqual(feasible,sorted_feasible)
        local=all(neighbors) and len(set.union(*neighbors))==3
        c["perfect_match"]+=feasible;c["universal_fit"]+=all(len(n)==3 for n in neighbors);c["local_nonisolated_but_no_match"]+=local and not feasible;c["isolated"]+=not local
    self.assertEqual(dict(c),m.run()["counts"])
 def test_witness(self):
    w=m.run()["witness"];self.assertTrue(w);g=w["adjacency"]
    self.assertTrue(all(any(r) for r in g));self.assertTrue(all(any(r[j] for r in g) for j in range(3)))
    self.assertFalse(all(0<=b-a<=1 for a,b in zip(w["tokens"],w["openings"])))
 def test_inventory(self):
    r=m.run();self.assertEqual(r["cases"],400);c=r["counts"]
    self.assertEqual(c["perfect_match"]+c["local_nonisolated_but_no_match"]+c["isolated"],400)
    self.assertLessEqual(c["universal_fit"],c["perfect_match"])
if __name__=="__main__":unittest.main()

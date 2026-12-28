import importlib.util,unittest
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MAIN-027-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def distribution(lo):
    d={0:1}
    for _ in range(4):
        n=Counter()
        for k,c in d.items():
            for x in range(lo,6):n[k+x]+=c
        d=n
    return d
class Check(unittest.TestCase):
 def test_polynomial_oracle(self):
    d=distribution(1)
    for r in m.run()["rows"]:
        t,f=r["sum_threshold"],r["floor"];df=distribution(f)
        both=sum(n for s,n in df.items() if s>=t);total=sum(n for s,n in d.items() if s>=t);floor=sum(df.values())
        self.assertEqual(r["counts"],{"both":both,"sum_only":total-both,"floor_only":floor-both,"neither":625-total-floor+both})
 def test_symmetry_and_monotonicity(self):
    from itertools import product,permutations
    for v in product(range(1,6),repeat=4):
        k=m.classify(v,14,3)
        self.assertTrue(all(m.classify(p,14,3)==k for p in permutations(v)))
        if k=="both":self.assertEqual(m.classify(tuple(min(i+1,5) for i in v),14,3),"both")
 def test_inventory(self):
    r=m.run();self.assertEqual(r["profiles"],625);self.assertEqual(r["threshold_pairs"],9)
    self.assertTrue(all(sum(row["counts"].values())==625 for row in r["rows"]))
if __name__=="__main__":unittest.main()

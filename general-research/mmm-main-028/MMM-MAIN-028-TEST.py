import unittest,importlib.util
from itertools import product,combinations
from collections import defaultdict,Counter
from fractions import Fraction as F
s=importlib.util.spec_from_file_location("model","MMM-MAIN-028-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
 def test_bucket_oracle(self):
    groups=defaultdict(list)
    for v in product(range(13),repeat=3):
        if sum(v)==12:groups[sum(F(x,12)**2 for x in v)].append(v)
    c=Counter();mx=0
    for vals in groups.values():
        for p,q in combinations(vals,2):
            c["equal_hhi"]+=1
            c["equal_hhi_distinct_sorted_profiles"]+=sorted(p)!=sorted(q)
            A={i for i in range(3) if p[i]==max(p)};B={i for i in range(3) if q[i]==max(q)}
            c["equal_hhi_leader_tie" if len(A)!=1 or len(B)!=1 else "equal_hhi_changed_unique_leader" if A!=B else "equal_hhi_same_unique_leader"]+=1
            d=12-sum(min(a,b) for a,b in zip(p,q));self.assertEqual(d,m.tv_num(p,q));mx=max(mx,d)
    self.assertEqual(dict(c),m.run()["counts"]);self.assertEqual(mx,m.run()["maximum_equal_hhi_tv_numerator"])
 def test_maximum(self):
    self.assertEqual(m.h((12,0,0)),m.h((0,12,0)));self.assertEqual(m.tv_num((12,0,0),(0,12,0)),12)
 def test_inventory(self):
    r=m.run();self.assertEqual(r["vectors"],91);self.assertEqual(r["unordered_distinct_pairs"],4095);self.assertIsNotNone(r["nonpermutation_witness"])
if __name__=="__main__":unittest.main()

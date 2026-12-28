import unittest,importlib.util
from itertools import product,combinations
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MICRO-007-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
 def test_overlap_oracle(self):
    v=[x for x in product(range(5),repeat=4) if sum(x)==4];c=Counter();h=Counter()
    for p,q in combinations(v,2):
        f=4-sum(min(a,b) for a,b in zip(p,q));g=abs(sum(p[:2])-sum(q[:2]))
        self.assertEqual(f,m.dist(p,q));self.assertEqual(g,m.dist(m.coarse(p),m.coarse(q)))
        c["same_distance" if f==g else "fully_masked" if g==0 else "strict_loss_positive"]+=1;h[str(f-g)]+=1
    self.assertEqual(dict(c),m.run()["counts"]);self.assertEqual(dict(h),m.run()["loss_numerator_histogram"])
 def test_triangle_condition(self):
    for p,q in combinations(m.profiles(),2):
        d=[a-b for a,b in zip(p,q)];same= d[0]*d[1]>=0 and d[2]*d[3]>=0
        self.assertEqual(same,m.dist(p,q)==m.dist(m.coarse(p),m.coarse(q)))
 def test_inventory(self):
    self.assertEqual(m.run()["pairs"],595);self.assertIsNotNone(m.run()["max_loss_witness"])
if __name__=="__main__":unittest.main()

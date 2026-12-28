import unittest,importlib.util
from itertools import product
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MAIN-025-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def roots(full):
    ends=set()
    for i in range(len(full)):
        j=i
        while full[j]>=0:j=full[j]
        ends.add(j)
    return len(ends)
class Check(unittest.TestCase):
    def test_completion_oracle(self):
        c=Counter()
        for p in m.partials():
            opts=[range(-1,i) if v==-2 else [v] for i,v in enumerate(p)]
            counts=[roots(f) for f in product(*opts)]
            self.assertEqual((min(counts),max(counts)),m.count_bounds(p))
            c["definitely_below_two" if max(counts)<2 else "definitely_at_least_two" if min(counts)>=2 else "ambiguous"]+=1
        self.assertEqual(dict(c),m.run()["counts"])
    def test_inventory(self):
        ps=list(m.partials());self.assertEqual(len(ps),360);self.assertEqual(len(set(ps)),360)
        self.assertTrue(all(p[0]==-1 and all(-2<=v<i for i,v in enumerate(p)) for p in ps))
    def test_extremes(self):
        self.assertEqual(m.count_bounds((-1,0,1,2,3)),(1,1))
        self.assertEqual(m.count_bounds((-1,-1,-1,-1,-1)),(5,5))
        self.assertEqual(m.count_bounds((-1,-2,-2,-2,-2)),(1,5))
if __name__=="__main__":unittest.main()

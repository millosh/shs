import unittest,itertools,functools,importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MAIN-032-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
@functools.lru_cache(None)
def oracle(remaining,a,b,k):
    if not remaining:return frozenset({a-b})
    out=set()
    for i,v in enumerate(remaining):
        # separate integer counts; compare doubled net returns, break ties by exogenous preference
        aa=2*v+k*a;bb=k*b
        keep=remaining[:i]+remaining[i+1:]
        if aa>bb or aa==bb and v>0:out|=oracle(keep,a+1,b,k)
        else:out|=oracle(keep,a,b+1,k)
    return frozenset(out)
class Checks(unittest.TestCase):
    def test_recursive_multiset_oracle(self):
        for k in range(4):
            for q in itertools.combinations_with_replacement(m.MARGINS,5):
                self.assertEqual({m.endpoint(p,k) for p in set(itertools.permutations(q))},oracle(q,0,0,k))
    def test_no_feedback_and_symmetry(self):
        for p in itertools.product(m.MARGINS,repeat=5):
            self.assertEqual(m.endpoint(p,0),sum(1 if v>0 else -1 for v in p))
            for k in range(4):self.assertEqual(m.endpoint(p,k),-m.endpoint(tuple(-v for v in p),k))
    def test_grid_and_strict_counterexample(self):
        r=m.run()['feedback_k_results'];self.assertTrue(all(v['multisets']==56 and v['histories']==1024 for v in r.values()))
        self.assertEqual(r['0']['order_sensitive_multisets'],0);self.assertGreater(r['3']['order_sensitive_multisets'],0)
if __name__=='__main__':unittest.main(verbosity=2)

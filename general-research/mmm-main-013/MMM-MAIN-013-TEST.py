import importlib.util,pathlib,unittest,itertools,collections
s=importlib.util.spec_from_file_location('m',pathlib.Path(__file__).with_name('MMM-MAIN-013-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Count preimages by explicit bit vector buckets; matches = sum bucket size squared.
def oracle(priority):
    buckets=collections.Counter()
    for bits in itertools.product([0,1],repeat=3):
        active=[k for k,b in zip(m.LABELS,bits) if b]
        bucket=min(active,key=priority.index) if active else 'U'
        buckets[bucket]+=1
    return sum(v*v for v in buckets.values()),sum(buckets.values()),sorted(buckets.values())
class Test(unittest.TestCase):
    def test_all_priorities(self):
        for r in m.main()['rows']:
            proj,exact,sizes=oracle(r['priority'])
            self.assertEqual((r['projected_matches'],r['exact_set_matches'],r['hidden_set_disagreement'],sizes),(proj,exact,proj-exact,[1,1,2,4]))
    def test_example(self):
        self.assertEqual(m.project({'S','A'},m.LABELS),m.project({'S','P'},m.LABELS))
        self.assertNotEqual({'S','A'},{'S','P'})
    def test_unknown_and_refinement(self):
        ss=m.sets();self.assertEqual(len(ss),8);self.assertEqual([s for s in ss if m.project(s,m.LABELS)=='U'],[frozenset()])
        for a,b in itertools.product(ss,repeat=2):
            if a==b:self.assertEqual(m.project(a,m.LABELS),m.project(b,m.LABELS))
if __name__=='__main__':unittest.main()

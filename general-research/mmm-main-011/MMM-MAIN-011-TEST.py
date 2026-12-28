import importlib.util,pathlib,unittest,collections
s=importlib.util.spec_from_file_location('candidate',pathlib.Path(__file__).with_name('MMM-MAIN-011-CODE.py'))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Independent fixed edge-list reachability, not subset validity enumeration.
EDGES=[('A','B'),('A','C'),('B','D'),('C','E'),('D','F'),('E','F')]
def reachable():
    q=[frozenset()]; seen={}
    while q:
        d=q.pop()
        if d in seen: continue
        allowed=set('ABCDEF')-d-{b for a,b in EDGES if a not in d}
        seen[d]=tuple(sorted(allowed))
        q.extend(d|{k} for k in allowed)
    return seen
class Test(unittest.TestCase):
    def test_exact_reachability(self):self.assertEqual(dict(m.states()),reachable())
    def test_ambiguity(self):
        d=reachable(); pairs=collections.defaultdict(set)
        for state,e in d.items():pairs[len(state)].add(e)
        self.assertEqual([k for k,v in sorted(pairs.items()) if len(v)>1],[2,3,4])
        self.assertNotEqual(d[frozenset('AB')],d[frozenset('AC')])
    def test_boundaries_and_identity(self):
        d=reachable();self.assertEqual(d[frozenset()],('A',));self.assertEqual(d[frozenset('ABCDEF')],())
        self.assertEqual(len(d),11);self.assertFalse(frozenset('D') in d)
if __name__=='__main__':unittest.main()

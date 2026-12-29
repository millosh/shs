import importlib.util,unittest,itertools
from collections import defaultdict
s=importlib.util.spec_from_file_location('m','MMM-MAT-031-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(f):
    a=list(f);parent=list(range(len(a)))
    def root(i):
        while parent[i]!=i:i=parent[i]
        return i
    for i,p in enumerate(a):
        for j,q in enumerate(a[:i]):
            if sum(abs(x-y) for x,y in zip(p,q))==1:parent[root(i)]=root(j)
    if len({root(i) for i in range(len(a))})!=1:return None
    return tuple(tuple(sorted({(p,q) for p,q in itertools.product(*(range(2 if j<2 else 3) for j in range(3) if j!=k)) if any(tuple(b[j] for j in range(3) if j!=k)==(p,q) for b in a)})) for k in range(3))
class Checks(unittest.TestCase):
    def test_all(self):
        c=defaultdict(set);n=0
        for bits in itertools.product((0,1),repeat=12):
            f={x for x,v in zip(m.G,bits) if v}
            if not f:continue
            p=oracle(f);self.assertEqual(p is not None,m.connected(f))
            if p is not None:self.assertEqual(p,m.proj(f));c[p].add(len(f));n+=1
        r=m.run();self.assertEqual((n,len(c),sum(len(v)>1 for v in c.values()),max(max(v)-min(v) for v in c.values())),(r['connected_masks'],r['projection_cells'],r['ambiguous_volume_cells'],r['max_volume_gap']))
    def test_witness(self):
        r=m.run()
        for v,mask in r['witness_masks_by_volume'].items():
            f={g for j,g in enumerate(m.G) if mask>>j&1};self.assertEqual(len(f),v);self.assertEqual(oracle(f),r['witness_projection'])
    def test_full(self):
        self.assertTrue(m.connected(set(m.G)));self.assertEqual(tuple(map(len,m.proj(set(m.G)))),(6,6,4))
if __name__=='__main__':unittest.main()

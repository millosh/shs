import unittest,itertools,importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MAIN-033-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def matrix_oracle(edges,kind=None,undirected=False):
    # Boolean matrix multiplication/max closure (Floyd style), not traversal.
    g={(x,y):False for x in m.N for y in m.N}
    for a,b,k in edges:
        if kind is None or k==kind:
            g[a,b]=True
            if undirected:g[b,a]=True
    for k in m.N:
        for x,y in itertools.product(m.N,repeat=2):g[x,y]=g[x,y] or (g[x,k] and g[k,y])
    return {(x,y) for x,y in g if x!=y and g[x,y]}
class Checks(unittest.TestCase):
    def test_all_edge_subsets(self):
        for b in itertools.product((0,1),repeat=4):
            es=tuple(e for i,e in enumerate(m.EDGES) if b[i])
            for k,u in (('doctorate',False),(None,False),(None,True)):
                self.assertEqual(m.closure(es,k,u),matrix_oracle(es,k,u))
    def test_known_ancestry_and_attendance(self):
        self.assertEqual(m.closure(m.EDGES,'doctorate'),{('Turing','Church'),('Turing','Veblen'),('Church','Veblen')})
        self.assertNotIn(('Turing','Russell'),m.closure(m.EDGES,'doctorate'))
        self.assertIn(('Turing','Russell'),m.closure(m.EDGES))
    def test_cardinality(self):
        r=m.run();self.assertEqual(len(r['unsupported_as_doctoral_ancestry']),3);self.assertEqual(r['undirected_unsupported'],17);self.assertEqual(r['subsets_directional_extra'],12)
if __name__=='__main__':unittest.main(verbosity=2)

import unittest,importlib.util,itertools,math
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MAT-015-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(cells):
    # Each unit square contributes four undirected vertex-pair sides. Shared sides cancel.
    edges=set()
    for x,y in cells:
        a,b,c,d=(x,y),(x+1,y),(x+1,y+1),(x,y+1)
        for u,v in ((a,b),(b,c),(c,d),(d,a)):
            e=tuple(sorted((u,v)))
            if e in edges:edges.remove(e)
            else:edges.add(e)
    groups=[{p} for p in cells]
    changed=True
    while changed:
        changed=False
        for i,j in itertools.combinations(range(len(groups)),2):
            if any(abs(a-c)+abs(b-d)==1 for a,b in groups[i] for c,d in groups[j]):
                groups[i]|=groups[j];groups.pop(j);changed=True;break
    return len(edges),len(groups)
class GeometryChecks(unittest.TestCase):
    def test_all_masks(self):
        for t in itertools.combinations(m.CELLS,6):
            s=set(t);self.assertEqual((m.boundary(s),m.components(s)),oracle(t))
    def test_count_bounds(self):
        r=m.run();self.assertEqual(r['fixtures'],math.comb(16,6)); self.assertEqual(sum(r['histogram_components_boundary'].values()),r['fixtures'])
        self.assertEqual((r['min_boundary'],r['max_boundary']),(10,24))
    def test_fixed_area_witnesses(self):
        rect={(i,j) for i in range(2) for j in range(3)}
        islands={(i,j) for i,j in m.CELLS if (i+j)%2==0};islands=set(sorted(islands)[:6])
        self.assertEqual(len(rect),len(islands));self.assertEqual(oracle(rect),(10,1));self.assertEqual(oracle(islands),(24,6))
if __name__=='__main__':unittest.main(verbosity=2)

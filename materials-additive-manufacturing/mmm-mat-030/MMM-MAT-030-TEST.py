import importlib.util,unittest
from collections import defaultdict
s=importlib.util.spec_from_file_location('m','MMM-MAT-030-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def label(points,diagonal):
    # adjacency closure by independent all-pairs union-find
    points=sorted(points);n=len(points);root=list(range(n))
    def find(i):
        while root[i]!=i:i=root[i]
        return i
    for a in range(n):
        x,y=points[a]
        for b in range(a):
            u,v=points[b];dx,dy=abs(x-u),abs(y-v)
            if (max(dx,dy)==1 if diagonal else dx+dy==1):root[find(a)]=find(b)
    return len({find(i) for i in range(n)})
def oracle(mask):
    f={(i,j) for i in range(4) for j in range(4) if mask>>(4*i+j)&1}
    if label(f,False)!=1:return None
    shared=sum((i+1,j) in f for i,j in f)+sum((i,j+1) in f for i,j in f)
    bg={(i,j) for i in range(-1,5) for j in range(-1,5)}-f
    return len(f),4*len(f)-2*shared,label(bg,True)-1
class Checks(unittest.TestCase):
    def test_oracle(self):
        cells=defaultdict(set);n=0
        for mask in range(1,65536):
            x=oracle(mask);self.assertEqual(x,m.classify(mask))
            if x:a,p,h=x;cells[a,p].add(h);n+=1
        r=m.run();self.assertEqual((n,len(cells),sum(len(v)>1 for v in cells.values())),(r['connected_masks'],r['area_perimeter_cells'],r['ambiguous_hole_cells']))
    def test_ring(self):
        f={(i,j) for i in range(3) for j in range(3)}-{(1,1)}
        self.assertEqual(m.classify(sum(1<<(4*i+j) for i,j in f)),(8,16,1))
    def test_witness(self):
        r=m.run()
        for h,mask in r['witness_masks_by_hole_count'].items():self.assertEqual(oracle(mask),(r['witness_area'],r['witness_perimeter'],h))
if __name__=='__main__':unittest.main()

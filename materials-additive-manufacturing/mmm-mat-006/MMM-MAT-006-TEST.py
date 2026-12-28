import importlib.util,pathlib,itertools,unittest
s=importlib.util.spec_from_file_location('m',pathlib.Path(__file__).with_name('MMM-MAT-006-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def valid(w,h,place):
    seen=set()
    for x,y,a,b in place:
        if (a,b) not in [(2,3),(3,2)] or min(x,y)<0 or x+a>w or y+b>h:return False
        q=set(itertools.product(range(x,x+a),range(y,y+b)))
        if q&seen:return False
        seen|=q
    return len(seen)==6*len(place)
class Test(unittest.TestCase):
    def test_certificate_and_upper_bound(self):
        for r in m.main()['rows']:
            w,h=r['board'];self.assertTrue(valid(w,h,r['placements']))
            self.assertEqual(len(r['placements']),w*h//6) # area bound independent of search
    def test_uniform_and_counterexample(self):
        rs=m.main()['rows'];self.assertTrue(any(r['mixed_optimum']>r['uniform_regular_grid_best'] for r in rs))
        for r in rs:self.assertGreaterEqual(r['mixed_optimum'],r['uniform_regular_grid_best'])
        for w,h in m.BOARDS:
            p=[(x,y,3,2) for x in range(0,w-2,3) for y in range(0,h-1,2)]
            self.assertTrue(valid(w,h,p))
    def test_reject_overlap(self):
        self.assertFalse(valid(5,5,[(0,0,3,2),(1,0,2,3)]));self.assertFalse(valid(5,5,[(4,4,3,2)]))
if __name__=='__main__':unittest.main()

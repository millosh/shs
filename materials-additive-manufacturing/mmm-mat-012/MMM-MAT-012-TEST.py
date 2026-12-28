import unittest,importlib.util
from itertools import product
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MAT-012-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def independent_snap(v):
    return min(range(-4,65,4),key=lambda a:(abs(v-a),-a))
def shoelace(t):return sum(x*b-y*a for (x,y),(a,b) in zip(t,t[1:]+t[:1]))
class Check(unittest.TestCase):
    def test_oracle(self):
        total=Counter()
        for row in m.run()["rows"]:
            i,k=row["facet"],row["scale"];local=Counter();err=[]
            for x,y in product(range(4),repeat=2):
                t=m.facet(m.FACETS[i],k,x,y);q=tuple((independent_snap(a),independent_snap(b)) for a,b in t)
                self.assertEqual(q,m.quant(t));a=shoelace(q);self.assertEqual(a,m.area(q));self.assertEqual(shoelace(t),row["area2_original_units2"])
                local["degenerate" if a==0 else "flipped" if a<0 else "positive"]+=1;err.append(abs(a-shoelace(t)))
            total.update(local);self.assertEqual(local,Counter({k:v for k,v in row["counts"].items() if v}));self.assertEqual(max(err),row["max_abs_area2_error_units2"])
        self.assertEqual(total,Counter({k:v for k,v in m.run()["counts"].items() if v}))
    def test_displacement_and_translation(self):
        for v in range(-40,41):
            self.assertLessEqual(abs(m.snap(v)-v),2);self.assertEqual(m.snap(v+4),m.snap(v)+4)
    def test_inventory(self):
        self.assertEqual(m.run()["cases"],384)
        self.assertTrue(all(m.area(t)>0 for t in m.FACETS))
if __name__=="__main__":unittest.main()

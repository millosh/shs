import importlib.util,itertools as it,unittest,collections
from fractions import Fraction
s=importlib.util.spec_from_file_location('m','MMM-MICRO-004-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(a,b):
    shared=sum(1 for x,y in zip(a,b) if x*y>0);uni=sum(1 for x,y in zip(a,b) if x+y>0)
    return 1-Fraction(shared,uni),1-Fraction(2*sum(min(x,y) for x,y in zip(a,b)),12)
class Test(unittest.TestCase):
 def test_alternative_forms(self):
    xs=[x for x in it.product(range(7),repeat=3) if sum(x)==6];self.assertEqual(set(xs),set(m.vectors()))
    for a,b in it.product(xs,repeat=2):
      self.assertEqual(m.distances(a,b),oracle(a,b))
 def test_anchor_counts(self):
    c=collections.Counter();xs=m.vectors()
    for a,b,d in it.product(xs,repeat=3):
      x,y=oracle(a,b);u,v=oracle(a,d);c[f'{(x>u)-(x<u)},{(y>v)-(y<v)}']+=1
    self.assertEqual(dict(c),m.run()['counts'])
 def test_witnesses(self):
    a=(4,1,1);b=(1,4,1);c=(5,1,0);j1,bc1=oracle(a,b);j2,bc2=oracle(a,c)
    self.assertLess(j1,j2);self.assertGreater(bc1,bc2);self.assertEqual((j1,bc1,j2,bc2),(0,Fraction(1,2),Fraction(1,3),Fraction(1,6)))
if __name__=='__main__':unittest.main()

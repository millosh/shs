import unittest,runpy,itertools,math
from fractions import Fraction as F
m=runpy.run_path('MMM-MAIN-037-CODE.py')
class Tests(unittest.TestCase):
 def test_breakpoint_oracle(self):
  for pts in itertools.combinations(list(itertools.product(range(5),repeat=2)),3):
   w={F(0),F(1)}
   for (a,b),(c,d) in itertools.combinations(pts,2):
    if a-b-c+d:
     v=F(d-b,a-b-c+d)
     if 0<=v<=1:w.add(v)
   s=sorted(w);w.update((a+b)/2 for a,b in zip(s,s[1:]))
   actual=set()
   for z in w:
    v=[z*a+(1-z)*b for a,b in pts];actual.update(x for x,y in zip(pts,v) if y==max(v))
   self.assertEqual(actual,{x for x in pts if m['interval'](pts,x) is not None})
 def test_witness(self):
  pts=[(0,4),(1,1),(4,0)];self.assertTrue(m['nondominated'](pts,pts[1]));self.assertIsNone(m['interval'](pts,pts[1]))
 def test_counts(self):
  c=m['run']();self.assertEqual(c['triples'],math.comb(25,3));self.assertEqual(c['historical_two_item_winners'],[['B'],['B'],['A','B'],['A'],['A']])
if __name__=='__main__':unittest.main()

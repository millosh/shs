import unittest,runpy
from fractions import Fraction as F
from collections import defaultdict
m=runpy.run_path('MMM-MAIN-052-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_rational_polynomial(self):
    # Independent index enumeration and combined rational expression.
    d=defaultdict(list)
    for a in range(25):
     for b in range(a,25):
      k,v=divmod(a,5); k+=1;v+=1
      l,w=divmod(b,5); l+=1;w+=1
      y=tuple(F(s*(v*l+w*k+(v+w)*s),(k+s)*(l+s)) for s in (1,2,3))
      d[y[:2]].append(y[2])
    self.assertEqual(r['pairs'],sum(map(len,d.values())))
    self.assertEqual(r['two_point_cells'],len(d))
    self.assertEqual(r['ambiguous_cells'],sum(len(set(v))>1 for v in d.values()))
    self.assertEqual(r['three_point_cells'],sum(len(set(v)) for v in d.values()))
 def test_witness(self):
    self.assertEqual(r['witness']['observed'],['2','3'])
    self.assertEqual(set(x['third'] for x in r['witness']['alternatives']),{'18/5','51/14'})
 def test_no_universal_full_identification(self):
    self.assertLess(r['three_point_cells'],r['pairs'])
if __name__=='__main__':unittest.main()

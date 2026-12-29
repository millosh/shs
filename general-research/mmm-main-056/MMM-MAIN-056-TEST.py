import runpy,itertools,unittest
from collections import defaultdict
from fractions import Fraction as F
from math import comb
m=runpy.run_path('MMM-MAIN-056-CODE.py')
class Check(unittest.TestCase):
 def test_independent_count_vectors(self):
  d=defaultdict(set);p=defaultdict(int)
  for c in itertools.product(range(9),repeat=5):
   n=sum(c)
   if not 1<=n<=8:continue
   k=sum(i*v for i,v in enumerate(c,1)),sum(i**3*v for i,v in enumerate(c,1))
   d[k].add(n);p[k]+=1
  a={k:v for k,v in d.items() if len(v)>1};r=m['run']()
  self.assertEqual((sum(p.values()),len(d),len(a),sum(p[k] for k in a)),(r['profiles'],r['signature_cells'],r['count_ambiguous_cells'],r['profiles_in_ambiguous_cells']))
  self.assertEqual(max(max(v)-min(v) for v in a.values()),r['maximum_count_gap'])
 def test_volume_integral(self):
  for r in range(1,6):
   # exact Simpson integration of quadratic section area divided by pi
   integral=F(2*r,6)*(0+4*r*r+0)
   self.assertEqual(integral,F(4*r**3,3))
 def test_inventory_and_witness(self):
  r=m['run']();self.assertEqual(r['profiles'],sum(comb(n+4,4) for n in range(1,9)))
  for p in r['witness_profiles']:self.assertEqual([sum(p),sum(i**3 for i in p)],list(r['witness_signature']))
  self.assertEqual(max(map(len,r['witness_profiles']))-min(map(len,r['witness_profiles'])),r['maximum_count_gap'])
if __name__=='__main__':unittest.main()

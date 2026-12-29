import runpy,itertools,unittest
from fractions import Fraction as F
from collections import Counter
m=runpy.run_path('MMM-MAIN-054-CODE.py')
class Check(unittest.TestCase):
 def test_exhaustive_assignments(self):
  for n in range(2,13):
   for p in m['partitions'](n):
    counts=Counter(sum(s*b for s,b in zip(p,bits)) for bits in itertools.product((0,1),repeat=len(p)))
    d={k:F(v,2**len(p)) for k,v in counts.items()}
    self.assertEqual(d,m['dist'](p))
    self.assertEqual(sum(d.values()),1)
    self.assertEqual(sum(k*v for k,v in d.items()),F(n,2))
    self.assertEqual(sum((k-F(n,2))**2*v for k,v in d.items()),F(sum(i*i for i in p),4))
 def test_partition_inventory(self):
  counts=[2,3,5,7,11,15,22,30,42,56,77]
  self.assertEqual([len(set(m['partitions'](n))) for n in range(2,13)],counts)
 def test_witness(self):
  r=m['run'](); self.assertGreater(F(r['max_gap']),0)
  n,s=r['witness_cell']
  for p,q in r['witness']:
   self.assertEqual((sum(p),sum(i*i for i in p)),(n,s))
   self.assertEqual(F(q),sum(v for k,v in m['dist'](p).items() if 2*abs(2*k-n)>=n))
if __name__=='__main__':unittest.main()

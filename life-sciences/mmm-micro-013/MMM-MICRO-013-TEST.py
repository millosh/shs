import runpy,itertools,unittest
from fractions import Fraction as F
m=runpy.run_path('MMM-MICRO-013-CODE.py')
def oracle(x):
 a=[i for i,c in enumerate(x) for _ in range(c)]
 s=list(itertools.combinations(a,2))
 return F(sum(len(set(v)) for v in s),len(s))
class Check(unittest.TestCase):
 def test_formula(self):
  for p in m['profiles']():
   self.assertEqual(m['expected_richness'](p),oracle(p))
 def test_all_pools(self):
  d={}
  for a,b in itertools.product(m['profiles'](),repeat=2):
   k=tuple(x+y for x,y in zip(a,b)); d.setdefault(k,[]).append((oracle(a)+oracle(b))/2)
  r=m['run'](); self.assertEqual(r['pool_cells'],len(d))
  self.assertEqual(r['ambiguous_cells'],sum(min(v)!=max(v) for v in d.values()))
  self.assertEqual(F(r['max_gap']),max(max(v)-min(v) for v in d.values()))
 def test_witness(self):
  r=m['run']();self.assertEqual(oracle(r['witness_pool']),F(r['pooled_expectation']))
  for a,b,x in (r['low'],r['high']):self.assertEqual((oracle(a)+oracle(b))/2,F(x))
if __name__=='__main__':unittest.main()

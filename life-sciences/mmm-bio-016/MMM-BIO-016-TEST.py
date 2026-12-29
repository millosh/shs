import runpy,itertools,unittest
from fractions import Fraction as F
from collections import defaultdict
m=runpy.run_path('MMM-BIO-016-CODE.py')
class Check(unittest.TestCase):
 def test_assignment_oracle(self):
  d=defaultdict(set); profiles=set()
  for ordered in itertools.product(range(1,8),repeat=4):
   p=tuple(sorted(ordered))
   if p in profiles:continue
   profiles.add(p)
   # enumerate two successive uniform integer draws for each anonymous class
   n1=sum(i<=x for x in p for i in range(1,9))
   n2=sum(i<=x and j<=x for x in p for i in range(1,9) for j in range(1,9))
   d[F(n1,32)].add(F(n2,256))
  r=m['run']();self.assertEqual(len(profiles),r['profiles']);self.assertEqual(len(d),r['first_moment_cells']);self.assertEqual(sum(len(v)>1 for v in d.values()),r['second_step_ambiguous_cells'])
  self.assertEqual(max(max(v)-min(v) for v in d.values()),F(r['max_second_step_gap']))
 def test_jensen(self):
  for p in itertools.combinations_with_replacement(range(1,8),4):
   s1=F(sum(p),32);s2=F(sum(x*x for x in p),256)
   self.assertGreaterEqual(s2,s1**2)
   self.assertEqual(s2==s1**2,len(set(p))==1)
 def test_witness(self):
  r=m['run']()
  for p,s2 in (r['low'],r['high']):
   self.assertEqual(F(sum(p),32),F(r['witness_first_step']));self.assertEqual(F(sum(x*x for x in p),256),F(s2))
if __name__=='__main__':unittest.main()

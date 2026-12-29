import runpy,itertools,unittest
m=runpy.run_path('MMM-MAIN-045-CODE.py')
def exact(v,s,q):
 d=dict(zip(s,[v[i] for i in s]))
 if q==0:return d.get(0)==0 or d.get(1)==0 or (0 in d and 1 in d)
 if q==1:return d.get(0)==0 or d.get(1)==0 or d.get(2)==1 or all(i in d for i in (0,1,2))
 return d.get(2)==1 or (d.get(3)==d.get(4)==1) or (d.get(2)==0 and (d.get(3)==0 or d.get(4)==0))
class Checks(unittest.TestCase):
 def test_all_certificate_pairs(self):
  for v in m['PROFILES']:
   for r in range(6):
    for s in itertools.combinations(range(5),r):
     for q in range(3):self.assertEqual(m['sufficient'](v,s,q),exact(v,s,q))
 def test_global_sets(self):self.assertEqual(m['run']()['global_minimum_lens_sets'],[['OC'],['OCU'],['UIF']])
 def test_profile_count(self):
  for h in m['run']()['minimum_local_certificate_size_histograms']:self.assertEqual(sum(h.values()),32)
if __name__=='__main__':unittest.main()

import runpy,itertools,unittest
m=runpy.run_path('MMM-BIO-013-CODE.py')
class Checks(unittest.TestCase):
 def test_pair_collision_linear_equations(self):
  rows=m['ROWS']
  for r in m['measure']()['rows']:
   ps=r['phases'];expected=set()
   for i,p in enumerate(m['PARAM']):
    for q in m['PARAM'][i+1:]:
     diff=tuple(a-b for a,b in zip(p,q))
     if all(sum(a*b for a,b in zip(diff,rows[k]))==0 for k in ps):
      expected.add(m['data'](p,ps))
   self.assertEqual(len(expected),r['ambiguous_vectors'])
 def test_three_phase_inversion(self):
  for ps in itertools.combinations(range(4),3):
   for b,a,c in m['PARAM']:
    d=dict(zip(ps,m['data']((b,a,c),ps)))
    b2=(d[0]+d[2])//2 if 0 in d and 2 in d else (d[1]+d[3])//2
    a2=d[0]-b2 if 0 in d else b2-d[2];c2=d[1]-b2 if 1 in d else b2-d[3]
    self.assertEqual((b,a,c),(b2,a2,c2))
 def test_opposite_and_adjacent(self):
  rows={tuple(x['phases']):x for x in m['measure']()['rows']}
  for ps in ((0,2),(1,3)):
   self.assertEqual(rows[ps]['distinct_observation_vectors'],15);self.assertEqual(rows[ps]['vectors_with_ambiguous_baseline'],0);self.assertEqual(rows[ps]['max_equivalence_class'],5)
  for ps in ((0,1),(0,3),(1,2),(2,3)):self.assertGreater(rows[ps]['vectors_with_ambiguous_baseline'],0)
if __name__=='__main__':unittest.main()

import itertools,runpy,unittest
m=runpy.run_path('MMM-MAIN-047-CODE.py')
class Checks(unittest.TestCase):
 def test_reviewer_oracle(self):
  for masks in itertools.product(range(8),repeat=4):
   p=[{i for i in range(3) if v>>i&1} for v in masks]
   actual=any(a[3]!=a[0] and a[3]!=a[2] for a in itertools.product(*p))
   oracle=bool(p[1]) and any(p[0]-{r} and p[2]-{r} for r in p[3])
   self.assertEqual(actual,oracle)
 def test_minimum_agents(self):
  for masks in itertools.product(range(1,8),repeat=4):
   p=[{i for i in range(3) if v>>i&1} for v in masks]
   good=[len(set(a)) for a in itertools.product(*p) if a[3]!=a[0] and a[3]!=a[2]]
   two=any(({x,y}&p[1]) and x in p[0]&p[2] and y in p[3] for x in range(3) for y in range(3) if x!=y)
   self.assertEqual(bool(good) and min(good)==2,two)
 def test_counts(self):
  s=m['study']();self.assertEqual(s['coverage'],7**4);self.assertEqual(s['coverage'],s['coverage_but_infeasible']+s['separation_feasible']);self.assertEqual(sum(s['minimum_distinct_agents_histogram'].values()),s['separation_feasible'])
if __name__=='__main__':unittest.main()

import runpy,itertools,unittest
m=runpy.run_path('MMM-MAIN-055-CODE.py')
def complete(a): return itertools.product(*[(0,1) if i==2 else (i,) for i in a])
def oracle(a,b):
 v=[sum(x!=y for x,y in zip(u,w)) for u in complete(a) for w in complete(b)]
 return min(v),max(v)
class Check(unittest.TestCase):
 def test_exhaustive_completion(self):
  p=list(itertools.product(range(3),repeat=3))
  for a,b in itertools.product(p,repeat=2): self.assertEqual(oracle(a,b),m['bounds'](a,b))
 def test_examples(self):
  self.assertEqual(m['bounds']((0,1,2),(0,1,2)),(0,1))
  self.assertEqual(m['bounds']((0,1,0),(0,0,1)),(2,2))
 def test_inventory(self):
  self.assertEqual(sum(m['run']()['bounds_histogram'].values()),729)
if __name__=='__main__':unittest.main()

import unittest,runpy,itertools,collections
from fractions import Fraction as F
m=runpy.run_path('MMM-MAT-018-CODE.py')
def bfs(x,y):
 q=collections.deque([(0,0,0)]);seen={(0,0)}
 while q:
  a,b,d=q.popleft()
  if (a,b)==(x,y):return d
  for u,v in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
   if 0<=u<=x and 0<=v<=y and (u,v) not in seen:seen.add((u,v));q.append((u,v,d+1))
class Tests(unittest.TestCase):
 def test_grid_oracle(self):
  for a,b in itertools.product(range(7),repeat=2):
   if not a and not b:continue
   for n in (1,2,4,8):
    l,r=m['case'](a,b,n);self.assertEqual(l,F(bfs(a*n,b*n),n));self.assertEqual(r*(a*a+b*b),l*l)
 def test_witness(self):
  for n in (1,2,4,8):self.assertEqual(m['case'](3,4,n),(F(7),F(49,25)))
 def test_bounds(self):
  c=m['run']();self.assertEqual(c['fixtures'],192);self.assertEqual(c['max_squared_ratio'],'2');self.assertTrue(c['refinement_same_ratio'])
if __name__=='__main__':unittest.main()

import runpy,unittest,itertools
from pathlib import Path
from fractions import Fraction as F
m=runpy.run_path(str(Path(__file__).with_name("MMM-MAIN-007-CODE.py")))
class QC(unittest.TestCase):
 def test_independent_outcome_enumeration(self):
  for i in range(9):
   q=F(i,8)
   for c in (F(0),F(1,2),F(1),F(2)):
    u=F(0)
    for a,b in itertools.product(range(2),repeat=2):
     prob=(q if a==0 else 1-q)*(q if b==1 else 1-q)
     u+=prob*(m["PAYOFF"][0][a]+m["PAYOFF"][1][b]-c*(a!=b))
    self.assertEqual(u,m["expected"](q,c))
 def test_extremes(self):
  self.assertEqual(m["expected"](F(1),2),15);self.assertEqual(m["expected"](F(3,4),0),15)
 def test_strict_cost(self):
  for i in range(9):
   q=F(i,8)
   for c in (F(0),F(1),F(2)):
    self.assertEqual(m["expected"](q,c)>15,q>F(3,4) and c<(8*q-6)/(q*q+(1-q)**2))
if __name__=="__main__":unittest.main()

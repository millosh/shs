import unittest,importlib.util
from fractions import Fraction as F
from itertools import product
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-BIO-008-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def ols(beta,error):
    a=[(x+error*u,beta*x) for x,u in product((-1,1),repeat=2)]
    n=len(a);sx=sum(x for x,y in a);sy=sum(y for x,y in a)
    return F(n*sum(x*y for x,y in a)-sx*sy,n*sum(x*x for x,y in a)-sx*sx)
class Check(unittest.TestCase):
 def test_direct_ols(self):
    c=Counter()
    for a,b,u,v in product(range(1,5),range(1,5),range(4),range(4)):
        if a>=b:continue
        x,y=ols(a,u),ols(b,v);self.assertEqual(x,m.slope(a,u));self.assertEqual(y,m.slope(b,v))
        c["strict_reversal" if x>y else "tie" if x==y else "preserved"]+=1
    self.assertEqual(dict(c),m.run()["counts"])
 def test_equal_error(self):
    for a,b,e in product(range(1,5),range(1,5),range(4)):
        if a<b:self.assertLess(ols(a,e),ols(b,e))
 def test_no_error_and_inventory(self):
    for b in range(1,5):self.assertEqual(ols(b,0),b)
    self.assertEqual(m.run()["cases"],96);self.assertEqual(m.run()["common_error_preserved"],24)
if __name__=="__main__":unittest.main()

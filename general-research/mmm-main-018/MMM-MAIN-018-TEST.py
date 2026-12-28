import importlib.util,itertools as it,unittest,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-018-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(b,r,c,adjusted):
    eq=[]
    for x in m.STATES:
      # Fix others; select all best responses via separate one-dimensional scores.
      ok=True
      for i in range(3):
        other=sum(x)-x[i]; scores=[b[i]*v-(3 if adjusted else 1)*c*max(0,other+v-r) for v in range(3)]
        ok &= scores[x[i]]==max(scores)
      if ok:eq.append(x)
    return eq
class Test(unittest.TestCase):
 def test_oracle_and_potential(self):
    for b,r,c in it.product(it.product(range(1,5),repeat=3),range(1,5),range(1,4)):
      for adjusted in (False,True):
        self.assertEqual(oracle(b,r,c,adjusted),m.equilibria(b,r,c,adjusted))
      for x in m.STATES:
       for i in range(3):
        y=x[:i]+((x[i]+1)%3,)+x[i+1:]
        self.assertEqual(m.payoff(i,y,b,r,c,True)-m.payoff(i,x,b,r,c,True),m.welfare(y,b,r,c)-m.welfare(x,b,r,c))
 def test_global_max_exists(self):
    result=m.run()['counts']
    self.assertEqual(result['cases'],768); self.assertEqual(result['adjusted_some_optimal'],768)
    self.assertEqual(result['adjusted_none_optimal'],0)
 def test_coordination_gap(self):
    b=(1,2,3);r=1;c=2;x=(1,0,0)
    self.assertIn(x,oracle(b,r,c,True));self.assertLess(m.welfare(x,b,r,c),m.welfare((0,0,1),b,r,c))
if __name__=='__main__':unittest.main()

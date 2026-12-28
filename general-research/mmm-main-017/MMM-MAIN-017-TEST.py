import importlib.util,itertools as it,unittest,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-017-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
 def test_oracle(self):
    c=collections.Counter()
    for p in it.product(m.orders,repeat=3):
      tally=collections.Counter()
      for r in p:
       for a,b in it.combinations(r,2):tally[a,b]+=1
      wset={a for a in range(3) if sum(tally[a,b]>=2 for b in range(3) if a!=b)==2}
      result=[m.choose(p,a) for a in m.orders]
      for agenda,res in zip(m.orders,result):
       a,b,d=agenda;elim=b if tally[a,b]>=2 else a;surv=({a,b}-{elim}).pop()
       self.assertEqual(res,surv if tally[surv,d]>=2 else d)
      self.assertEqual(set(result),wset or {0,1,2})
      c[f'outcomes_{len(set(result))}']+=1;c['condorcet_winner' if wset else 'cycle']+=1
    self.assertEqual(dict(c),m.run()['counts'])
 def test_analytic(self):
    self.assertEqual(m.run()['counts'],{'condorcet_winner':204,'cycle':12,'outcomes_1':204,'outcomes_3':12})
 def test_unanimity(self):
    for p in m.orders:
      self.assertTrue(all(m.choose((p,p,p),a)==p[0] for a in m.orders))
if __name__=='__main__':unittest.main()

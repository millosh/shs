import unittest,importlib.util,itertools,collections
s=importlib.util.spec_from_file_location("m","MMM-MAT-011-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_permutation_oracle(self):
    r=m.run();ok=bad=0
    for f in r["rows"]:
      # Enumerate six axis permutations and count integer layer slices by stepping.
      opts={(x*y,len(range(0,z,f["pitch"]))) for x,y,z in itertools.permutations(f["dims"])}
      self.assertEqual(opts,{tuple(a) for a in f["points"]})
      for a,l,q in f["budgets"]:
       self.assertTrue(any(x<=a for x,y in opts));self.assertTrue(any(y<=l for x,y in opts))
       actual=bool({(x,y) for x,y in opts if x<=a and y<=l});self.assertEqual(actual,q);ok+=actual;bad+=not actual
    self.assertEqual((ok,bad),(r["joint_feasible"],r["joint_infeasible_despite_separate_feasibility"]))
 def test_frontier(self):
    for f in m.run()["rows"]:
      points=sorted(set(map(tuple,f["points"])));best=10**9;keep=[]
      for a,l in points:
       if l<best:keep.append((a,l));best=l
      self.assertEqual(keep,list(map(tuple,f["pareto"])))
 def test_cubes(self):
    r=m.run();self.assertEqual(r["fixtures"],54)
    self.assertEqual(sum(r["pareto_counts"].values()),54)
    for f in r["rows"]:
        if len(set(f["dims"]))==1:self.assertEqual(len(f["pareto"]),1);self.assertTrue(all(q for a,l,q in f["budgets"]))
if __name__=="__main__":unittest.main()

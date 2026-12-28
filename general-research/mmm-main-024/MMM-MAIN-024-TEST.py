import unittest,importlib.util,itertools,collections
s=importlib.util.spec_from_file_location("m","MMM-MAIN-024-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_hinge_oracle(self):
    # Equivalent: linear outcome score minus total shortfall relative to reference.
    lots=[(x,y) for x in range(-3,4) for y in range(x,4)];c=collections.Counter()
    for i,a in enumerate(lots):
     for b in lots[i+1:]:
      ds=[sum(a)-sum(b)-sum(max(0,r-x) for x in a)+sum(max(0,r-x) for x in b) for r in range(-3,4)]
      k="strict_reversal" if min(ds)<0<max(ds) else "all_tied" if min(ds)==max(ds)==0 else "constant_strict" if min(ds)>0 or max(ds)<0 else "weak_only_or_ties"
      c[k]+=1
    self.assertEqual(dict(c),{k:v for k,v in m.run()["counts"].items() if v})
 def test_translation(self):
    for a,b,r in itertools.product(range(-3,4),range(-3,4),range(-3,4)):
        self.assertEqual(m.score((a,b),r),m.score((a+11,b+11),r+11))
 def test_dominance(self):
    d=m.run();self.assertEqual(d["pairs"],378);self.assertEqual(d["comparable_reversals"],0)
    w=d["witness"];self.assertIn(1,w["signs"]);self.assertIn(-1,w["signs"])
if __name__=="__main__":unittest.main()

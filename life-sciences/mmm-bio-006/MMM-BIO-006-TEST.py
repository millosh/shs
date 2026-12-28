import importlib.util,itertools as it,unittest,collections
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-BIO-006-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
 def test_all_completions(self):
    c=collections.Counter()
    for a,b in it.product(it.product(range(5),repeat=2),repeat=2):
      values={F(sum(a+(x,)),3)-F(sum(b+(y,)),3) for x,y in it.product(range(5),repeat=2)}
      l,h=m.bounds(a,b);self.assertEqual((l,h),(min(values),max(values)))
      k='positive' if all(v>0 for v in values) else 'negative' if all(v<0 for v in values) else 'zero_possible';c[k]+=1
      obs=sum(a)-sum(b)
      if obs:
       c['nonzero_observed']+=1;c['nonzero_observed_zero_possible']+=0 in values
       c['nonzero_observed_strict_reversal_possible']+=any(obs*v<0 for v in values)
    self.assertEqual(dict(c),m.run()['counts'])
 def test_symmetry(self):
    for a,b in it.product(it.product(range(5),repeat=2),repeat=2):
      l,h=m.bounds(a,b);self.assertEqual(m.bounds(b,a),(-h,-l))
 def test_witness(self):
    self.assertEqual(m.bounds((1,2),(0,1)),(F(-2,3),F(2)))
    self.assertEqual(m.bounds((4,4),(0,1)),(1,F(11,3)))
if __name__=='__main__':unittest.main()

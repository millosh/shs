import json,unittest,collections as co
from pathlib import Path
from fractions import Fraction as F
R=json.loads(Path(__file__).with_name('MMM-BIO-019-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_closed_form_oracle(self):
  g=co.defaultdict(set)
  for s in range(2,17):
   for a in range(max(1,s-8),min(8,s-1)+1):
    b=s-a
    # df = 6/(1+((a-b)/(a+b))²)
    g[str(F(s,4))].add(str(F(6)/(1+F((a-b)**2,s*s))))
  self.assertEqual({k:sorted(v) for k,v in g.items()},{x['se2']:x['df'] for x in R['classes']})
 def test_bounds(self):
  for x in R['classes']:
   self.assertTrue(all(3<F(y)<=6 for y in x['df']))
   self.assertEqual(F(6) in map(F,x['df']), (F(x['se2'])*4)%2==0)
 def test_gap(self):
  self.assertEqual(max(max(map(F,x['df']))-min(map(F,x['df'])) for x in R['classes']),F(R['max_df_gap']))
  self.assertEqual(sum(len(x['df'])>1 for x in R['classes']),R['ambiguous'])
if __name__=='__main__':unittest.main()

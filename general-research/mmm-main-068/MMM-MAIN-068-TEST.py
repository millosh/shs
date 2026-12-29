import itertools as it,collections as co,json,math,unittest
from fractions import Fraction as F
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAIN-068-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_total(self):self.assertEqual(R['total'],math.comb(8,3))
 def test_binary_oracle(self):
  g=co.defaultdict(set)
  for b in it.product((0,1),repeat=8):
   if sum(b)!=3:continue
   wins=sum(x==1 and y==0 for i,x in enumerate(b) for y in b[i+1:])
   ap=F(0);prev=0
   for j in range(1,9):
    n=sum(b[:j]);ap+=F(n,j)*F(n-prev,3);prev=n
   g[wins].add(str(ap))
  self.assertEqual({k:sorted(v) for k,v in g.items()},{x['wins']:x['ap'] for x in R['classes']})
 def test_gap(self):
  self.assertEqual(max(max(map(F,x['ap']))-min(map(F,x['ap'])) for x in R['classes']),F(R['max_ap_gap']))
  self.assertEqual(sum(len(x['ap'])>1 for x in R['classes']),R['ambiguous'])
if __name__=='__main__':unittest.main()

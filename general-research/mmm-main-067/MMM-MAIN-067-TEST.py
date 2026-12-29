import itertools as it,collections as co,unittest,json,math
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAIN-067-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_independent_path_formula(self):
  # Three relevant edge bits: direct 0->2 or both 0->1 and 1->2.
  g=co.Counter()
  for d,a,b in it.product((0,1),repeat=3):
   for k in range(4):g[str((d+a+b+k,bool(d or (a and b))))]+=math.comb(3,k)
  self.assertEqual(dict(g),R['by_edge_count'])
 def test_totals(self):
  self.assertEqual(R['concrete_reachable'],(4+1)*8)
  self.assertEqual(R['false_positive'],24);self.assertEqual(R['total'],64)
 def test_witnesses(self):
  for k,edges in R['witnesses'].items():
   s={tuple(x) for x in edges};ok=(0,2) in s or ((0,1) in s and (1,2) in s)
   self.assertEqual(k,str((len(s),ok)))
if __name__=='__main__':unittest.main()

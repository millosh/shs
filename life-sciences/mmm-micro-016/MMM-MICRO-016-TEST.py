import itertools as it,collections as co,unittest,json,math
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MICRO-016-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_profiles(self):
  p={tuple(sorted(b-a for a,b in zip((0,)+cuts,cuts+(20,)))) for cuts in it.combinations(range(1,20),4)}
  self.assertEqual(len(p),R['total_profiles'])
 def test_ordered_draw_oracle(self):
  g=co.defaultdict(set)
  p={tuple(sorted(b-a for a,b in zip((0,)+cuts,cuts+(20,)))) for cuts in it.combinations(range(1,20),4)}
  for a in p:
   v=0
   for draw in it.product(range(5),repeat=4):
    v+=sum(draw.count(i)==1 for i in range(5))*math.prod(a[i] for i in draw)
   g[sum(x*x for x in a)].add(v)
  self.assertEqual({k:sorted(v) for k,v in g.items()},{x['sum_squares']:x['expected_numerators'] for x in R['classes']})
 def test_gap(self):
  self.assertEqual(max(max(x['expected_numerators'])-min(x['expected_numerators']) for x in R['classes']),R['max_gap_numerator'])
  self.assertEqual(sum(len(x['expected_numerators'])>1 for x in R['classes']),R['ambiguous'])
if __name__=='__main__':unittest.main()

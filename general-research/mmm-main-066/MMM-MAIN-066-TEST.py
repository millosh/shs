import itertools as it,collections as co,math,unittest,json
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAIN-066-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_total(self):self.assertEqual(R['total'],math.comb(7,3)**2)
 def test_labelled_oracle(self):
  g=co.defaultdict(set)
  for times in it.combinations_with_replacement(range(1,5),8):
   h=tuple(times.count(t) for t in range(1,5))
   for ix in it.combinations(range(8),4):
    chosen=[times[i] for i in ix];g[(h,sum(chosen))].add(sum(t<=2 for t in chosen))
  self.assertEqual({k:sorted(v) for k,v in g.items()},{(tuple(x['hist']),x['correct_time_sum']):x['early_correct'] for x in R['classes']})
 def test_witness(self):
  w=R['witness']
  for a,b in (w['low'],w['high']):
   self.assertEqual(sum(a),4);self.assertEqual(sum(b),4);self.assertEqual([x+y for x,y in zip(a,b)],w['hist']);self.assertEqual(sum((i+1)*x for i,x in enumerate(a)),w['correct_time_sum'])
  self.assertEqual(sum(w['high'][0][:2])-sum(w['low'][0][:2]),R['max_gap'])
  self.assertEqual(sum(len(x['early_correct'])>1 for x in R['classes']),R['ambiguous'])
if __name__=='__main__':unittest.main()

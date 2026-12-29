import unittest,json,itertools as it,collections as co,math
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAT-032-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_profile_count(self):self.assertEqual(R['total_profiles'],math.comb(8,4))
 def test_stage_oracle(self):
  groups=co.defaultdict(set)
  for p in it.product(range(5),repeat=4):
   failed=[k for k in p if k!=4]
   visits=[sum(k>=i for k in failed) for i in range(1,5)]
   groups[(4-len(failed),sum(visits))].add(sum(i*v for i,v in enumerate(visits,1)))
  self.assertEqual({k:sorted(v) for k,v in groups.items()},{tuple(g['summary']):g['waste'] for g in R['classes']})
 def test_statistics(self):
  self.assertEqual(R['maximum_gap'] if 'maximum_gap' in R else R['max_gap'],max(max(g['waste'])-min(g['waste']) for g in R['classes']))
  self.assertEqual(R['ambiguous'],sum(len(g['waste'])>1 for g in R['classes']))
  self.assertEqual(R['uniform_control_ambiguous'],0)
if __name__=='__main__':unittest.main()

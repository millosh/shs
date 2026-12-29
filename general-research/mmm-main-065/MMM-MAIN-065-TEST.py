import unittest,json,math
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAIN-065-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_global(self):self.assertEqual(R['global_both'],4**3-2*2**3+1)
 def test_local(self):
  self.assertEqual(R['global_both_no_local'],3**3-2*2**3+1)
  for k in (1,2,3):self.assertEqual(R['by_global_and_local'][str((3,k))],math.comb(3,k)*3**(3-k))
 def test_partition(self):
  self.assertEqual(sum(R['by_global_and_local'].values()),64)
  for u in (0,1,2):self.assertEqual(R['by_global_and_local'][str((u,0))],1 if u==0 else 7)
  for key,p in R['witness'].items():
   self.assertEqual(p.count(3),int(key));self.assertTrue(any(s&1 for s in p) and any(s&2 for s in p))
if __name__=='__main__':unittest.main()

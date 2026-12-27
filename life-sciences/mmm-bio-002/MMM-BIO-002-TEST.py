import unittest,runpy
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name('MMM-BIO-002-CODE.py')))
class Check(unittest.TestCase):
 def test_direct_differences(self):
    r=m['run']()
    for name in ('crossed','partial'):
      d=dict(zip(map(tuple,r[name]['cells']),r[name]['y']))
      self.assertEqual(d[1,0]-d[0,0],2);self.assertEqual(r[name]['fitting_group_coefficients'],[2])
 def test_confounding(self):
    r=m['run']()['confounded'];self.assertEqual(r['rank'],2)
    self.assertEqual(r['fitting_group_coefficients'],list(range(-2,8)))
    self.assertEqual(r['unadjusted_difference'],'5')
 def test_rank_oracle(self):
    r=m['run']();self.assertEqual([r[k]['rank'] for k in ('confounded','crossed','partial')],[2,3,3])
    self.assertEqual(r['crossed']['unadjusted_difference'],'2')
if __name__=='__main__': unittest.main(verbosity=2)

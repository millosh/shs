import runpy,unittest
m=runpy.run_path('MMM-BIO-011-CODE.py')
class Oracle(unittest.TestCase):
 def test_balance(self): self.assertEqual(m['run']()['all'],{'n':8,'baseline_mean':'1','repeat_mean':'1','change_mean':'0'})
 def test_high(self): self.assertEqual(m['run']()['high_baseline'],{'n':2,'baseline_mean':'3','repeat_mean':'2','change_mean':'-1'})
 def test_low(self): self.assertEqual(m['run']()['low_baseline'],{'n':2,'baseline_mean':'-1','repeat_mean':'0','change_mean':'1'})
 def test_truth(self): self.assertEqual(m['run']()['latent_change'],0)
if __name__=='__main__':unittest.main()

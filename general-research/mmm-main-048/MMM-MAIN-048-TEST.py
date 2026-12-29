import unittest,runpy
m=runpy.run_path('MMM-MAIN-048-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_analytic_fibre(self):
    expected={}
    for a in range(9):
     for c in range(9):
      lo=max(0,a-4,c-4);hi=min(4,a,c)
      if lo<=hi:expected[(-a,a-c,c)]=(hi-lo+1,a+c-hi,a+c-lo)
    self.assertEqual({tuple(x['net']):(x['solutions'],x['gross_min'],x['gross_max']) for x in r['rows']},expected)
 def test_conservation(self):
    self.assertEqual(sum(x['solutions'] for x in r['rows']),125)
    self.assertTrue(all(sum(x['net'])==0 for x in r['rows']))
 def test_witness(self):
    w=next(x for x in r['rows'] if x['net']==[-4,0,4]);self.assertEqual((w['solutions'],w['gross_min'],w['gross_max']),(5,4,8))
if __name__=='__main__':unittest.main()

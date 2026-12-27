import unittest
from main_003 import gate,run
class Test(unittest.TestCase):
 def test_historical_cases(self):
    cases=[(True,'verified',False,'PASS'),(None,'missing',False,'UNKNOWN'),(False,'verified',False,'FAIL'),(True,'unverified',False,'UNKNOWN'),(True,'verified',True,'FAIL'),(None,'verified',False,'UNKNOWN')]
    for c,e,b,w in cases:self.assertEqual(gate(c,e,b),w)
 def test_independent_partition(self):
    r=run();self.assertEqual(r['counts'],{'PASS':1,'FAIL':12,'UNKNOWN':5})
    for x in r['rows']:
      expected='FAIL' if (x['block'] or x['criterion']==False) else ('PASS' if x['criterion']==True and x['evidence']=='verified' else 'UNKNOWN')
      self.assertEqual(x['outcome'],expected)
 def test_no_pass_without_verified(self):self.assertTrue(all(x['evidence']=='verified' and not x['block'] and x['criterion'] is True for x in run()['rows'] if x['outcome']=='PASS'))
if __name__=='__main__':unittest.main(verbosity=2)

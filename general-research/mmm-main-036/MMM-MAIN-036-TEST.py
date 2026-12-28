import unittest,runpy,itertools
m=runpy.run_path('MMM-MAIN-036-CODE.py')
def oracle(t):
 t=''.join(t)
 if 'S' not in t:return False,False,0,False
 start=t.index('S')
 end=t.find('T',start+1)
 active=end<0
 stop=len(t) if active else end
 # list of accrued unit identities; pair each settlement to earliest unmatched prior accrual
 due=list(i for i in range(start+1,stop) if t[i]=='A')
 for i in range(start+1,len(t)):
  if t[i]=='P' and due and due[0]<i:due.pop(0)
 return True,active,len(due),False if active else 'C' not in t[end+1:]
class Tests(unittest.TestCase):
 def test_oracle(self):
  for tr in itertools.product(m['E'],repeat=6):self.assertEqual(m['evaluate'](tr),oracle(tr))
 def test_examples(self):
  self.assertEqual(m['evaluate']('SAT'),(True,False,1,True))
  self.assertEqual(m['evaluate']('SATPC'),(True,False,0,False))
  self.assertEqual(m['evaluate']('SATSA'),(True,False,1,True))
 def test_partition(self):
  c=m['run']();self.assertEqual(c['traces'],15625);self.assertEqual(c['traces'],c['active']+c['not_started']+c['terminated']);self.assertEqual(c['terminated_either'],c['terminated_unsettled']+c['terminated_closure']-c['terminated_both'])
if __name__=='__main__':unittest.main()

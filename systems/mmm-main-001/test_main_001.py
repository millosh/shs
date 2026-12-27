import unittest
from itertools import product
from main_001 import State,step,explore,run
# Independent enumerative adoption-predicate oracle, not invoking the explorer.
def oracle(s,shared,authority):
    return s.phase=='tested' and s.test=='pass' and authority and (
       set(s.assent)==({'P','C'} if shared else {'P'})) and s.reviewer in ('R','C')
class Tests(unittest.TestCase):
 def test_all_reachable_safety_and_opportunity(self):
    for shared,auth in product((False,True),repeat=2):
       seen,_,bad=explore(shared,auth)
       self.assertFalse(bad)
       self.assertEqual(any(s.phase=='adopted' for s in seen),auth)
       for s in seen:
          self.assertEqual(step(s,'P','adopt',shared,auth) is not None,oracle(s,shared,auth))
          for actor in ('R','C'):
             self.assertIsNone(step(s,actor,'adopt',shared,auth))
 def test_nonconsent_and_withdrawal(self):
    s=State()
    for a,b in [('R','review'),('P','pilot'),('R','test_pass'),('P','assent')]: s=step(s,a,b,True,True)
    self.assertIsNone(step(s,'P','adopt',True,True))
    s=step(s,'C','assent',True,True);self.assertIsNotNone(step(s,'P','adopt',True,True))
    s=step(s,'C','withdraw',True,True);self.assertIsNone(step(s,'P','adopt',True,True))
 def test_identity_and_terminal_decline(self):
    self.assertIsNone(step(State(),'P','review',True,True))
    s=step(State(),'P','decline',True,True)
    for a in ('P','R','C'):
        for op in ('review','pilot','assent','test_pass','adopt'):self.assertIsNone(step(s,a,op,True,True))
 def test_injected_faults_detected(self):
    self.assertTrue(all(v['caught'] for v in run()['mutants'].values()))
 def test_replay(self):self.assertEqual(run(),run())
if __name__=='__main__':unittest.main(verbosity=2)

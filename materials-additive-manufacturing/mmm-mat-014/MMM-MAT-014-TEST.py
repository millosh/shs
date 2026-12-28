import unittest,importlib.util
from itertools import product
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MAT-014-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
 def test_residue_oracle(self):
    c=Counter();h=Counter()
    for a,b,d in product(range(1,9),repeat=3):
        sets=[{x%8 for x in range(lo,hi)} for lo,hi in ((0,a),(a,a+b),(a+b,a+b+d))]
        ok=len(set.intersection(*sets));c["all_three_visible"]+=ok;c["not_all_visible"]+=8-ok
        c["triplets_some_phase" if ok else "triplets_no_phase"]+=1;c["triplets_all_phases"]+=ok==8;h[str(ok)]+=1
        for p in range(8):self.assertEqual([int(p in s) for s in sets],m.counts(a,b,d,p))
    self.assertEqual(dict(c),m.run()["counts"]);self.assertEqual(dict(h),m.run()["visible_phase_histogram"])
 def test_all_pitch(self):
    self.assertTrue(all(m.counts(8,8,8,p)==[1,1,1] for p in range(8)))
 def test_inventory(self):
    self.assertEqual(m.run()["phase_cases"],4096);self.assertIsNotNone(m.run()["no_common_phase_witness"])
if __name__=="__main__":unittest.main()

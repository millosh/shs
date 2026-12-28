import unittest,itertools,importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MAIN-031-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class EvidenceChecks(unittest.TestCase):
    def test_mask_oracle(self):
        for st in itertools.product(range(3),repeat=6):
            mask=sum(1<<i for i,v in enumerate(st) if v==2)
            self.assertEqual(m.disposition(m.events(st)),tuple(mask & k==k for k in (3,12,48)))
    def test_analytic_cardinality(self):
        r=m.run()
        self.assertEqual(r['exact_verified'],[81]*3)
        self.assertEqual(r['revision_blind_false_verified'],[243]*3)
        self.assertEqual(r['delivery_verified_either_unestablished'],80)
        self.assertEqual(r['delivery_verified_both_unestablished'],64)
    def test_replays_and_separate_stages(self):
        for st in itertools.product(range(3),repeat=6):
            r=m.events(st);self.assertEqual(m.disposition(r),m.disposition(tuple(reversed(r))+r))
        self.assertEqual(m.disposition(m.events((2,2,0,0,0,0))),(True,False,False))
        self.assertEqual(m.disposition(m.events((2,1,0,0,0,0))),(False,False,False))
if __name__=='__main__':unittest.main(verbosity=2)

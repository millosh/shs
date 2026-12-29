import importlib.util,itertools,unittest
from collections import defaultdict
s=importlib.util.spec_from_file_location('m','MMM-MAIN-063-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_four_state_oracle(self):
        # categories unflagged clean/error, flagged clean/error; n=4
        cells=defaultdict(set)
        for states in itertools.product(range(4),repeat=4):
            f=sum(x>=2 for x in states);r=states.count(1);c=states.count(3);cells[str((f,r))].add(c)
        self.assertEqual({k:sorted(v) for k,v in cells.items()},m.run()['cells'])
    def test_closed_form(self):
        cells=m.run()['cells']
        for f in range(5):
            for r in range(5-f):self.assertEqual(cells[str((f,r))],list(range(f+1)))
    def test_witness(self):
        r=m.run();a,b=r['witness_low'];c,d=r['witness_high']
        self.assertEqual((b.bit_count(),(a&~b).bit_count()),(d.bit_count(),(c&~d).bit_count()))
        self.assertEqual((c&d).bit_count()-(a&b).bit_count(),r['maximum_fixed_count_gap'])
if __name__=='__main__':unittest.main()

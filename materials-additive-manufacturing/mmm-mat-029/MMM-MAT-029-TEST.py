import importlib.util,unittest
s=importlib.util.spec_from_file_location('m','MMM-MAT-029-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_boundary_oracle(self):
        for l in range(4,22):
            for a in range(4):self.assertEqual(m.width(l,a),sum(a<x<=a+l for x in range(0,29,4)))
    def test_shared_and_large_gap(self):
        for l in range(4,17):
            for d in range(1,6):
                for a in range(4):
                    self.assertGreaterEqual(m.width(l+d,a),m.width(l,a))
                    if d>=4:
                        for b in range(4):self.assertGreaterEqual(m.width(l+d,b),m.width(l,a))
    def test_counterexample(self):
        self.assertEqual((m.width(5,3),m.width(6,0)),(2,1))
        self.assertEqual(m.run()['cases'],1040)
if __name__=='__main__':unittest.main()

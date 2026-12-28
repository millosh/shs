import unittest, importlib.util,itertools
spec=importlib.util.spec_from_file_location("m","MMM-MAIN-020-CODE.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_by_fault(self):
    want={k:[81,81 if k=="one_leg" else 0,81 if k in ("omit","duplicate","one_leg","wrong_id") else 0,81] for k in m.KINDS}
    self.assertEqual(m.run()["by_mutation"],want)
 def test_reference(self):
    for v in itertools.product(range(1,4),repeat=3):self.assertEqual(m.detections(m.expected(v),m.expected(v)),(False,False,False))
 def test_totals(self): self.assertEqual(m.run()["totals"],[567,81,324,567])
if __name__=="__main__":unittest.main()

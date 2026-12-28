import unittest,importlib.util,itertools
spec=importlib.util.spec_from_file_location("m","MMM-MAIN-021-CODE.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_card_categories(self):
    data=[((1,0,1,1,1,1),"review"),((0,0,1,1,1,1),"deterministic"),((0,0,0,1,1,1),"symbolic"),((0,0,0,0,1,1),"qualified-semantic"),((0,0,0,0,1,0),"inspect")]
    for f,expected in data:self.assertEqual(m.route(*f),expected)
 def test_partition(self):
    # 16 unapproved consequential states; remaining 48 split by first predicate.
    r=m.run();self.assertEqual(r["counts"],{"review":16,"deterministic":24,"symbolic":12,"qualified-semantic":3,"inspect":9})
 def test_counterfactual(self):
    # among 16 held states, 13 have at least one applicable method; method-first would not review
    self.assertEqual(m.run()["alternative_bypasses_review"],13)
    # 48 not-held flags: 24 exact states, 15 of those have competing method; 12 constrained states, 3 also semantic
    self.assertEqual(m.run()["alternative_disagreements"],31)
if __name__=="__main__":unittest.main()

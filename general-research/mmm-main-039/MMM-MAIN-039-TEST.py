import runpy,unittest
from math import comb
m=runpy.run_path('MMM-MAIN-039-CODE.py')
class Oracle(unittest.TestCase):
 def test_pairs(self): self.assertEqual(m['run']()['pairs'],2**8)
 def test_perfect_count(self): self.assertEqual(m['run']()['kappa_one_pairs'],2**4-2)
 def test_accuracy_span(self): self.assertEqual(set(m['run']()['accuracy_a_values']),{'0','1/4','1/2','3/4','1'})
 def test_opposite(self): self.assertEqual(m['run']()['faithful'],['1','1','1','1']);self.assertEqual(m['run']()['inverted'],['1','1','0','0'])
if __name__=='__main__':unittest.main()

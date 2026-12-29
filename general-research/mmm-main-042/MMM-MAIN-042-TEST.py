import runpy,unittest
from itertools import product,permutations
m=runpy.run_path('MMM-MAIN-042-CODE.py');E=m['E']
class Oracle(unittest.TestCase):
 def test_all_reachability(self):
  n=0
  for flags in product((0,1),repeat=len(E)):
   es={e for e,f in zip(E,flags) if f}
   paths={ (p[0],p[-1]) for k in (2,3,4) for p in permutations(range(4),k) if all((a,b) in es for a,b in zip(p,p[1:]))}
   self.assertEqual(m['closure'](es),paths)
   triples=any((a,b) in es and (b,c) in es and (a,c) not in es for a,b,c in permutations(range(4),3));n+=triples
  self.assertEqual(m['run']()['graphs_with_unsupported_inference'],n)
 def test_witness(self):self.assertEqual(m['closure']({(0,1),(1,2)})-{(0,1),(1,2)},{(0,2)})
 def test_cycle(self): self.assertEqual(len(m['closure']({(0,1),(1,2),(2,3),(3,0)}))-4,8)
if __name__=='__main__':unittest.main()

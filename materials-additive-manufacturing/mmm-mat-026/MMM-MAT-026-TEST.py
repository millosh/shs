import unittest,runpy,itertools,collections,functools
m=runpy.run_path('MMM-MAT-026-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_state_dynamic_program(self):
    h=collections.Counter()
    for A,B in itertools.product(m['SETS'],repeat=2):
     @functools.lru_cache(None)
     def f(pos,a,b):
      if not a and not b:return 0
      pts=a or b
      return min(abs(pos[0]-x[0])+abs(pos[1]-x[1])+f(x,tuple(y for y in a if y!=x) if a else a,b if a else tuple(y for y in b if y!=x)) for x in pts)
     optimum=f((0,0),A,B);h[optimum]+=1
    self.assertEqual(r['optimum_histogram'],dict(h))
 def test_witness(self):
    w=r['witness'];self.assertEqual(w['greedy']-w['optimal'],r['max_gap_grid_units'])
    self.assertGreater(r['strict_improvement'],0)
 def test_total(self):
    self.assertEqual(sum(r['gap_histogram'].values()),400)
    self.assertEqual(sum(r['optimum_histogram'].values()),400)
if __name__=='__main__':unittest.main()

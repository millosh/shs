import unittest,runpy,itertools,math,collections
m=runpy.run_path('MMM-MAIN-049-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_last_decisive(self):
    for o in itertools.product(range(3),repeat=5):
     expected=tuple(next((int(x==2) for x in reversed(o[:i]) if x!=1),0) for i in range(1,6))
     self.assertEqual(m['trace'](o),expected)
 def test_histogram(self):
    out=collections.Counter()
    for o in itertools.product(range(3),repeat=5):
     k=sum(next((x==2 for x in reversed(o[:i]) if x!=1),False) for i in range(1,6))
     for j in range(k+1):out[f'{j},{k-j}']+=math.comb(k,j)*2**(5-k)
    self.assertEqual(r['histogram'],dict(out))
    self.assertEqual(r['with_blocked_alarm'],sum(v for key,v in out.items() if int(key.split(',')[1])>0))
    self.assertEqual(r['blocked_ticks'],sum(int(key.split(',')[1])*v for key,v in out.items()))
 def test_high_permit_independent(self):
    self.assertEqual(r['profiles'],6**5)
    self.assertEqual(r['high_without_permit_ticks'],5*6**4)
    self.assertEqual(r['permitted_flag_ticks'],r['blocked_ticks'])
if __name__=='__main__':unittest.main()

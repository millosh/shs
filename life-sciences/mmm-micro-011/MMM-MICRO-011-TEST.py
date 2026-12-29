import runpy,unittest,itertools,math
m=runpy.run_path('MMM-MICRO-011-CODE.py')
class Checks(unittest.TestCase):
 def test_hypergeometric_oracle(self):
  for p in itertools.product(range(9),repeat=4):
   if sum(p)!=8:continue
   a=sum(math.comb(n,3) for n in p)
   b=sum(math.comb(n,2)*(8-n) for n in p)
   c=sum(p[i]*p[j]*p[k] for i,j,k in itertools.combinations(range(4),3))
   self.assertEqual(m['triples'](p),(c,b,a));self.assertEqual(a+b+c,56)
 def test_pair_expectation(self):
  for p in itertools.product(range(9),repeat=4):
   if sum(p)!=8:continue
   _,b,a=m['triples'](p);self.assertEqual(b+3*a,6*sum(math.comb(n,2) for n in p))
 def test_witness(self):
  a,b=(4,2,1,1),(3,3,2,0)
  self.assertEqual(sum(math.comb(n,2) for n in a),sum(math.comb(n,2) for n in b))
  self.assertNotEqual(m['triples'](a),m['triples'](b))
if __name__=='__main__':unittest.main()

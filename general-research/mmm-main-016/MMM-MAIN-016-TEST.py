import importlib.util,itertools as it,unittest,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-016-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def cmp(x,y):return (x>y)-(x<y)
class Test(unittest.TestCase):
 def test_oracle(self):
    counts=collections.Counter();strict=anydiff=0
    for a,b,c,d,e,f,g,h in it.product(range(1,4),repeat=8):
      A=a*c+b*d; B=a*g+b*h; C=e*c+f*d; D=e*g+f*h
      z=cmp(D,A);q=cmp(B*D,A*C);counts[f'{z},{q}']+=1
      L,H=cmp(B,A),cmp(D,C);strict+=L*H==-1;anydiff+=L!=H
      V,QL,QP,Q2,P2=m.indexes((a,b),(c,d),(e,f),(g,h))
      self.assertEqual((m.sign(V),m.sign(Q2)),(z,q))
      self.assertEqual(Q2*P2,V**2)
    r=m.run();self.assertEqual(dict(counts),r['nominal_vs_Fisher_quantity']);self.assertEqual(strict,r['strict_Laspeyres_Paasche_reversals']);self.assertEqual(anydiff,r['any_Laspeyres_Paasche_sign_disagreement'])
 def test_time_reversal(self):
    for x,y in it.product(it.product(range(1,4),repeat=2),repeat=2):
      V,L,H,Q2,P2=m.indexes(x,y,y,x);v,l,h,q,p=m.indexes(y,x,x,y)
      self.assertEqual((V*v,Q2*q,P2*p),(1,1,1))
 def test_fixed_prices(self):
    for p,q,s in it.product(it.product(range(1,4),repeat=2),repeat=3):
      v,l,h,Q2,P2=m.indexes(p,q,p,s);self.assertEqual(Q2,v*v);self.assertEqual(P2,1)
if __name__=='__main__':unittest.main()

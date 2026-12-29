import itertools as it,collections as co,unittest,json,math
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-BIO-018-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_total(self):self.assertEqual(R['total'],math.comb(19,4))
 def test_integer_oracle(self):
  counts=co.Counter()
  for a in it.product(range(1,5),repeat=4):
   for b in it.product(range(1,5),repeat=4):
    # Each multiset selected once via lexicographically ordered paired units.
    p=list(zip(a,b))
    if p!=sorted(p):continue
    x=sum(12*y//v for v,y in p)-48;y=sum(b)-sum(a)
    counts[str(((x>0)-(x<0),(y>0)-(y<0)))]+=1
  self.assertEqual(dict(counts),R['sign_table'])
 def test_witness(self):
  w=R['witness'];p=w['pairs'];self.assertLess((sum(12*b//a for a,b in p)-48)*sum(b-a for a,b in p),0)
  self.assertEqual(R['strict_reversal'],sum(R['sign_table'].get(k,0) for k in ('(-1, 1)','(1, -1)')))
if __name__=='__main__':unittest.main()

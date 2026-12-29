import unittest,runpy
from fractions import Fraction as F
m=runpy.run_path('MMM-MICRO-012-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_inverse_grid(self):
    # Invert observation q through allowed efficiency ratios, intersect latent grid.
    latent={F(a,b) for a in range(1,6) for b in range(1,6)}
    eff={F(a,b) for a in range(1,4) for b in range(1,4)}
    expected={q:{q/e for e in eff if q/e in latent} for q in {a*e for a in latent for e in eff}}
    self.assertEqual({F(z['observed']):(z['true_ratios'],z['signs']) for z in r['rows']},{q:(len(v),sorted({int(x>1)-int(x<1) for x in v})) for q,v in expected.items()})
 def test_bound(self):
    for z in r['rows']:
     q=F(z['observed'])
     if q>3:self.assertEqual(z['signs'],[1])
     if q<F(1,3):self.assertEqual(z['signs'],[-1])
 def test_witness(self):
    z=next(z for z in r['rows'] if z['observed']=='2');self.assertEqual(z['signs'],[-1,0,1])
if __name__=='__main__':unittest.main()

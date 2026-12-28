import unittest,itertools,importlib.util
from pathlib import Path
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('candidate',Path(__file__).with_name('MMM-MAT-016-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(n,r,p,mode):
    # integrate trapezoid errors and check both ends of each interval.
    errors=[]
    for i in range(n):
        a=1+p+F(r*i,n);b=1+p+F(r*(i+1),n)
        center=(a+b)/2
        lower=max(j for j in range(12) if j<=center);upper=min(j for j in range(12) if j>=center)
        q={'floor':lower,'ceil':upper,'nearest':min((lower,upper),key=lambda j:(abs(j-center),-j))}[mode]
        errors.append((q-a,q-b))
    return sum((a+b)/2 for a,b in errors)/n,max(abs(x) for e in errors for x in e)
def fixtures():return itertools.product(range(2,9),range(1,9),(F(0),F(1,4),F(1,2),F(3,4)))
class Checks(unittest.TestCase):
    def test_endpoint_oracle(self):
        for n,r,p in fixtures():
            for k in ('nearest','floor','ceil'):self.assertEqual(m.metrics(n,r,p,k),oracle(n,r,p,k))
    def test_bound_and_objective(self):
        for n,r,p in fixtures():
            q,pk=m.metrics(n,r,p,'nearest')
            self.assertLessEqual(pk,F(1,2)+F(r,2*n))
            self.assertLessEqual(abs(q),F(1,2))
            self.assertTrue(all(pk<=m.metrics(n,r,p,k)[1] for k in ('floor','ceil')))
    def test_zero_mean_positive_peak(self):
        r=m.run()['counts'];self.assertEqual(r['fixtures'],224);self.assertGreater(r['nearest_zero_mean_peak_above_half'],0)
if __name__=='__main__':unittest.main(verbosity=2)

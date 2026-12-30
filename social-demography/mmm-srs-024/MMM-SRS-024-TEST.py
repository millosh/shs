from fractions import Fraction as F
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRS-024-CODE.py')))
a=m['run']();u,v=m['A'];x,y=m['L'];h,k=m['H']
assert 3231978+3415025==6647003 and 492239+463213==955452 and x+y==2804521 and h+k==459344
for i,j in enumerate((0,h)):
 n=a['female_minimum_to_match'][i]
 assert (y+n)*u >= (x+j)*v > (y+n-1)*u
assert (x+h)*v>(y+k)*u
p=F(a['equal_fraction_break_even'])
assert (x+p*h)*v==(y+p*k)*u and p>1
print('PASS integer cross-products and exact break-even identity, no standard labour-statistics reclassification')

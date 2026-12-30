from runpy import run_path
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
from fractions import Fraction
m=run_path(str(Path(__file__).with_name('MMM-SRS-023-CODE.py')))
z=m['run']()
for year,(counts,mean) in m['rows'].items():
 n=sum(counts);base=sum(i*c for i,c in enumerate(counts[:-1],1));lo,hi=z[year]['total_members_bounds'];tail=counts[-1]
 for t in (lo,hi):
  assert (Decimal(t)/Decimal(n)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)==Decimal(mean)
  q,r=divmod(t-base,tail);assert q>=6 and q*(tail-r)+(q+1)*r==t-base
 for t in (lo-1,hi+1):assert (Decimal(t)/Decimal(n)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)!=Decimal(mean)
 assert [str(Fraction(t-base,tail)) for t in (lo,hi)]==z[year]['tail_mean_bounds']
assert z['difference_2022_minus_2011']['both_signs_possible']
print('PASS rounding endpoint and integer tail allocation witnesses; both difference signs feasible')

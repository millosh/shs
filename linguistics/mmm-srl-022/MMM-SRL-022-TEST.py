from runpy import run_path
from pathlib import Path
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
m=run_path(str(Path(__file__).with_name('MMM-SRL-022-CODE.py')))
with localcontext() as ctx:
 ctx.prec=42
 for name,n,l,mean in m['rows']:
  r=n-l;q=Decimal(mean);h=Decimal(5).scaleb(q.as_tuple().exponent-1)
  lo=int(((q-h)*n).to_integral_value(ROUND_CEILING));hi=int(((q+h)*n).to_integral_value(ROUND_FLOOR))
  assert lo==hi
  z=m['run']()[name];assert z['total_distance']==lo
  ds=[]
  for a in range(l,lo-r+1):
   left=[1]*(l-1)+[a-l+1];right=[1]*(r-1)+[lo-a-r+1]
   assert min(left+right)>=1 and sum(left)+sum(right)==lo
   ds.append(Fraction(sum(left),l)-Fraction(sum(right),r))
  assert [str(min(ds)),str(max(ds))]==z['left_minus_right_bounds']
print('PASS independent decimal rounding interval and all feasible integer subtotals')

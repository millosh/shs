from runpy import run_path
from pathlib import Path
from itertools import combinations
m=run_path(str(Path(__file__).with_name('MMM-SRF-023-CODE.py')))
def ordinal(a):return {7:0,8:31,9:62,10:92}[a[0]]+a[1]
def spread(rows):
 return max(abs(ordinal(a)-ordinal(b)) for a,b in combinations(rows,2))
z=m['run']()
assert z['total_rows']==15 and z['full_span_days']==74
for k,v in z['leave_one_locality_out_days'].items():assert v==spread([a for l,r in m['rows'].items() if l!=k for a in r])
assert z['leave_one_locality_out_days']['Jezdina']==28
print('PASS independent month-offset pair distances for all four locality deletions')
